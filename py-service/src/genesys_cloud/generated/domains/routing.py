"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Routing (routing) — 174 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class RoutingApi:
    """Synchronous Routing API (174 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_queues_observations_query(
        self,
        *,
        body: _schemas.QueueObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueObservationQueryResponse:
        """Query for queue observations

        POST /api/v2/analytics/queues/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/queues/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_routing_activity_query(
        self,
        *,
        body: _schemas.RoutingActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/routing/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-routing-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/routing/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_assessments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentListing:
        """Retrieve all benefit assessments.

        GET /api/v2/routing/assessments
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view, routing:queue:view
        Query params: before, after, limit, pageSize, queueId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/assessments',
            query=query,
            query_collection_formats={'queueId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_assessments(
        self,
        *,
        body: _schemas.CreateBenefitAssessmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessment:
        """Create a benefit assessment.

        POST /api/v2/routing/assessments
        OAuth Scopes: routing
        Permissions (ALL): routing:assessment:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/assessments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_assessments_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentJobListing:
        """Retrieve all benefit assessment jobs.

        GET /api/v2/routing/assessments/jobs
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/jobs',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_assessments_jobs(
        self,
        *,
        body: _schemas.CreateBenefitAssessmentJobRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessmentJob:
        """Create a benefit assessment job.

        POST /api/v2/routing/assessments/jobs
        OAuth Scopes: routing
        Permissions (ANY): routing:assessment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/assessments/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_assessments_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessmentJob:
        """Retrieve a single benefit assessments job.

        GET /api/v2/routing/assessments/jobs/{jobId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_assessment(
        self,
        *,
        assessment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessment:
        """Retrieve a single benefit assessment.

        GET /api/v2/routing/assessments/{assessmentId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments--assessmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/{assessmentId}',
            path_params={'assessmentId': assessment_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_assessment(
        self,
        *,
        assessment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single benefit assessment.

        DELETE /api/v2/routing/assessments/{assessmentId}
        OAuth Scopes: routing
        Permissions (ANY): routing:assessment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-assessments--assessmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/assessments/{assessmentId}',
            path_params={'assessmentId': assessment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_availablemediatypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableMediaTypeEntityListing:
        """Get available media types

        GET /api/v2/routing/availablemediatypes
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-availablemediatypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/availablemediatypes',
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_conversation(
        self,
        *,
        conversation_id: str,
        body: _schemas.RoutingConversationAttributesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingConversationAttributesResponse:
        """Update attributes of an in-queue conversation

        PATCH /api/v2/routing/conversations/{conversationId}
        OAuth Scopes: routing
        Permissions (ANY): routing:conversation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-conversations--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_directroutingbackup_settings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Get the user's Direct Routing Backup settings.

        GET /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:directRoutingBackup:selfView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-directroutingbackup-settings-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/directroutingbackup/settings/me',
            headers=headers,
            timeout=timeout,
        )

    def put_routing_directroutingbackup_settings_me(
        self,
        *,
        body: _schemas.AgentDirectRoutingBackupSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Update the user's Direct Routing Backup settings.

        PUT /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:selfEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-directroutingbackup-settings-me
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/directroutingbackup/settings/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_directroutingbackup_settings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.

        DELETE /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:selfDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-directroutingbackup-settings-me
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/directroutingbackup/settings/me',
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomainEntityListing:
        """Get domains

        GET /api/v2/routing/email/domains
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Query params: pageSize, pageNumber, excludeStatus, filter, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domains(
        self,
        *,
        body: _schemas.InboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Create a domain

        POST /api/v2/routing/email/domains
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Get domain

        GET /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_email_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.InboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Update domain settings

        PATCH /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_email_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a domain

        DELETE /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_dkim(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Get domain dkim settings

        GET /api/v2/routing/email/domains/{domainId}/dkim
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--dkim
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/dkim',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domain_dkim(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Restart domain dkim

        POST /api/v2/routing/email/domains/{domainId}/dkim
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--dkim
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/dkim',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_mailfrom(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MailFromResult:
        """Get domain mail from settings

        GET /api/v2/routing/email/domains/{domainId}/mailfrom
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--mailfrom
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/mailfrom',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domain_mailfrom(
        self,
        *,
        domain_id: str,
        body: _schemas.MailFromResult | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MailFromResult:
        """Set domain mail from settings

        POST /api/v2/routing/email/domains/{domainId}/mailfrom
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--mailfrom
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/mailfrom',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domain_testconnection(
        self,
        *,
        domain_id: str,
        body: _schemas.TestMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestMessage:
        """Tests the custom SMTP server integration connection set on this ACD domain

        POST /api/v2/routing/email/domains/{domainId}/testconnection
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--testconnection
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/testconnection',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_email_domain_validate(
        self,
        *,
        domain_id: str,
        body: _schemas.InboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Validate domain settings

        PATCH /api/v2/routing/email/domains/{domainId}/validate
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId--validate
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/domains/{domainId}/validate',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_verification(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Get domain verification settings

        GET /api/v2/routing/email/domains/{domainId}/verification
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--verification
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/verification',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domain_verification(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Restart domain verification

        POST /api/v2/routing/email/domains/{domainId}/verification
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--verification
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/verification',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_routes(
        self,
        *,
        domain_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRouteEntityListing:
        """Get routes

        GET /api/v2/routing/email/domains/{domainName}/routes
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: pageSize, pageNumber, pattern, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes',
            path_params={'domainName': domain_name},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_domain_routes(
        self,
        *,
        domain_name: str,
        body: _schemas.InboundRoute | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Create a route

        POST /api/v2/routing/email/domains/{domainName}/routes
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainName--routes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainName}/routes',
            path_params={'domainName': domain_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Get a route

        GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        body: _schemas.InboundRoute | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Update a route

        PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None | _schemas.InboundRoute:
        """Delete a route

        DELETE /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_domain_route_identityresolution(
        self,
        *,
        domain_name: str,
        route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RouteIdentityResolutionConfig:
        """Get a route identity resolution setting.

        GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution',
            path_params={'domainName': domain_name, 'routeId': route_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_email_domain_route_identityresolution(
        self,
        *,
        domain_name: str,
        route_id: str,
        body: _schemas.RouteIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RouteIdentityResolutionConfig:
        """Update identity resolution settings for a route.

        PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution',
            path_params={'domainName': domain_name, 'routeId': route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_outbound_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomainEntityListing:
        """Get outbound domains

        GET /api/v2/routing/email/outbound/domains
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Query params: pageSize, pageNumber, filter, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_outbound_domains(
        self,
        *,
        body: _schemas.OutboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Create a domain

        POST /api/v2/routing/email/outbound/domains
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_outbound_domains_simulated(
        self,
        *,
        body: _schemas.OutboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Create a simulated domain

        POST /api/v2/routing/email/outbound/domains/simulated
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains-simulated
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains/simulated',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomain:
        """Get domain

        GET /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.OutboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomain:
        """Update configurable settings for an email domain, such as changing the sending method (e.g., to or from SMTP).

        PATCH /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-outbound-domains--domainId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an outbound domain

        DELETE /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-outbound-domains--domainId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_outbound_domain_activation(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Get activation status (cname + dkim) of an outbound domain

        GET /api/v2/routing/email/outbound/domains/{domainId}/activation
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId--activation
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains/{domainId}/activation',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_email_outbound_domain_activation(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Request an activation status (cname + dkim) update of an outbound domain

        PUT /api/v2/routing/email/outbound/domains/{domainId}/activation
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-outbound-domains--domainId--activation
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/email/outbound/domains/{domainId}/activation',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_outbound_domain_testconnection(
        self,
        *,
        domain_id: str,
        body: _schemas.TestMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestMessage:
        """Tests the custom SMTP server integration connection set on this outbound domain

        POST /api/v2/routing/email/outbound/domains/{domainId}/testconnection
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains--domainId--testconnection
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains/{domainId}/testconnection',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_setting(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettingEntityListing:
        """Get a paged list of email routing settings.

        GET /api/v2/routing/email/setting
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): email:settings:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/setting',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_email_setting(
        self,
        *,
        body: _schemas.EmailSetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Create a new email setting. Used to define various settings, that can then be associated with email domains

        POST /api/v2/routing/email/setting
        OAuth Scopes: routing
        Permissions (ANY): email:settings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-setting
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/email/setting',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Get email setting. Returns the specified email setting that defines settings for email

        GET /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): email:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting--emailSettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        body: _schemas.EmailSetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Update an email setting. Modifies the settings for email setting

        PATCH /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing
        Permissions (ALL): email:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-setting--emailSettingId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email setting. Removes the email setting and its associated settings

        DELETE /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing
        Permissions (ALL): email:settings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-setting--emailSettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_email_setup(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetup:
        """Get email setup

        GET /api/v2/routing/email/setup
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/email/setup',
            headers=headers,
            timeout=timeout,
        )

    def get_routing_languages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageEntityListing:
        """Get the list of supported languages.

        GET /api/v2/routing/languages
        OAuth Scopes: routing, routing:readonly
        Query params: pageSize, pageNumber, sortOrder, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/languages',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_languages(
        self,
        *,
        body: _schemas.Language | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Create Language

        POST /api/v2/routing/languages
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-languages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/languages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Get a routing language

        GET /api/v2/routing/languages/{languageId}
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages--languageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a routing language

        DELETE /api/v2/routing/languages/{languageId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-languages--languageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_message_recipients(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecipientListing:
        """Get recipients

        GET /api/v2/routing/message/recipients
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:message:manage
        Query params: messengerType, name, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/message/recipients',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_message_recipient(
        self,
        *,
        recipient_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recipient:
        """Get a recipient

        GET /api/v2/routing/message/recipients/{recipientId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:message:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients--recipientId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/message/recipients/{recipientId}',
            path_params={'recipientId': recipient_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_message_recipient(
        self,
        *,
        recipient_id: str,
        body: _schemas.RecipientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recipient:
        """Update a recipient

        PUT /api/v2/routing/message/recipients/{recipientId}
        OAuth Scopes: routing
        Permissions (ALL): routing:message:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-message-recipients--recipientId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/message/recipients/{recipientId}',
            path_params={'recipientId': recipient_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictors(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorListing:
        """Retrieve all predictors.

        GET /api/v2/routing/predictors
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:predictor:view, routing:queue:view
        Query params: before, after, limit, pageSize, queueId, kpiId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors',
            query=query,
            query_collection_formats={'queueId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_predictors(
        self,
        *,
        body: _schemas.CreatePredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Create a predictor.

        POST /api/v2/routing/predictors
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:add, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/predictors',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictors_keyperformanceindicators(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicatorEntityListing:
        """Get a list of Key Performance Indicators

        GET /api/v2/routing/predictors/keyperformanceindicators
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Query params: kpiGroup, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicators',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_predictors_keyperformanceindicators(
        self,
        *,
        body: _schemas.CreateKpiRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Create a custom Key Performance Indicator.

        POST /api/v2/routing/predictors/keyperformanceindicators
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors-keyperformanceindicators
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/predictors/keyperformanceindicators',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Retrieve a single Key Performance Indicator.

        GET /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        body: _schemas.UpdateKpiRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Update a custom Key Performance Indicator.

        PATCH /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom Key Performance Indicator.

        DELETE /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictors_keyperformanceindicatortypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.KeyPerformanceIndicatorType]:
        """Get a list of Key Performance Indicators Types available.

        GET /api/v2/routing/predictors/keyperformanceindicatortypes
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicatortypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicatortypes',
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Retrieve a single predictor.

        GET /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:predictor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_predictor(
        self,
        *,
        predictor_id: str,
        body: _schemas.PatchPredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Update single predictor.

        PATCH /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:edit, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors--predictorId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single predictor.

        DELETE /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:delete, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors--predictorId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictor_models(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorModels:
        """Retrieve Predictor Models and Top Features.

        GET /api/v2/routing/predictors/{predictorId}/models
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:predictorModel:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}/models',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_predictor_model_features(
        self,
        *,
        predictor_id: str,
        model_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorModelFeatureListing:
        """Retrieve Predictor Model Features.

        GET /api/v2/routing/predictors/{predictorId}/models/{modelId}/features
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:predictorModelFeature:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models--modelId--features
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}/models/{modelId}/features',
            path_params={'predictorId': predictor_id, 'modelId': model_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queues(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get list of queues.

        GET /api/v2/routing/queues
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view
        Query params: pageNumber, pageSize, sortOrder, name, id, divisionId, peerId, cannedResponseLibraryId, hasPeer, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'peerId': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_queues(
        self,
        *,
        body: _schemas.CreateQueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Create a queue

        POST /api/v2/routing/queues
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/queues',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queues_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get a paged listing of simplified queue objects, filterable by name, queue ID(s), or division ID(s).

        GET /api/v2/routing/queues/divisionviews
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:search
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queues_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get a paged listing of simplified queue objects, sorted by name.  Can be used to get a digest of all queues in an organization.

        GET /api/v2/routing/queues/divisionviews/all
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:search
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queues_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Get a paged listing of queues the user is a member of.

        GET /api/v2/routing/queues/me
        OAuth Scopes: routing, routing:readonly
        Query params: pageNumber, pageSize, joined, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Get details about this queue.

        GET /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: expand, forceMemberRecount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_queue(
        self,
        *,
        queue_id: str,
        body: _schemas.QueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Update a queue

        PUT /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_queue(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a queue

        DELETE /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_assistant(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Get an assistant associated with a queue.

        GET /api/v2/routing/queues/{queueId}/assistant
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: expand, languageVariation, fallbackToPrimaryAssistant
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--assistant
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/assistant',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_comparisonperiods(
        self,
        *,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ComparisonPeriodListing:
        """Get list of comparison periods

        GET /api/v2/routing/queues/{queueId}/comparisonperiods
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/comparisonperiods',
            path_params={'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_comparisonperiod(
        self,
        *,
        queue_id: str,
        comparison_period_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ComparisonPeriod:
        """Get a Comparison Period.

        GET /api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods--comparisonPeriodId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}',
            path_params={'queueId': queue_id, 'comparisonPeriodId': comparison_period_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_estimatedwaittime(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimatedWaitTimePredictions:
        """Get Estimated Wait Time

        GET /api/v2/routing/queues/{queueId}/estimatedwaittime
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: conversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--estimatedwaittime
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/estimatedwaittime',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_identityresolution(
        self,
        *,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityResolutionQueueConfig:
        """Get Queue IdentityResolution Settings.

        GET /api/v2/routing/queues/{queueId}/identityresolution
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): queue:identityResolution:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--identityresolution
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/identityresolution',
            path_params={'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_queue_identityresolution(
        self,
        *,
        queue_id: str,
        body: _schemas.IdentityResolutionQueueConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityResolutionQueueConfig:
        """Update Queue IdentityResolution Settings.

        PUT /api/v2/routing/queues/{queueId}/identityresolution
        OAuth Scopes: routing
        Permissions (ALL): queue:identityResolution:edit, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId--identityresolution
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/queues/{queueId}/identityresolution',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_mediatype_estimatedwaittime(
        self,
        *,
        queue_id: str,
        media_type: _t.Literal['all', 'call', 'chat', 'callback', 'email', 'videoComm', 'message'],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimatedWaitTimePredictions:
        """Get Estimated Wait Time

        GET /api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: labelId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--mediatypes--mediaType--estimatedwaittime
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime',
            path_params={'queueId': queue_id, 'mediaType': media_type},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_members(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListing:
        """Get the members of this queue.

        GET /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:edit, routing:queue:readonly, routing:queue:view, routing:queueMember:manage
        Query params: pageNumber, pageSize, sortOrder, expand, name, profileSkills, skills, languages, routingStatus, presence, memberBy, joined
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'profileSkills': 'multi', 'skills': 'multi', 'languages': 'multi', 'routingStatus': 'multi', 'presence': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_queue_members(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WritableEntity] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Bulk add or delete up to 100 queue members

        POST /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Query params: delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--members
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_queue_members(
        self,
        *,
        queue_id: str,
        body: list[_schemas.QueueMember] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListing:
        """Join or unjoin a set of up to 100 users for a queue

        PATCH /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_queue_member(
        self,
        *,
        queue_id: str,
        member_id: str,
        body: _schemas.QueueMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the ring number OR joined status for a queue member.

        PATCH /api/v2/routing/queues/{queueId}/members/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members--memberId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/members/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_queue_member(
        self,
        *,
        queue_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a queue member.

        DELETE /api/v2/routing/queues/{queueId}/members/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--members--memberId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/members/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_users(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListingV1:
        """DEPRECATED: use GET /routing/queues/{queueId}/members.  Get the members of this queue.

        GET /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view, routing:queueMember:manage
        Query params: pageNumber, pageSize, sortOrder, expand, joined, name, profileSkills, skills, languages, routingStatus, presence
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'profileSkills': 'multi', 'skills': 'multi', 'languages': 'multi', 'routingStatus': 'multi', 'presence': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_queue_users(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WritableEntity] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """DEPRECATED: use POST /routing/queues/{queueId}/members.  Bulk add or delete up to 100 queue members.

        POST /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Query params: delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_queue_users(
        self,
        *,
        queue_id: str,
        body: list[_schemas.QueueMember] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListingV1:
        """DEPRECATED: use PATCH /routing/queues/{queueId}/members.  Join or unjoin a set of users for a queue.

        PATCH /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_queue_user(
        self,
        *,
        queue_id: str,
        member_id: str,
        body: _schemas.QueueMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """DEPRECATED: use PATCH /routing/queues/{queueId}/members/{memberId}.  Update the ring number OR joined status for a User in a Queue.

        PATCH /api/v2/routing/queues/{queueId}/users/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users--memberId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/users/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_queue_user(
        self,
        *,
        queue_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """DEPRECATED: use DELETE /routing/queues/{queueId}/members/{memberId}.  Delete queue member.

        DELETE /api/v2/routing/queues/{queueId}/users/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--users--memberId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/users/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_queue_wrapupcodes(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get the wrap-up codes for a queue

        GET /api/v2/routing/queues/{queueId}/wrapupcodes
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: pageSize, pageNumber, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_queue_wrapupcodes(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WrapUpCodeReference] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Add up to 100 wrap-up codes to a queue

        POST /api/v2/routing/queues/{queueId}/wrapupcodes
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--wrapupcodes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_queue_wrapupcode(
        self,
        *,
        queue_id: str,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a wrap-up code from a queue

        DELETE /api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--wrapupcodes--codeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}',
            path_params={'queueId': queue_id, 'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSettings:
        """Get an organization's routing settings

        GET /api/v2/routing/settings
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_routing_settings(
        self,
        *,
        body: _schemas.RoutingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSettings:
        """Update an organization's routing settings

        PUT /api/v2/routing/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an organization's routing settings

        DELETE /api/v2/routing/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-settings
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_routing_settings_contactcenter(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactCenterSettings:
        """Get Contact Center Settings

        GET /api/v2/routing/settings/contactcenter
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-contactcenter
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/settings/contactcenter',
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_settings_contactcenter(
        self,
        *,
        body: _schemas.ContactCenterSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update Contact Center Settings

        PATCH /api/v2/routing/settings/contactcenter
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-contactcenter
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/settings/contactcenter',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_settings_transcription(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Get Transcription Settings

        GET /api/v2/routing/settings/transcription
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:transcriptionSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-transcription
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/settings/transcription',
            headers=headers,
            timeout=timeout,
        )

    def put_routing_settings_transcription(
        self,
        *,
        body: _schemas.TranscriptionSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Update Transcription Settings

        PUT /api/v2/routing/settings/transcription
        OAuth Scopes: routing
        Permissions (ANY): routing:transcriptionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings-transcription
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/settings/transcription',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_settings_transcription(
        self,
        *,
        body: _schemas.TranscriptionSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Patch Transcription Settings

        PATCH /api/v2/routing/settings/transcription
        OAuth Scopes: routing
        Permissions (ANY): routing:transcriptionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-transcription
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/settings/transcription',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillexpressions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionEntityListing:
        """Get skill expressions

        GET /api/v2/routing/skillexpressions
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: format, includeArchived, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_skillexpressions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Archive a set of skill expressions to remove them from the set of active expressions

        DELETE /api/v2/routing/skillexpressions
        OAuth Scopes: routing
        Permissions (ALL): routing:skillExpressions:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillexpressions',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillexpressions_queue_queue_id(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionEntityListing:
        """Get skill expressions associated with a queue

        GET /api/v2/routing/skillexpressions/queue/{queueId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: format, includeArchived
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions-queue--queueId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions/queue/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_skillexpressions_validate(
        self,
        *,
        body: _schemas.SkillExpressionData | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionValidationResult:
        """Validate and normalize a skill expression

        POST /api/v2/routing/skillexpressions/validate
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillexpressions-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/skillexpressions/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillexpression(
        self,
        *,
        expression_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpression:
        """Get a skill expression by ID

        GET /api/v2/routing/skillexpressions/{expressionId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: includeArchived, format
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions--expressionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions/{expressionId}',
            path_params={'expressionId': expression_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_skillexpression(
        self,
        *,
        expression_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Archive a skill expression to remove it from the set of active expressions

        DELETE /api/v2/routing/skillexpressions/{expressionId}
        OAuth Scopes: routing
        Permissions (ALL): routing:skillExpressions:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions--expressionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillexpressions/{expressionId}',
            path_params={'expressionId': expression_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillgroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupEntityListing:
        """Get skill group listing

        GET /api/v2/routing/skillgroups
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, name, after, before
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_skillgroups(
        self,
        *,
        body: _schemas.SkillGroupWithMemberDivisions | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupWithMemberDivisions:
        """Create a skill group

        POST /api/v2/routing/skillgroups
        OAuth Scopes: routing
        Permissions (ALL): routing:skillGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/skillgroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroup:
        """Get skill group

        GET /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        body: _schemas.SkillGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroup:
        """Update skill group definition

        PATCH /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skillGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skillgroups--skillGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove skill group definition

        DELETE /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skillGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillgroups--skillGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillgroup_members(
        self,
        *,
        skill_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupMemberEntityListing:
        """Get skill group members

        GET /api/v2/routing/skillgroups/{skillGroupId}/members
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, after, before, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members',
            path_params={'skillGroupId': skill_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skillgroup_members_divisions(
        self,
        *,
        skill_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupMemberDivisionList:
        """Get list of member divisions for this skill group.

        GET /api/v2/routing/skillgroups/{skillGroupId}/members/divisions
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members-divisions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members/divisions',
            path_params={'skillGroupId': skill_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_skillgroup_members_divisions(
        self,
        *,
        skill_group_id: str,
        body: _schemas.SkillGroupMemberDivisions | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add or remove member divisions for this skill group.

        POST /api/v2/routing/skillgroups/{skillGroupId}/members/divisions
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups--skillGroupId--members-divisions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members/divisions',
            path_params={'skillGroupId': skill_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skills(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillEntityListing:
        """Get the list of routing skills. View permission enforcement only applies to skills assigned to a division.

        GET /api/v2/routing/skills
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:view
        Query params: pageSize, pageNumber, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skills',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_skills(
        self,
        *,
        body: _schemas.CreateRoutingSkill | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Create Skill

        POST /api/v2/routing/skills
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:create, routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skills
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/skills',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_skill(
        self,
        *,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Get Routing Skill

        GET /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills--skillId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_skill(
        self,
        *,
        skill_id: str,
        body: _schemas.UpdateSkillDivisionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Update Routing Skill Division

        PATCH /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skills--skillId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_skill(
        self,
        *,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Routing Skill

        DELETE /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:delete, routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skills--skillId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_addresses(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddressEntityListing:
        """Get a list of Addresses for SMS

        GET /api/v2/routing/sms/addresses
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/addresses',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_sms_addresses(
        self,
        *,
        body: _schemas.SmsAddressProvision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddress:
        """Provision an Address for SMS

        POST /api/v2/routing/sms/addresses
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-addresses
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/sms/addresses',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_address(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddress:
        """Get an Address by Id for SMS

        GET /api/v2/routing/sms/addresses/{addressId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses--addressId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/addresses/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_sms_address(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Address by Id for SMS

        DELETE /api/v2/routing/sms/addresses/{addressId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-addresses--addressId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/sms/addresses/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_availablephonenumbers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SMSAvailablePhoneNumberEntityListing:
        """Get a list of available phone numbers for SMS provisioning.

        GET /api/v2/routing/sms/availablephonenumbers
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:add
        Query params: countryCode, region, city, areaCode, phoneNumberType, pattern, addressRequirement
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-availablephonenumbers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/availablephonenumbers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_identityresolution_phonenumber(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsIdentityResolutionConfig:
        """Get a SMS identity resolution settings.

        GET /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:identityResolution:view, sms:phoneNumber:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_sms_identityresolution_phonenumber(
        self,
        *,
        address_id: str,
        body: _schemas.SmsIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsIdentityResolutionConfig:
        """Update an SMS identity resolution settings.

        PUT /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}
        OAuth Scopes: routing
        Permissions (ALL): sms:identityResolution:edit, sms:phoneNumber:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}',
            path_params={'addressId': address_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_phonenumbers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumberEntityListing:
        """Get a list of provisioned phone numbers.

        GET /api/v2/routing/sms/phonenumbers
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: phoneNumber, phoneNumberType, phoneNumberStatus, countryCode, pageSize, pageNumber, sortBy, sortOrder, language, integration.id, supportedContent.id, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/phonenumbers',
            query=query,
            query_collection_formats={'phoneNumberType': 'multi', 'phoneNumberStatus': 'multi', 'countryCode': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_sms_phonenumbers(
        self,
        *,
        body: _schemas.SmsPhoneNumberProvision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Provision a phone number for SMS

        POST /api/v2/routing/sms/phonenumbers
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/sms/phonenumbers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_sms_phonenumbers_import(
        self,
        *,
        body: _schemas.SmsPhoneNumberImport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Imports a phone number for SMS

        POST /api/v2/routing/sms/phonenumbers/import
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:byoImport
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers-import
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/sms/phonenumbers/import',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Get a phone number provisioned for SMS.

        GET /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        body: _schemas.SmsPhoneNumberPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Update a phone number provisioned for SMS.

        PATCH /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a phone number provisioned for SMS.

        DELETE /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Get the user's Direct Routing Backup settings.

        GET /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:directRoutingBackup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        body: _schemas.AgentDirectRoutingBackupSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Update the user's Direct Routing Backup settings.

        PUT /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.

        DELETE /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_user_utilization(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMaxUtilizationResponse:
        """Get the user's max utilization settings.  If not configured, the organization-wide default is returned.

        GET /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:utilization:manage, routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--utilization
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_user_utilization(
        self,
        *,
        user_id: str,
        body: _schemas.UtilizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMaxUtilizationResponse:
        """Update the user's max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the organization's default values.

        PUT /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing
        Permissions (ANY): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--utilization
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_user_utilization(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's max utilization settings and revert to the organization-wide default.

        DELETE /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing
        Permissions (ANY): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--utilization
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_utilization(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationResponse:
        """Get the organization-wide max utilization settings.

        GET /api/v2/routing/utilization
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:utilization:manage, routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/utilization',
            headers=headers,
            timeout=timeout,
        )

    def put_routing_utilization(
        self,
        *,
        body: _schemas.UtilizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationResponse:
        """Update the organization-wide max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the system default values.

        PUT /api/v2/routing/utilization
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/utilization',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_utilization(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization-wide max utilization settings and revert to the system default.

        DELETE /api/v2/routing/utilization
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/utilization',
            headers=headers,
            timeout=timeout,
        )

    def get_routing_utilization_labels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabelEntityListing:
        """Get list of utilization labels

        GET /api/v2/routing/utilization/labels
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Query params: pageSize, pageNumber, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_routing_utilization_labels(
        self,
        *,
        body: _schemas.CreateUtilizationLabelRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Create a utilization label

        POST /api/v2/routing/utilization/labels
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-utilization-labels
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/utilization/labels',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_utilization_label(
        self,
        *,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Get details about this utilization label

        GET /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_utilization_label(
        self,
        *,
        label_id: str,
        body: _schemas.UpdateUtilizationLabelRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Update a utilization label

        PUT /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization-labels--labelId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_utilization_label(
        self,
        *,
        label_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a utilization label

        DELETE /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization-labels--labelId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_utilization_label_agents(
        self,
        *,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[dict[str, _t.Any]]:
        """Get list of agent ids associated with a utilization label

        GET /api/v2/routing/utilization/labels/{labelId}/agents
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId--agents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels/{labelId}/agents',
            path_params={'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_wrapupcodes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get list of wrapup codes.

        GET /api/v2/routing/wrapupcodes
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_routing_wrapupcodes(
        self,
        *,
        body: _schemas.WrapupCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Create a wrap-up code

        POST /api/v2/routing/wrapupcodes
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-wrapupcodes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/routing/wrapupcodes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_routing_wrapupcodes_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get a paged listing of simplified wrapup code objects, filterable by name, wrapup code ID(s), or division ID(s).

        GET /api/v2/routing/wrapupcodes/divisionviews
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:search
        Query params: pageSize, pageNumber, name, id, divisionId, includeState
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_wrapupcodes_divisionview(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Get a simplified wrap-up code.

        GET /api/v2/routing/wrapupcodes/divisionviews/{codeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews--codeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/divisionviews/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    def get_routing_wrapupcode(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Get details about this wrap-up code.

        GET /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes--codeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    def put_routing_wrapupcode(
        self,
        *,
        code_id: str,
        body: _schemas.WrapupCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Update wrap-up code

        PUT /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-wrapupcodes--codeId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_routing_wrapupcode(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete wrap-up code

        DELETE /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-wrapupcodes--codeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_queues(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Get queues for user

        GET /api/v2/users/{userId}/queues
        OAuth Scopes: users, users:readonly
        Permissions (ANY): routing:queue:view
        Query params: pageSize, pageNumber, joined, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--queues
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/queues',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_queues(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserQueue] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Join or unjoin a set of queues for a user

        PATCH /api/v2/users/{userId}/queues
        OAuth Scopes: users
        Permissions (ANY): routing:queue:join, routing:queueMember:manage
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/queues',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_queue(
        self,
        *,
        queue_id: str,
        user_id: str,
        body: _schemas.UserQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueue:
        """Join or unjoin a queue for a user

        PATCH /api/v2/users/{userId}/queues/{queueId}
        OAuth Scopes: users
        Permissions (ANY): routing:queue:join, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues--queueId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/queues/{queueId}',
            path_params={'queueId': queue_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_routinglanguages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLanguageEntityListing:
        """List routing languages assigned to a user

        GET /api/v2/users/{userId}/routinglanguages
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routinglanguages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routinglanguages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_user_routinglanguages(
        self,
        *,
        user_id: str,
        body: _schemas.UserRoutingLanguagePost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingLanguage:
        """Assign a routing language to a user

        POST /api/v2/users/{userId}/routinglanguages
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routinglanguages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/routinglanguages',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_routinglanguages_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingLanguagePost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLanguageEntityListing:
        """Assign multiple routing languages to a user. Max 50 routing languages in request body

        PATCH /api/v2/users/{userId}/routinglanguages/bulk
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routinglanguages/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_routinglanguage(
        self,
        *,
        user_id: str,
        language_id: str,
        body: _schemas.UserRoutingLanguage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingLanguage:
        """Update an assigned routing language's proficiency

        PATCH /api/v2/users/{userId}/routinglanguages/{languageId}
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages--languageId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routinglanguages/{languageId}',
            path_params={'userId': user_id, 'languageId': language_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_user_routinglanguage(
        self,
        *,
        user_id: str,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a routing language from a user

        DELETE /api/v2/users/{userId}/routinglanguages/{languageId}
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routinglanguages--languageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/routinglanguages/{languageId}',
            path_params={'userId': user_id, 'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_routingskills(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """List routing skills assigned to a user

        GET /api/v2/users/{userId}/routingskills
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingskills
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routingskills',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_user_routingskills(
        self,
        *,
        user_id: str,
        body: _schemas.UserRoutingSkillPost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingSkill:
        """Assign a routing skill to a user

        POST /api/v2/users/{userId}/routingskills
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routingskills
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/routingskills',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_user_routingskills_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingSkillPost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """Assign multiple routing skills to a user, replacing any current assignments

        PUT /api/v2/users/{userId}/routingskills/bulk
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills-bulk
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingskills/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_routingskills_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingSkillPost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """Assign multiple routing skills to a user

        PATCH /api/v2/users/{userId}/routingskills/bulk
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routingskills-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routingskills/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_user_routingskill(
        self,
        *,
        user_id: str,
        skill_id: str,
        body: _schemas.UserRoutingSkill | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingSkill:
        """Update an assigned routing skill's proficiency

        PUT /api/v2/users/{userId}/routingskills/{skillId}
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills--skillId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingskills/{skillId}',
            path_params={'userId': user_id, 'skillId': skill_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_user_routingskill(
        self,
        *,
        user_id: str,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a routing skill from a user

        DELETE /api/v2/users/{userId}/routingskills/{skillId}
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routingskills--skillId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/routingskills/{skillId}',
            path_params={'userId': user_id, 'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_skillgroups(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillGroupEntityListing:
        """Get skill groups for a user

        GET /api/v2/users/{userId}/skillgroups
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, after, before
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--skillgroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/skillgroups',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncRoutingApi:
    """Asynchronous Routing API (174 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_queues_observations_query(
        self,
        *,
        body: _schemas.QueueObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueObservationQueryResponse:
        """Query for queue observations

        POST /api/v2/analytics/queues/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/queues/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_routing_activity_query(
        self,
        *,
        body: _schemas.RoutingActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/routing/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-routing-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/routing/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_assessments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentListing:
        """Retrieve all benefit assessments.

        GET /api/v2/routing/assessments
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view, routing:queue:view
        Query params: before, after, limit, pageSize, queueId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/assessments',
            query=query,
            query_collection_formats={'queueId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_assessments(
        self,
        *,
        body: _schemas.CreateBenefitAssessmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessment:
        """Create a benefit assessment.

        POST /api/v2/routing/assessments
        OAuth Scopes: routing
        Permissions (ALL): routing:assessment:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/assessments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_assessments_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentJobListing:
        """Retrieve all benefit assessment jobs.

        GET /api/v2/routing/assessments/jobs
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/jobs',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_assessments_jobs(
        self,
        *,
        body: _schemas.CreateBenefitAssessmentJobRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessmentJob:
        """Create a benefit assessment job.

        POST /api/v2/routing/assessments/jobs
        OAuth Scopes: routing
        Permissions (ANY): routing:assessment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/assessments/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_assessments_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessmentJob:
        """Retrieve a single benefit assessments job.

        GET /api/v2/routing/assessments/jobs/{jobId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_assessment(
        self,
        *,
        assessment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BenefitAssessment:
        """Retrieve a single benefit assessment.

        GET /api/v2/routing/assessments/{assessmentId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:assessment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments--assessmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/assessments/{assessmentId}',
            path_params={'assessmentId': assessment_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_assessment(
        self,
        *,
        assessment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single benefit assessment.

        DELETE /api/v2/routing/assessments/{assessmentId}
        OAuth Scopes: routing
        Permissions (ANY): routing:assessment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-assessments--assessmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/assessments/{assessmentId}',
            path_params={'assessmentId': assessment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_availablemediatypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableMediaTypeEntityListing:
        """Get available media types

        GET /api/v2/routing/availablemediatypes
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-availablemediatypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/availablemediatypes',
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_conversation(
        self,
        *,
        conversation_id: str,
        body: _schemas.RoutingConversationAttributesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingConversationAttributesResponse:
        """Update attributes of an in-queue conversation

        PATCH /api/v2/routing/conversations/{conversationId}
        OAuth Scopes: routing
        Permissions (ANY): routing:conversation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-conversations--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_directroutingbackup_settings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Get the user's Direct Routing Backup settings.

        GET /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:directRoutingBackup:selfView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-directroutingbackup-settings-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/directroutingbackup/settings/me',
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_directroutingbackup_settings_me(
        self,
        *,
        body: _schemas.AgentDirectRoutingBackupSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Update the user's Direct Routing Backup settings.

        PUT /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:selfEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-directroutingbackup-settings-me
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/directroutingbackup/settings/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_directroutingbackup_settings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.

        DELETE /api/v2/routing/directroutingbackup/settings/me
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:selfDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-directroutingbackup-settings-me
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/directroutingbackup/settings/me',
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomainEntityListing:
        """Get domains

        GET /api/v2/routing/email/domains
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Query params: pageSize, pageNumber, excludeStatus, filter, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domains(
        self,
        *,
        body: _schemas.InboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Create a domain

        POST /api/v2/routing/email/domains
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Get domain

        GET /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_email_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.InboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Update domain settings

        PATCH /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_email_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a domain

        DELETE /api/v2/routing/email/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_dkim(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Get domain dkim settings

        GET /api/v2/routing/email/domains/{domainId}/dkim
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--dkim
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/dkim',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domain_dkim(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Restart domain dkim

        POST /api/v2/routing/email/domains/{domainId}/dkim
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--dkim
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/dkim',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_mailfrom(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MailFromResult:
        """Get domain mail from settings

        GET /api/v2/routing/email/domains/{domainId}/mailfrom
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--mailfrom
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/mailfrom',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domain_mailfrom(
        self,
        *,
        domain_id: str,
        body: _schemas.MailFromResult | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MailFromResult:
        """Set domain mail from settings

        POST /api/v2/routing/email/domains/{domainId}/mailfrom
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--mailfrom
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/mailfrom',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domain_testconnection(
        self,
        *,
        domain_id: str,
        body: _schemas.TestMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestMessage:
        """Tests the custom SMTP server integration connection set on this ACD domain

        POST /api/v2/routing/email/domains/{domainId}/testconnection
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--testconnection
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/testconnection',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_email_domain_validate(
        self,
        *,
        domain_id: str,
        body: _schemas.InboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundDomain:
        """Validate domain settings

        PATCH /api/v2/routing/email/domains/{domainId}/validate
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId--validate
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/domains/{domainId}/validate',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_verification(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Get domain verification settings

        GET /api/v2/routing/email/domains/{domainId}/verification
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--verification
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainId}/verification',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domain_verification(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerificationResult:
        """Restart domain verification

        POST /api/v2/routing/email/domains/{domainId}/verification
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--verification
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainId}/verification',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_routes(
        self,
        *,
        domain_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRouteEntityListing:
        """Get routes

        GET /api/v2/routing/email/domains/{domainName}/routes
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: pageSize, pageNumber, pattern, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes',
            path_params={'domainName': domain_name},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_domain_routes(
        self,
        *,
        domain_name: str,
        body: _schemas.InboundRoute | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Create a route

        POST /api/v2/routing/email/domains/{domainName}/routes
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainName--routes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/domains/{domainName}/routes',
            path_params={'domainName': domain_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Get a route

        GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        body: _schemas.InboundRoute | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InboundRoute:
        """Update a route

        PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_email_domain_route(
        self,
        *,
        domain_name: str,
        route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None | _schemas.InboundRoute:
        """Delete a route

        DELETE /api/v2/routing/email/domains/{domainName}/routes/{routeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainName--routes--routeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}',
            path_params={'domainName': domain_name, 'routeId': route_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_domain_route_identityresolution(
        self,
        *,
        domain_name: str,
        route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RouteIdentityResolutionConfig:
        """Get a route identity resolution setting.

        GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution',
            path_params={'domainName': domain_name, 'routeId': route_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_email_domain_route_identityresolution(
        self,
        *,
        domain_name: str,
        route_id: str,
        body: _schemas.RouteIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RouteIdentityResolutionConfig:
        """Update identity resolution settings for a route.

        PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution',
            path_params={'domainName': domain_name, 'routeId': route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_outbound_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomainEntityListing:
        """Get outbound domains

        GET /api/v2/routing/email/outbound/domains
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Query params: pageSize, pageNumber, filter, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_outbound_domains(
        self,
        *,
        body: _schemas.OutboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Create a domain

        POST /api/v2/routing/email/outbound/domains
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_outbound_domains_simulated(
        self,
        *,
        body: _schemas.OutboundDomainCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Create a simulated domain

        POST /api/v2/routing/email/outbound/domains/simulated
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains-simulated
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains/simulated',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomain:
        """Get domain

        GET /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:email:manage, routing:email:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.OutboundDomainPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundDomain:
        """Update configurable settings for an email domain, such as changing the sending method (e.g., to or from SMTP).

        PATCH /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-outbound-domains--domainId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_email_outbound_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an outbound domain

        DELETE /api/v2/routing/email/outbound/domains/{domainId}
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-outbound-domains--domainId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/outbound/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_outbound_domain_activation(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Get activation status (cname + dkim) of an outbound domain

        GET /api/v2/routing/email/outbound/domains/{domainId}/activation
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId--activation
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/outbound/domains/{domainId}/activation',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_email_outbound_domain_activation(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailOutboundDomainResult:
        """Request an activation status (cname + dkim) update of an outbound domain

        PUT /api/v2/routing/email/outbound/domains/{domainId}/activation
        OAuth Scopes: routing
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-outbound-domains--domainId--activation
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/email/outbound/domains/{domainId}/activation',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_outbound_domain_testconnection(
        self,
        *,
        domain_id: str,
        body: _schemas.TestMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestMessage:
        """Tests the custom SMTP server integration connection set on this outbound domain

        POST /api/v2/routing/email/outbound/domains/{domainId}/testconnection
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains--domainId--testconnection
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/outbound/domains/{domainId}/testconnection',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_setting(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettingEntityListing:
        """Get a paged list of email routing settings.

        GET /api/v2/routing/email/setting
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): email:settings:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/setting',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_email_setting(
        self,
        *,
        body: _schemas.EmailSetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Create a new email setting. Used to define various settings, that can then be associated with email domains

        POST /api/v2/routing/email/setting
        OAuth Scopes: routing
        Permissions (ANY): email:settings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-setting
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/email/setting',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Get email setting. Returns the specified email setting that defines settings for email

        GET /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): email:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting--emailSettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        body: _schemas.EmailSetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetting:
        """Update an email setting. Modifies the settings for email setting

        PATCH /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing
        Permissions (ALL): email:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-setting--emailSettingId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_email_setting_email_setting_id(
        self,
        *,
        email_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email setting. Removes the email setting and its associated settings

        DELETE /api/v2/routing/email/setting/{emailSettingId}
        OAuth Scopes: routing
        Permissions (ALL): email:settings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-setting--emailSettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/email/setting/{emailSettingId}',
            path_params={'emailSettingId': email_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_email_setup(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSetup:
        """Get email setup

        GET /api/v2/routing/email/setup
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:email:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/email/setup',
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_languages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageEntityListing:
        """Get the list of supported languages.

        GET /api/v2/routing/languages
        OAuth Scopes: routing, routing:readonly
        Query params: pageSize, pageNumber, sortOrder, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/languages',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_languages(
        self,
        *,
        body: _schemas.Language | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Create Language

        POST /api/v2/routing/languages
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-languages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/languages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Get a routing language

        GET /api/v2/routing/languages/{languageId}
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages--languageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a routing language

        DELETE /api/v2/routing/languages/{languageId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-languages--languageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_message_recipients(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecipientListing:
        """Get recipients

        GET /api/v2/routing/message/recipients
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:message:manage
        Query params: messengerType, name, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/message/recipients',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_message_recipient(
        self,
        *,
        recipient_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recipient:
        """Get a recipient

        GET /api/v2/routing/message/recipients/{recipientId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:message:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients--recipientId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/message/recipients/{recipientId}',
            path_params={'recipientId': recipient_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_message_recipient(
        self,
        *,
        recipient_id: str,
        body: _schemas.RecipientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recipient:
        """Update a recipient

        PUT /api/v2/routing/message/recipients/{recipientId}
        OAuth Scopes: routing
        Permissions (ALL): routing:message:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-message-recipients--recipientId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/message/recipients/{recipientId}',
            path_params={'recipientId': recipient_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictors(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorListing:
        """Retrieve all predictors.

        GET /api/v2/routing/predictors
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:predictor:view, routing:queue:view
        Query params: before, after, limit, pageSize, queueId, kpiId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors',
            query=query,
            query_collection_formats={'queueId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_predictors(
        self,
        *,
        body: _schemas.CreatePredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Create a predictor.

        POST /api/v2/routing/predictors
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:add, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/predictors',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictors_keyperformanceindicators(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicatorEntityListing:
        """Get a list of Key Performance Indicators

        GET /api/v2/routing/predictors/keyperformanceindicators
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Query params: kpiGroup, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicators',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_predictors_keyperformanceindicators(
        self,
        *,
        body: _schemas.CreateKpiRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Create a custom Key Performance Indicator.

        POST /api/v2/routing/predictors/keyperformanceindicators
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors-keyperformanceindicators
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/predictors/keyperformanceindicators',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Retrieve a single Key Performance Indicator.

        GET /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        body: _schemas.UpdateKpiRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyPerformanceIndicator:
        """Update a custom Key Performance Indicator.

        PATCH /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_predictors_keyperformanceindicator(
        self,
        *,
        kpi_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom Key Performance Indicator.

        DELETE /api/v2/routing/predictors/keyperformanceindicators/{kpiId}
        OAuth Scopes: routing
        Permissions (ANY): routing:keyPerformanceIndicator:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors-keyperformanceindicators--kpiId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/predictors/keyperformanceindicators/{kpiId}',
            path_params={'kpiId': kpi_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictors_keyperformanceindicatortypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.KeyPerformanceIndicatorType]:
        """Get a list of Key Performance Indicators Types available.

        GET /api/v2/routing/predictors/keyperformanceindicatortypes
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:keyPerformanceIndicator:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicatortypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/keyperformanceindicatortypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Retrieve a single predictor.

        GET /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:predictor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_predictor(
        self,
        *,
        predictor_id: str,
        body: _schemas.PatchPredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Predictor:
        """Update single predictor.

        PATCH /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:edit, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors--predictorId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single predictor.

        DELETE /api/v2/routing/predictors/{predictorId}
        OAuth Scopes: routing
        Permissions (ALL): routing:predictor:delete, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors--predictorId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictor_models(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorModels:
        """Retrieve Predictor Models and Top Features.

        GET /api/v2/routing/predictors/{predictorId}/models
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:predictorModel:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}/models',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_predictor_model_features(
        self,
        *,
        predictor_id: str,
        model_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PredictorModelFeatureListing:
        """Retrieve Predictor Model Features.

        GET /api/v2/routing/predictors/{predictorId}/models/{modelId}/features
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:predictorModelFeature:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models--modelId--features
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/predictors/{predictorId}/models/{modelId}/features',
            path_params={'predictorId': predictor_id, 'modelId': model_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queues(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get list of queues.

        GET /api/v2/routing/queues
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view
        Query params: pageNumber, pageSize, sortOrder, name, id, divisionId, peerId, cannedResponseLibraryId, hasPeer, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'peerId': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_queues(
        self,
        *,
        body: _schemas.CreateQueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Create a queue

        POST /api/v2/routing/queues
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/queues',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queues_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get a paged listing of simplified queue objects, filterable by name, queue ID(s), or division ID(s).

        GET /api/v2/routing/queues/divisionviews
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:search
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queues_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueEntityListing:
        """Get a paged listing of simplified queue objects, sorted by name.  Can be used to get a digest of all queues in an organization.

        GET /api/v2/routing/queues/divisionviews/all
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:search
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queues_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Get a paged listing of queues the user is a member of.

        GET /api/v2/routing/queues/me
        OAuth Scopes: routing, routing:readonly
        Query params: pageNumber, pageSize, joined, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Get details about this queue.

        GET /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: expand, forceMemberRecount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_queue(
        self,
        *,
        queue_id: str,
        body: _schemas.QueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Queue:
        """Update a queue

        PUT /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_queue(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a queue

        DELETE /api/v2/routing/queues/{queueId}
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_assistant(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Get an assistant associated with a queue.

        GET /api/v2/routing/queues/{queueId}/assistant
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: expand, languageVariation, fallbackToPrimaryAssistant
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--assistant
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/assistant',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_comparisonperiods(
        self,
        *,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ComparisonPeriodListing:
        """Get list of comparison periods

        GET /api/v2/routing/queues/{queueId}/comparisonperiods
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/comparisonperiods',
            path_params={'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_comparisonperiod(
        self,
        *,
        queue_id: str,
        comparison_period_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ComparisonPeriod:
        """Get a Comparison Period.

        GET /api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods--comparisonPeriodId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}',
            path_params={'queueId': queue_id, 'comparisonPeriodId': comparison_period_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_estimatedwaittime(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimatedWaitTimePredictions:
        """Get Estimated Wait Time

        GET /api/v2/routing/queues/{queueId}/estimatedwaittime
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: conversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--estimatedwaittime
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/estimatedwaittime',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_identityresolution(
        self,
        *,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityResolutionQueueConfig:
        """Get Queue IdentityResolution Settings.

        GET /api/v2/routing/queues/{queueId}/identityresolution
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): queue:identityResolution:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--identityresolution
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/identityresolution',
            path_params={'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_queue_identityresolution(
        self,
        *,
        queue_id: str,
        body: _schemas.IdentityResolutionQueueConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityResolutionQueueConfig:
        """Update Queue IdentityResolution Settings.

        PUT /api/v2/routing/queues/{queueId}/identityresolution
        OAuth Scopes: routing
        Permissions (ALL): queue:identityResolution:edit, routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId--identityresolution
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/queues/{queueId}/identityresolution',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_mediatype_estimatedwaittime(
        self,
        *,
        queue_id: str,
        media_type: _t.Literal['all', 'call', 'chat', 'callback', 'email', 'videoComm', 'message'],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimatedWaitTimePredictions:
        """Get Estimated Wait Time

        GET /api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: labelId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--mediatypes--mediaType--estimatedwaittime
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime',
            path_params={'queueId': queue_id, 'mediaType': media_type},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_members(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListing:
        """Get the members of this queue.

        GET /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:edit, routing:queue:readonly, routing:queue:view, routing:queueMember:manage
        Query params: pageNumber, pageSize, sortOrder, expand, name, profileSkills, skills, languages, routingStatus, presence, memberBy, joined
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'profileSkills': 'multi', 'skills': 'multi', 'languages': 'multi', 'routingStatus': 'multi', 'presence': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_queue_members(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WritableEntity] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Bulk add or delete up to 100 queue members

        POST /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Query params: delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--members
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_queue_members(
        self,
        *,
        queue_id: str,
        body: list[_schemas.QueueMember] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListing:
        """Join or unjoin a set of up to 100 users for a queue

        PATCH /api/v2/routing/queues/{queueId}/members
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/members',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_queue_member(
        self,
        *,
        queue_id: str,
        member_id: str,
        body: _schemas.QueueMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the ring number OR joined status for a queue member.

        PATCH /api/v2/routing/queues/{queueId}/members/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members--memberId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/members/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_queue_member(
        self,
        *,
        queue_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a queue member.

        DELETE /api/v2/routing/queues/{queueId}/members/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--members--memberId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/members/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_users(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListingV1:
        """DEPRECATED: use GET /routing/queues/{queueId}/members.  Get the members of this queue.

        GET /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:queue:view, routing:queueMember:manage
        Query params: pageNumber, pageSize, sortOrder, expand, joined, name, profileSkills, skills, languages, routingStatus, presence
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'profileSkills': 'multi', 'skills': 'multi', 'languages': 'multi', 'routingStatus': 'multi', 'presence': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_queue_users(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WritableEntity] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """DEPRECATED: use POST /routing/queues/{queueId}/members.  Bulk add or delete up to 100 queue members.

        POST /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        Query params: delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_queue_users(
        self,
        *,
        queue_id: str,
        body: list[_schemas.QueueMember] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueMemberEntityListingV1:
        """DEPRECATED: use PATCH /routing/queues/{queueId}/members.  Join or unjoin a set of users for a queue.

        PATCH /api/v2/routing/queues/{queueId}/users
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/users',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_queue_user(
        self,
        *,
        queue_id: str,
        member_id: str,
        body: _schemas.QueueMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """DEPRECATED: use PATCH /routing/queues/{queueId}/members/{memberId}.  Update the ring number OR joined status for a User in a Queue.

        PATCH /api/v2/routing/queues/{queueId}/users/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users--memberId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/queues/{queueId}/users/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_queue_user(
        self,
        *,
        queue_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """DEPRECATED: use DELETE /routing/queues/{queueId}/members/{memberId}.  Delete queue member.

        DELETE /api/v2/routing/queues/{queueId}/users/{memberId}
        OAuth Scopes: routing
        Permissions (ANY): routing:queue:edit, routing:queueMember:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--users--memberId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/users/{memberId}',
            path_params={'queueId': queue_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_queue_wrapupcodes(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get the wrap-up codes for a queue

        GET /api/v2/routing/queues/{queueId}/wrapupcodes
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:queue:view
        Query params: pageSize, pageNumber, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_queue_wrapupcodes(
        self,
        *,
        queue_id: str,
        body: list[_schemas.WrapUpCodeReference] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Add up to 100 wrap-up codes to a queue

        POST /api/v2/routing/queues/{queueId}/wrapupcodes
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--wrapupcodes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes',
            path_params={'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_queue_wrapupcode(
        self,
        *,
        queue_id: str,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a wrap-up code from a queue

        DELETE /api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--wrapupcodes--codeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}',
            path_params={'queueId': queue_id, 'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSettings:
        """Get an organization's routing settings

        GET /api/v2/routing/settings
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_settings(
        self,
        *,
        body: _schemas.RoutingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSettings:
        """Update an organization's routing settings

        PUT /api/v2/routing/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an organization's routing settings

        DELETE /api/v2/routing/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-settings
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_settings_contactcenter(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactCenterSettings:
        """Get Contact Center Settings

        GET /api/v2/routing/settings/contactcenter
        OAuth Scopes: routing, routing:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-contactcenter
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/settings/contactcenter',
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_settings_contactcenter(
        self,
        *,
        body: _schemas.ContactCenterSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update Contact Center Settings

        PATCH /api/v2/routing/settings/contactcenter
        OAuth Scopes: routing
        Permissions (ANY): routing:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-contactcenter
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/settings/contactcenter',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_settings_transcription(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Get Transcription Settings

        GET /api/v2/routing/settings/transcription
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:transcriptionSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-transcription
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/settings/transcription',
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_settings_transcription(
        self,
        *,
        body: _schemas.TranscriptionSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Update Transcription Settings

        PUT /api/v2/routing/settings/transcription
        OAuth Scopes: routing
        Permissions (ANY): routing:transcriptionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings-transcription
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/settings/transcription',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_settings_transcription(
        self,
        *,
        body: _schemas.TranscriptionSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptionSettings:
        """Patch Transcription Settings

        PATCH /api/v2/routing/settings/transcription
        OAuth Scopes: routing
        Permissions (ANY): routing:transcriptionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-transcription
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/settings/transcription',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillexpressions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionEntityListing:
        """Get skill expressions

        GET /api/v2/routing/skillexpressions
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: format, includeArchived, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_skillexpressions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Archive a set of skill expressions to remove them from the set of active expressions

        DELETE /api/v2/routing/skillexpressions
        OAuth Scopes: routing
        Permissions (ALL): routing:skillExpressions:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillexpressions',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillexpressions_queue_queue_id(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionEntityListing:
        """Get skill expressions associated with a queue

        GET /api/v2/routing/skillexpressions/queue/{queueId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: format, includeArchived
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions-queue--queueId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions/queue/{queueId}',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_skillexpressions_validate(
        self,
        *,
        body: _schemas.SkillExpressionData | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpressionValidationResult:
        """Validate and normalize a skill expression

        POST /api/v2/routing/skillexpressions/validate
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillexpressions-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/skillexpressions/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillexpression(
        self,
        *,
        expression_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillExpression:
        """Get a skill expression by ID

        GET /api/v2/routing/skillexpressions/{expressionId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillExpressions:view
        Query params: includeArchived, format
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions--expressionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillexpressions/{expressionId}',
            path_params={'expressionId': expression_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_skillexpression(
        self,
        *,
        expression_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Archive a skill expression to remove it from the set of active expressions

        DELETE /api/v2/routing/skillexpressions/{expressionId}
        OAuth Scopes: routing
        Permissions (ALL): routing:skillExpressions:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions--expressionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillexpressions/{expressionId}',
            path_params={'expressionId': expression_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillgroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupEntityListing:
        """Get skill group listing

        GET /api/v2/routing/skillgroups
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, name, after, before
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_skillgroups(
        self,
        *,
        body: _schemas.SkillGroupWithMemberDivisions | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupWithMemberDivisions:
        """Create a skill group

        POST /api/v2/routing/skillgroups
        OAuth Scopes: routing
        Permissions (ALL): routing:skillGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/skillgroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroup:
        """Get skill group

        GET /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        body: _schemas.SkillGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroup:
        """Update skill group definition

        PATCH /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skillGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skillgroups--skillGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_skillgroup(
        self,
        *,
        skill_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove skill group definition

        DELETE /api/v2/routing/skillgroups/{skillGroupId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skillGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillgroups--skillGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/skillgroups/{skillGroupId}',
            path_params={'skillGroupId': skill_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillgroup_members(
        self,
        *,
        skill_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupMemberEntityListing:
        """Get skill group members

        GET /api/v2/routing/skillgroups/{skillGroupId}/members
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, after, before, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members',
            path_params={'skillGroupId': skill_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skillgroup_members_divisions(
        self,
        *,
        skill_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillGroupMemberDivisionList:
        """Get list of member divisions for this skill group.

        GET /api/v2/routing/skillgroups/{skillGroupId}/members/divisions
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members-divisions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members/divisions',
            path_params={'skillGroupId': skill_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_skillgroup_members_divisions(
        self,
        *,
        skill_group_id: str,
        body: _schemas.SkillGroupMemberDivisions | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add or remove member divisions for this skill group.

        POST /api/v2/routing/skillgroups/{skillGroupId}/members/divisions
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:skillGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups--skillGroupId--members-divisions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/skillgroups/{skillGroupId}/members/divisions',
            path_params={'skillGroupId': skill_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skills(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SkillEntityListing:
        """Get the list of routing skills. View permission enforcement only applies to skills assigned to a division.

        GET /api/v2/routing/skills
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:view
        Query params: pageSize, pageNumber, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skills',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_skills(
        self,
        *,
        body: _schemas.CreateRoutingSkill | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Create Skill

        POST /api/v2/routing/skills
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:create, routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skills
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/skills',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_skill(
        self,
        *,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Get Routing Skill

        GET /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills--skillId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_skill(
        self,
        *,
        skill_id: str,
        body: _schemas.UpdateSkillDivisionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingSkill:
        """Update Routing Skill Division

        PATCH /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skills--skillId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_skill(
        self,
        *,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Routing Skill

        DELETE /api/v2/routing/skills/{skillId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:delete, routing:skill:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skills--skillId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/skills/{skillId}',
            path_params={'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_addresses(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddressEntityListing:
        """Get a list of Addresses for SMS

        GET /api/v2/routing/sms/addresses
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/addresses',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_sms_addresses(
        self,
        *,
        body: _schemas.SmsAddressProvision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddress:
        """Provision an Address for SMS

        POST /api/v2/routing/sms/addresses
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-addresses
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/sms/addresses',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_address(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsAddress:
        """Get an Address by Id for SMS

        GET /api/v2/routing/sms/addresses/{addressId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses--addressId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/addresses/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_sms_address(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Address by Id for SMS

        DELETE /api/v2/routing/sms/addresses/{addressId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-addresses--addressId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/sms/addresses/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_availablephonenumbers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SMSAvailablePhoneNumberEntityListing:
        """Get a list of available phone numbers for SMS provisioning.

        GET /api/v2/routing/sms/availablephonenumbers
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:add
        Query params: countryCode, region, city, areaCode, phoneNumberType, pattern, addressRequirement
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-availablephonenumbers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/availablephonenumbers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_identityresolution_phonenumber(
        self,
        *,
        address_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsIdentityResolutionConfig:
        """Get a SMS identity resolution settings.

        GET /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:identityResolution:view, sms:phoneNumber:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}',
            path_params={'addressId': address_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_sms_identityresolution_phonenumber(
        self,
        *,
        address_id: str,
        body: _schemas.SmsIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsIdentityResolutionConfig:
        """Update an SMS identity resolution settings.

        PUT /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}
        OAuth Scopes: routing
        Permissions (ALL): sms:identityResolution:edit, sms:phoneNumber:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}',
            path_params={'addressId': address_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_phonenumbers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumberEntityListing:
        """Get a list of provisioned phone numbers.

        GET /api/v2/routing/sms/phonenumbers
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: phoneNumber, phoneNumberType, phoneNumberStatus, countryCode, pageSize, pageNumber, sortBy, sortOrder, language, integration.id, supportedContent.id, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/phonenumbers',
            query=query,
            query_collection_formats={'phoneNumberType': 'multi', 'phoneNumberStatus': 'multi', 'countryCode': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_sms_phonenumbers(
        self,
        *,
        body: _schemas.SmsPhoneNumberProvision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Provision a phone number for SMS

        POST /api/v2/routing/sms/phonenumbers
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/sms/phonenumbers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_sms_phonenumbers_import(
        self,
        *,
        body: _schemas.SmsPhoneNumberImport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Imports a phone number for SMS

        POST /api/v2/routing/sms/phonenumbers/import
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:byoImport
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers-import
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/sms/phonenumbers/import',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Get a phone number provisioned for SMS.

        GET /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): sms:phoneNumber:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        body: _schemas.SmsPhoneNumberPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SmsPhoneNumber:
        """Update a phone number provisioned for SMS.

        PATCH /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_sms_phonenumber(
        self,
        *,
        phone_number_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a phone number provisioned for SMS.

        DELETE /api/v2/routing/sms/phonenumbers/{phoneNumberId}
        OAuth Scopes: routing
        Permissions (ALL): sms:phoneNumber:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-phonenumbers--phoneNumberId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/sms/phonenumbers/{phoneNumberId}',
            path_params={'phoneNumberId': phone_number_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Get the user's Direct Routing Backup settings.

        GET /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:directRoutingBackup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        body: _schemas.AgentDirectRoutingBackupSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentDirectRoutingBackupSettings:
        """Update the user's Direct Routing Backup settings.

        PUT /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_user_directroutingbackup_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.

        DELETE /api/v2/routing/users/{userId}/directroutingbackup/settings
        OAuth Scopes: routing
        Permissions (ANY): routing:directRoutingBackup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--directroutingbackup-settings
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/users/{userId}/directroutingbackup/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_user_utilization(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMaxUtilizationResponse:
        """Get the user's max utilization settings.  If not configured, the organization-wide default is returned.

        GET /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:utilization:manage, routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--utilization
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_user_utilization(
        self,
        *,
        user_id: str,
        body: _schemas.UtilizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMaxUtilizationResponse:
        """Update the user's max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the organization's default values.

        PUT /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing
        Permissions (ANY): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--utilization
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_user_utilization(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the user's max utilization settings and revert to the organization-wide default.

        DELETE /api/v2/routing/users/{userId}/utilization
        OAuth Scopes: routing
        Permissions (ANY): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--utilization
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/users/{userId}/utilization',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_utilization(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationResponse:
        """Get the organization-wide max utilization settings.

        GET /api/v2/routing/utilization
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:utilization:manage, routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/utilization',
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_utilization(
        self,
        *,
        body: _schemas.UtilizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationResponse:
        """Update the organization-wide max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the system default values.

        PUT /api/v2/routing/utilization
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/utilization',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_utilization(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization-wide max utilization settings and revert to the system default.

        DELETE /api/v2/routing/utilization
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/utilization',
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_utilization_labels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabelEntityListing:
        """Get list of utilization labels

        GET /api/v2/routing/utilization/labels
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Query params: pageSize, pageNumber, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_utilization_labels(
        self,
        *,
        body: _schemas.CreateUtilizationLabelRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Create a utilization label

        POST /api/v2/routing/utilization/labels
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-utilization-labels
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/utilization/labels',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_utilization_label(
        self,
        *,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Get details about this utilization label

        GET /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_utilization_label(
        self,
        *,
        label_id: str,
        body: _schemas.UpdateUtilizationLabelRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UtilizationLabel:
        """Update a utilization label

        PUT /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization-labels--labelId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_utilization_label(
        self,
        *,
        label_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a utilization label

        DELETE /api/v2/routing/utilization/labels/{labelId}
        OAuth Scopes: routing
        Permissions (ALL): routing:utilization:manage
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization-labels--labelId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/utilization/labels/{labelId}',
            path_params={'labelId': label_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_utilization_label_agents(
        self,
        *,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[dict[str, _t.Any]]:
        """Get list of agent ids associated with a utilization label

        GET /api/v2/routing/utilization/labels/{labelId}/agents
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:utilization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId--agents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/utilization/labels/{labelId}/agents',
            path_params={'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_wrapupcodes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get list of wrapup codes.

        GET /api/v2/routing/wrapupcodes
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_routing_wrapupcodes(
        self,
        *,
        body: _schemas.WrapupCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Create a wrap-up code

        POST /api/v2/routing/wrapupcodes
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-wrapupcodes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/routing/wrapupcodes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_wrapupcodes_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCodeEntityListing:
        """Get a paged listing of simplified wrapup code objects, filterable by name, wrapup code ID(s), or division ID(s).

        GET /api/v2/routing/wrapupcodes/divisionviews
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:search
        Query params: pageSize, pageNumber, name, id, divisionId, includeState
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_wrapupcodes_divisionview(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Get a simplified wrap-up code.

        GET /api/v2/routing/wrapupcodes/divisionviews/{codeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews--codeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/divisionviews/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_routing_wrapupcode(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Get details about this wrap-up code.

        GET /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ALL): routing:wrapupCode:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes--codeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_routing_wrapupcode(
        self,
        *,
        code_id: str,
        body: _schemas.WrapupCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapupCode:
        """Update wrap-up code

        PUT /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-wrapupcodes--codeId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_routing_wrapupcode(
        self,
        *,
        code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete wrap-up code

        DELETE /api/v2/routing/wrapupcodes/{codeId}
        OAuth Scopes: routing
        Permissions (ALL): routing:wrapupCode:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-wrapupcodes--codeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/routing/wrapupcodes/{codeId}',
            path_params={'codeId': code_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_queues(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Get queues for user

        GET /api/v2/users/{userId}/queues
        OAuth Scopes: users, users:readonly
        Permissions (ANY): routing:queue:view
        Query params: pageSize, pageNumber, joined, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--queues
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/queues',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_queues(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserQueue] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueueEntityListing:
        """Join or unjoin a set of queues for a user

        PATCH /api/v2/users/{userId}/queues
        OAuth Scopes: users
        Permissions (ANY): routing:queue:join, routing:queueMember:manage
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/queues',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_queue(
        self,
        *,
        queue_id: str,
        user_id: str,
        body: _schemas.UserQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserQueue:
        """Join or unjoin a queue for a user

        PATCH /api/v2/users/{userId}/queues/{queueId}
        OAuth Scopes: users
        Permissions (ANY): routing:queue:join, routing:queueMember:manage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues--queueId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/queues/{queueId}',
            path_params={'queueId': queue_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_routinglanguages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLanguageEntityListing:
        """List routing languages assigned to a user

        GET /api/v2/users/{userId}/routinglanguages
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routinglanguages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routinglanguages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_user_routinglanguages(
        self,
        *,
        user_id: str,
        body: _schemas.UserRoutingLanguagePost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingLanguage:
        """Assign a routing language to a user

        POST /api/v2/users/{userId}/routinglanguages
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routinglanguages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/routinglanguages',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_routinglanguages_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingLanguagePost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLanguageEntityListing:
        """Assign multiple routing languages to a user. Max 50 routing languages in request body

        PATCH /api/v2/users/{userId}/routinglanguages/bulk
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routinglanguages/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_routinglanguage(
        self,
        *,
        user_id: str,
        language_id: str,
        body: _schemas.UserRoutingLanguage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingLanguage:
        """Update an assigned routing language's proficiency

        PATCH /api/v2/users/{userId}/routinglanguages/{languageId}
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages--languageId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routinglanguages/{languageId}',
            path_params={'userId': user_id, 'languageId': language_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_routinglanguage(
        self,
        *,
        user_id: str,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a routing language from a user

        DELETE /api/v2/users/{userId}/routinglanguages/{languageId}
        OAuth Scopes: users
        Permissions (ANY): routing:language:assign, routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routinglanguages--languageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/routinglanguages/{languageId}',
            path_params={'userId': user_id, 'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_routingskills(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """List routing skills assigned to a user

        GET /api/v2/users/{userId}/routingskills
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingskills
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routingskills',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_user_routingskills(
        self,
        *,
        user_id: str,
        body: _schemas.UserRoutingSkillPost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingSkill:
        """Assign a routing skill to a user

        POST /api/v2/users/{userId}/routingskills
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routingskills
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/routingskills',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_user_routingskills_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingSkillPost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """Assign multiple routing skills to a user, replacing any current assignments

        PUT /api/v2/users/{userId}/routingskills/bulk
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills-bulk
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingskills/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_routingskills_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserRoutingSkillPost] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillEntityListing:
        """Assign multiple routing skills to a user

        PATCH /api/v2/users/{userId}/routingskills/bulk
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routingskills-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/routingskills/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_user_routingskill(
        self,
        *,
        user_id: str,
        skill_id: str,
        body: _schemas.UserRoutingSkill | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRoutingSkill:
        """Update an assigned routing skill's proficiency

        PUT /api/v2/users/{userId}/routingskills/{skillId}
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills--skillId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingskills/{skillId}',
            path_params={'userId': user_id, 'skillId': skill_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_routingskill(
        self,
        *,
        user_id: str,
        skill_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a routing skill from a user

        DELETE /api/v2/users/{userId}/routingskills/{skillId}
        OAuth Scopes: users
        Permissions (ALL): routing:skill:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routingskills--skillId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/routingskills/{skillId}',
            path_params={'userId': user_id, 'skillId': skill_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_skillgroups(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSkillGroupEntityListing:
        """Get skill groups for a user

        GET /api/v2/users/{userId}/skillgroups
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skillGroup:view
        Query params: pageSize, after, before
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--skillgroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/skillgroups',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['RoutingApi', 'AsyncRoutingApi']
