"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Users (users) — 130 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UsersApi:
    """Synchronous Users API (130 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_users_activity_query(
        self,
        *,
        body: _schemas.UserActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/users/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_aggregates_jobs(
        self,
        *,
        body: _schemas.UserAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user aggregates asynchronously

        POST /api/v2/analytics/users/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user aggregates

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for user aggregates

        DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_aggregates_query(
        self,
        *,
        body: _schemas.UserAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAggregateQueryResponse:
        """Query for user aggregates

        POST /api/v2/analytics/users/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_details_jobs(
        self,
        *,
        body: _schemas.AsyncUserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user details asynchronously

        POST /api/v2/analytics/users/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/users/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user details

        GET /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request

        DELETE /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsAsyncQueryResponse:
        """Fetch a page of results for an async query

        GET /api/v2/analytics/users/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_details_query(
        self,
        *,
        body: _schemas.UserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsQueryResponse:
        """Query for user details

        POST /api/v2/analytics/users/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_observations_query(
        self,
        *,
        body: _schemas.UserObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserObservationQueryResponse:
        """Query for user observations

        POST /api/v2/analytics/users/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisionspermitted_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AuthzDivision]:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: name, permission
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisionspermitted_paged_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisionspermitted_paged_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the specified user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_subjects_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for the currently authenticated user.

        GET /api/v2/authorization/subjects/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_subject(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/authorization/subjects/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkadd(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant roles and divisions to a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkadd
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkadd',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkremove(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-remove grants from a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkremove
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkremove',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkreplace(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace subject's roles and divisions with the exact list supplied in the request.

        POST /api/v2/authorization/subjects/{subjectId}/bulkreplace
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add, authorization:grant:delete
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkreplace',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_divisions_query(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainUserDivisionsResultListing:
        """Gets all divisions for a particular user in an org.

        POST /api/v2/authorization/subjects/{subjectId}/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/query',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Make a grant of a role in a division

        POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a grant of a role in a division

        DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_profiles_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfileEntityListing:
        """Get a user profile listing

        GET /api/v2/profiles/users
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, id, jid, sortOrder, expand, integrationPresenceSource
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/profiles/users',
            query=query,
            query_collection_formats={'id': 'multi', 'jid': 'multi', 'expand': 'multi'},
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

    def get_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get the list of available users.

        GET /api/v2/users
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder, expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi', 'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users(
        self,
        *,
        body: _schemas.CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Create user

        POST /api/v2/users
        OAuth Scopes: users
        Permissions (ANY): directory:user:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_users_bulk(
        self,
        *,
        body: list[_schemas.PatchUser] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Update bulk acd autoanswer on users. Max 50 users can be updated at a time.

        PATCH /api/v2/users/bulk
        OAuth Scopes: users
        Permissions (ANY): directory:organization:admin, directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_chats_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatItemCursorListing:
        """Get chats for a user

        GET /api/v2/users/chats/me
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, user:chats:view
        Query params: excludeClosed, includePresence, includeRoomOwners, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-chats-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/chats/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/users/customattributes/schemas
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_users_customattributes_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/users/customattributes/schemas
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-customattributes-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/customattributes/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/users/customattributes/schemas/coretypes
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get the core types from which all schemas are built.

        GET /api/v2/users/customattributes/schemas/coretypes/{coreTypeName}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/users/customattributes/schemas/limits
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-customattributes-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-customattributes-schemas--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of a user schema

        GET /api/v2/users/customattributes/schemas/{schemaId}/versions
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_users_customattributes_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_users_development_activities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityListing:
        """Get list of Development Activities

        GET /api/v2/users/development/activities
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Query params: userId, moduleId, interval, completionInterval, overdue, pass, pageSize, pageNumber, sortOrder, types, statuses, relationship
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/development/activities',
            query=query,
            query_collection_formats={'userId': 'multi', 'types': 'multi', 'statuses': 'multi', 'relationship': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users_development_activities_aggregates_query(
        self,
        *,
        body: _schemas.DevelopmentActivityAggregateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityAggregateResponse:
        """Retrieve aggregated development activity data

        POST /api/v2/users/development/activities/aggregates/query
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-development-activities-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/development/activities/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_development_activities_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityListing:
        """Get list of Development Activities for current user

        GET /api/v2/users/development/activities/me
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Query params: moduleId, interval, completionInterval, overdue, pass, pageSize, pageNumber, sortOrder, types, statuses, relationship
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/development/activities/me',
            query=query,
            query_collection_formats={'types': 'multi', 'statuses': 'multi', 'relationship': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_users_development_activity(
        self,
        *,
        activity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivity:
        """Get a Development Activity

        GET /api/v2/users/development/activities/{activityId}
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Query params: type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities--activityId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/development/activities/{activityId}',
            path_params={'activityId': activity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_users_externalid_authority_name_external_key(
        self,
        *,
        authority_name: str,
        external_key: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Get the user associated with external identifier.

        GET /api/v2/users/externalid/{authorityName}/{externalKey}
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-externalid--authorityName---externalKey-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/externalid/{authorityName}/{externalKey}',
            path_params={'authorityName': authority_name, 'externalKey': external_key},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserMe:
        """Get current user details.

        GET /api/v2/users/me
        OAuth Scopes: user-basic-info
        Query params: expand, integrationPresenceSource, userCustomAttributeSchemaIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/me',
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users_me_password(
        self,
        *,
        body: _schemas.ChangeMyPasswordRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Change your password

        POST /api/v2/users/me/password
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-password
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/me/password',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_me_verifiers(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerifierEntityListing:
        """Get a list of my verifiers

        GET /api/v2/users/me/verifiers
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me-verifiers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/me/verifiers',
            headers=headers,
            timeout=timeout,
        )

    def post_users_me_verifiers_totp(
        self,
        *,
        body: _schemas.CreateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateVerifierResponse:
        """Add a new TOTP verifier

        POST /api/v2/users/me/verifiers/totp
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/totp',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_me_verifiers_totp_verifier_id(
        self,
        *,
        verifier_id: str,
        body: _schemas.ValidateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Validate a TOTP verifier

        POST /api/v2/users/me/verifiers/totp/{verifierId}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp--verifierId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/totp/{verifierId}',
            path_params={'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_me_verifiers_webauthn_register(
        self,
        *,
        body: _schemas.FinishWebAuthnRegistrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Finish WebAuthn verifier registration

        POST /api/v2/users/me/verifiers/webauthn/register
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/webauthn/register',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_me_verifiers_webauthn_register_options(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BeginWebAuthnRegistrationResponse:
        """Begin WebAuthn verifier registration

        POST /api/v2/users/me/verifiers/webauthn/register/options
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register-options
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/webauthn/register/options',
            headers=headers,
            timeout=timeout,
        )

    def put_users_me_verifier(
        self,
        *,
        verifier_id: str,
        body: _schemas.UpdateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Update a verifier

        PUT /api/v2/users/me/verifiers/{verifierId}
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-me-verifiers--verifierId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/me/verifiers/{verifierId}',
            path_params={'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_users_me_verifier(
        self,
        *,
        verifier_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeleteVerifierResponse:
        """Delete a verifier

        DELETE /api/v2/users/me/verifiers/{verifierId}
        OAuth Scopes: users
        Query params: replacementDefaultVerifierId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-me-verifiers--verifierId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/me/verifiers/{verifierId}',
            path_params={'verifierId': verifier_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_users_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCursorEntityListing:
        """Get list of available users, paged by cursor token, No division filtering available so directory:user:view permission for all divisions is required

        GET /api/v2/users/query
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: cursor, pageSize, sortOrder, expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/query',
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_users_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users using the q64 value returned from a previous search

        GET /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, integrationPresenceSource
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users_search(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users

        POST /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_search_teams_assign(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users assigned to teams

        POST /api/v2/users/search/teams/assign
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/search/teams/assign',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_stations_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStations:
        """Get station information for self

        GET /api/v2/users/stations/me
        OAuth Scopes: users, users:readonly
        Permissions (ANY): telephony:selfStationAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-stations-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/stations/me',
            headers=headers,
            timeout=timeout,
        )

    def delete_users_stations_me_associatedstation(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear self associated station

        DELETE /api/v2/users/stations/me/associatedstation
        OAuth Scopes: users
        Permissions (ANY): telephony:station:disassociateSelf
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-stations-me-associatedstation
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/stations/me/associatedstation',
            headers=headers,
            timeout=timeout,
        )

    def put_users_stations_me_associatedstation_station_id(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set self associated station

        PUT /api/v2/users/stations/me/associatedstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:selfStationAssociation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-stations-me-associatedstation--stationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/stations/me/associatedstation/{stationId}',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_roles(
        self,
        *,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_roles(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Sets the user's roles

        PUT /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Get user.

        GET /api/v2/users/{userId}
        OAuth Scopes: users, users:readonly
        Query params: expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_user(
        self,
        *,
        user_id: str,
        body: _schemas.UpdateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Update user

        PATCH /api/v2/users/{userId}
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete user

        DELETE /api/v2/users/{userId}
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:delete, directory:user:hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_adjacents(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Adjacents:
        """Get adjacents

        GET /api/v2/users/{userId}/adjacents
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--adjacents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/adjacents',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_callforwarding(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Get a user's CallForwarding

        GET /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users, users:readonly
        Permissions (ANY): conversation:callForwarding:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--callforwarding
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_callforwarding(
        self,
        *,
        user_id: str,
        body: _schemas.CallForwarding | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Update a user's CallForwarding

        PUT /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users
        Permissions (ANY): conversation:callForwarding:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--callforwarding
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_callforwarding(
        self,
        *,
        user_id: str,
        body: _schemas.CallForwarding | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Patch a user's CallForwarding

        PATCH /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users
        Permissions (ANY): conversation:callForwarding:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--callforwarding
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_user_customattributes(
        self,
        *,
        user_id: str,
        body: _schemas.UserCustomAttributesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes:
        """Create or update a single custom attributes record. Updating replaces all data with the provided fields.

        PUT /api/v2/users/{userId}/customattributes
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--customattributes
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/customattributes',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_user_customattributes(
        self,
        *,
        user_id: str,
        body: _schemas.UserCustomAttributesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes | None:
        """Update a single custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/users/{userId}/customattributes
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/customattributes',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_customattributes_bulk(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[dict[str, _t.Any]]:
        """Get multiple custom attributes records by schema ids

        GET /api/v2/users/{userId}/customattributes/bulk
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: schemaIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/customattributes/bulk',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'schemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_customattributes_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserCustomAttributesUpdateRequest] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes | None:
        """Update multiple custom attributes records by amending the data with only the provided fields.

        PATCH /api/v2/users/{userId}/customattributes/bulk
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/customattributes/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_customattribute(
        self,
        *,
        user_id: str,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes:
        """Get custom attributes by schema id

        GET /api/v2/users/{userId}/customattributes/{schemaId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/customattributes/{schemaId}',
            path_params={'userId': user_id, 'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_user_customattribute(
        self,
        *,
        user_id: str,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom attributes record.

        DELETE /api/v2/users/{userId}/customattributes/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--customattributes--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/customattributes/{schemaId}',
            path_params={'userId': user_id, 'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_directreports(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.User]:
        """Get direct reports

        GET /api/v2/users/{userId}/directreports
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--directreports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/directreports',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_externalid(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserExternalIdentifier]:
        """Get the external identifiers for a user.

        GET /api/v2/users/{userId}/externalid
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/externalid',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def post_user_externalid(
        self,
        *,
        user_id: str,
        body: _schemas.UserExternalIdentifier | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserExternalIdentifier]:
        """Create mapping between external identifier and user. Limit 100 per entity.

        POST /api/v2/users/{userId}/externalid
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--externalid
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/externalid',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_externalid_authority_name(
        self,
        *,
        user_id: str,
        authority_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserExternalIdentifier:
        """Get the external identifier of user for an authority.

        GET /api/v2/users/{userId}/externalid/{authorityName}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid--authorityName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/externalid/{authorityName}',
            path_params={'userId': user_id, 'authorityName': authority_name},
            headers=headers,
            timeout=timeout,
        )

    def delete_user_externalid_authority_name_external_key(
        self,
        *,
        user_id: str,
        authority_name: str,
        external_key: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the external identifier for user.

        DELETE /api/v2/users/{userId}/externalid/{authorityName}/{externalKey}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--externalid--authorityName---externalKey-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/externalid/{authorityName}/{externalKey}',
            path_params={'userId': user_id, 'authorityName': authority_name, 'externalKey': external_key},
            headers=headers,
            timeout=timeout,
        )

    def get_user_favorites(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Deprecated; will be revived with new contract

        GET /api/v2/users/{userId}/favorites
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder, expand
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--favorites
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/favorites',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Get a user's Geolocation

        GET /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        body: _schemas.Geolocation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Patch a user's Geolocation

        PATCH /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_user_invite(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send an activation email to the user

        POST /api/v2/users/{userId}/invite
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:setPassword
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--invite
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/invite',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_user_outofoffice(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutOfOffice:
        """Get a OutOfOffice

        GET /api/v2/users/{userId}/outofoffice
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--outofoffice
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/outofoffice',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_outofoffice(
        self,
        *,
        user_id: str,
        body: _schemas.OutOfOffice | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutOfOffice:
        """Update an OutOfOffice

        PUT /api/v2/users/{userId}/outofoffice
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--outofoffice
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/outofoffice',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_user_password(
        self,
        *,
        user_id: str,
        body: _schemas.ChangePasswordRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Change a users password

        POST /api/v2/users/{userId}/password
        OAuth Scopes: users
        Permissions (ANY): directory:user:setPassword
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--password
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/password',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_profile(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfile:
        """Get user profile

        GET /api/v2/users/{userId}/profile
        OAuth Scopes: users, users:readonly
        Query params: expand, integrationPresenceSource
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profile
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/profile',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_profileskills(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """List profile skills for a user

        GET /api/v2/users/{userId}/profileskills
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:userProfile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profileskills
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/profileskills',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_profileskills(
        self,
        *,
        user_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Update profile skills for a user

        PUT /api/v2/users/{userId}/profileskills
        OAuth Scopes: users
        Permissions (ANY): directory:userProfile:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--profileskills
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/profileskills',
            path_params={'userId': user_id},
            body=body,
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

    def get_user_routingstatus(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingStatus:
        """Fetch the routing status of a user

        GET /api/v2/users/{userId}/routingstatus
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingstatus
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routingstatus',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_routingstatus(
        self,
        *,
        user_id: str,
        body: _schemas.RoutingStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingStatus:
        """Update the routing status of a user

        PUT /api/v2/users/{userId}/routingstatus
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingstatus
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingstatus',
            path_params={'userId': user_id},
            body=body,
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

    def get_user_state(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserState:
        """Get user state information.

        GET /api/v2/users/{userId}/state
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:userStateChange:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--state
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/state',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_state(
        self,
        *,
        user_id: str,
        body: _schemas.UserState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserState:
        """Update user state information.

        PUT /api/v2/users/{userId}/state
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--state
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/state',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_station(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStations:
        """Get station information for user

        GET /api/v2/users/{userId}/station
        OAuth Scopes: users, users:readonly
        Permissions (ANY): telephony:otherStationAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--station
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/station',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_user_station_associatedstation(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear associated station

        DELETE /api/v2/users/{userId}/station/associatedstation
        OAuth Scopes: users
        Permissions (ANY): telephony:station:disassociate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-associatedstation
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/station/associatedstation',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_station_associatedstation_station_id(
        self,
        *,
        user_id: str,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set associated station

        PUT /api/v2/users/{userId}/station/associatedstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:otherStationAssociation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-associatedstation--stationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/station/associatedstation/{stationId}',
            path_params={'userId': user_id, 'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_user_station_defaultstation(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear default station

        DELETE /api/v2/users/{userId}/station/defaultstation
        OAuth Scopes: users
        Permissions (ANY): telephony:phone:assign, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-defaultstation
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/station/defaultstation',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_station_defaultstation_station_id(
        self,
        *,
        user_id: str,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set default station

        PUT /api/v2/users/{userId}/station/defaultstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:phone:assign, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-defaultstation--stationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/station/defaultstation/{stationId}',
            path_params={'userId': user_id, 'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_superiors(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.User]:
        """Get superiors

        GET /api/v2/users/{userId}/superiors
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--superiors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/superiors',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_trustors(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustorEntityListing:
        """List the organizations that have authorized/trusted the user.

        GET /api/v2/users/{userId}/trustors
        OAuth Scopes: users, users:readonly
        Permissions (ALL): authorization:orgTrustor:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--trustors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/trustors',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_user_verifiers(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerifierEntityListing:
        """Get a list of verifiers

        GET /api/v2/users/{userId}/verifiers
        OAuth Scopes: users, users:readonly
        Permissions (ANY): mfa:verifier:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/verifiers',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Get a verifier

        GET /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): mfa:verifier:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers--verifierId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        body: _schemas.UpdateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Update a verifier

        PUT /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users
        Permissions (ANY): mfa:verifier:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--verifiers--verifierId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a verifier

        DELETE /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users
        Permissions (ANY): mfa:verifier:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--verifiers--verifierId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncUsersApi:
    """Asynchronous Users API (130 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_users_activity_query(
        self,
        *,
        body: _schemas.UserActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/users/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_aggregates_jobs(
        self,
        *,
        body: _schemas.UserAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user aggregates asynchronously

        POST /api/v2/analytics/users/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user aggregates

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for user aggregates

        DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_aggregates_query(
        self,
        *,
        body: _schemas.UserAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAggregateQueryResponse:
        """Query for user aggregates

        POST /api/v2/analytics/users/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_details_jobs(
        self,
        *,
        body: _schemas.AsyncUserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user details asynchronously

        POST /api/v2/analytics/users/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/users/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user details

        GET /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request

        DELETE /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsAsyncQueryResponse:
        """Fetch a page of results for an async query

        GET /api/v2/analytics/users/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_details_query(
        self,
        *,
        body: _schemas.UserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsQueryResponse:
        """Query for user details

        POST /api/v2/analytics/users/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_observations_query(
        self,
        *,
        body: _schemas.UserObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserObservationQueryResponse:
        """Query for user observations

        POST /api/v2/analytics/users/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisionspermitted_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AuthzDivision]:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: name, permission
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisionspermitted_paged_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisionspermitted_paged_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the specified user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_subjects_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for the currently authenticated user.

        GET /api/v2/authorization/subjects/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_subject(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/authorization/subjects/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkadd(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant roles and divisions to a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkadd
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkadd',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkremove(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-remove grants from a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkremove
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkremove',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkreplace(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace subject's roles and divisions with the exact list supplied in the request.

        POST /api/v2/authorization/subjects/{subjectId}/bulkreplace
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add, authorization:grant:delete
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkreplace',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_divisions_query(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainUserDivisionsResultListing:
        """Gets all divisions for a particular user in an org.

        POST /api/v2/authorization/subjects/{subjectId}/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/query',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Make a grant of a role in a division

        POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a grant of a role in a division

        DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_profiles_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfileEntityListing:
        """Get a user profile listing

        GET /api/v2/profiles/users
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, id, jid, sortOrder, expand, integrationPresenceSource
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/profiles/users',
            query=query,
            query_collection_formats={'id': 'multi', 'jid': 'multi', 'expand': 'multi'},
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

    async def get_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get the list of available users.

        GET /api/v2/users
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder, expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi', 'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users(
        self,
        *,
        body: _schemas.CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Create user

        POST /api/v2/users
        OAuth Scopes: users
        Permissions (ANY): directory:user:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_users_bulk(
        self,
        *,
        body: list[_schemas.PatchUser] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Update bulk acd autoanswer on users. Max 50 users can be updated at a time.

        PATCH /api/v2/users/bulk
        OAuth Scopes: users
        Permissions (ANY): directory:organization:admin, directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_chats_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatItemCursorListing:
        """Get chats for a user

        GET /api/v2/users/chats/me
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, user:chats:view
        Query params: excludeClosed, includePresence, includeRoomOwners, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-chats-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/chats/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/users/customattributes/schemas
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_users_customattributes_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/users/customattributes/schemas
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-customattributes-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/customattributes/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/users/customattributes/schemas/coretypes
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get the core types from which all schemas are built.

        GET /api/v2/users/customattributes/schemas/coretypes/{coreTypeName}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/users/customattributes/schemas/limits
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-customattributes-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_users_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/users/customattributes/schemas/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): users:customAttributesSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-customattributes-schemas--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of a user schema

        GET /api/v2/users/customattributes/schemas/{schemaId}/versions
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_customattributes_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): users:customAttributesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_development_activities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityListing:
        """Get list of Development Activities

        GET /api/v2/users/development/activities
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Query params: userId, moduleId, interval, completionInterval, overdue, pass, pageSize, pageNumber, sortOrder, types, statuses, relationship
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/development/activities',
            query=query,
            query_collection_formats={'userId': 'multi', 'types': 'multi', 'statuses': 'multi', 'relationship': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users_development_activities_aggregates_query(
        self,
        *,
        body: _schemas.DevelopmentActivityAggregateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityAggregateResponse:
        """Retrieve aggregated development activity data

        POST /api/v2/users/development/activities/aggregates/query
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-development-activities-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/development/activities/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_development_activities_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivityListing:
        """Get list of Development Activities for current user

        GET /api/v2/users/development/activities/me
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Query params: moduleId, interval, completionInterval, overdue, pass, pageSize, pageNumber, sortOrder, types, statuses, relationship
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/development/activities/me',
            query=query,
            query_collection_formats={'types': 'multi', 'statuses': 'multi', 'relationship': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_development_activity(
        self,
        *,
        activity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DevelopmentActivity:
        """Get a Development Activity

        GET /api/v2/users/development/activities/{activityId}
        OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
        Permissions (ANY): coaching:appointment:view, learning:assignment:view
        Query params: type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities--activityId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/development/activities/{activityId}',
            path_params={'activityId': activity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_externalid_authority_name_external_key(
        self,
        *,
        authority_name: str,
        external_key: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Get the user associated with external identifier.

        GET /api/v2/users/externalid/{authorityName}/{externalKey}
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-externalid--authorityName---externalKey-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/externalid/{authorityName}/{externalKey}',
            path_params={'authorityName': authority_name, 'externalKey': external_key},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserMe:
        """Get current user details.

        GET /api/v2/users/me
        OAuth Scopes: user-basic-info
        Query params: expand, integrationPresenceSource, userCustomAttributeSchemaIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/me',
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users_me_password(
        self,
        *,
        body: _schemas.ChangeMyPasswordRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Change your password

        POST /api/v2/users/me/password
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-password
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/me/password',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_me_verifiers(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerifierEntityListing:
        """Get a list of my verifiers

        GET /api/v2/users/me/verifiers
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me-verifiers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/me/verifiers',
            headers=headers,
            timeout=timeout,
        )

    async def post_users_me_verifiers_totp(
        self,
        *,
        body: _schemas.CreateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateVerifierResponse:
        """Add a new TOTP verifier

        POST /api/v2/users/me/verifiers/totp
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/totp',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_me_verifiers_totp_verifier_id(
        self,
        *,
        verifier_id: str,
        body: _schemas.ValidateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Validate a TOTP verifier

        POST /api/v2/users/me/verifiers/totp/{verifierId}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp--verifierId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/totp/{verifierId}',
            path_params={'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_me_verifiers_webauthn_register(
        self,
        *,
        body: _schemas.FinishWebAuthnRegistrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Finish WebAuthn verifier registration

        POST /api/v2/users/me/verifiers/webauthn/register
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/webauthn/register',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_me_verifiers_webauthn_register_options(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BeginWebAuthnRegistrationResponse:
        """Begin WebAuthn verifier registration

        POST /api/v2/users/me/verifiers/webauthn/register/options
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register-options
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/me/verifiers/webauthn/register/options',
            headers=headers,
            timeout=timeout,
        )

    async def put_users_me_verifier(
        self,
        *,
        verifier_id: str,
        body: _schemas.UpdateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Update a verifier

        PUT /api/v2/users/me/verifiers/{verifierId}
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-me-verifiers--verifierId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/me/verifiers/{verifierId}',
            path_params={'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_users_me_verifier(
        self,
        *,
        verifier_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeleteVerifierResponse:
        """Delete a verifier

        DELETE /api/v2/users/me/verifiers/{verifierId}
        OAuth Scopes: users
        Query params: replacementDefaultVerifierId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-me-verifiers--verifierId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/me/verifiers/{verifierId}',
            path_params={'verifierId': verifier_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCursorEntityListing:
        """Get list of available users, paged by cursor token, No division filtering available so directory:user:view permission for all divisions is required

        GET /api/v2/users/query
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: cursor, pageSize, sortOrder, expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/query',
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users using the q64 value returned from a previous search

        GET /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, integrationPresenceSource
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users_search(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users

        POST /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_search_teams_assign(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users assigned to teams

        POST /api/v2/users/search/teams/assign
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/search/teams/assign',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_stations_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStations:
        """Get station information for self

        GET /api/v2/users/stations/me
        OAuth Scopes: users, users:readonly
        Permissions (ANY): telephony:selfStationAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-stations-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/stations/me',
            headers=headers,
            timeout=timeout,
        )

    async def delete_users_stations_me_associatedstation(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear self associated station

        DELETE /api/v2/users/stations/me/associatedstation
        OAuth Scopes: users
        Permissions (ANY): telephony:station:disassociateSelf
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-stations-me-associatedstation
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/stations/me/associatedstation',
            headers=headers,
            timeout=timeout,
        )

    async def put_users_stations_me_associatedstation_station_id(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set self associated station

        PUT /api/v2/users/stations/me/associatedstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:selfStationAssociation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-stations-me-associatedstation--stationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/stations/me/associatedstation/{stationId}',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_roles(
        self,
        *,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_roles(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Sets the user's roles

        PUT /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Get user.

        GET /api/v2/users/{userId}
        OAuth Scopes: users, users:readonly
        Query params: expand, integrationPresenceSource, userCustomAttributeSchemaIds, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'userCustomAttributeSchemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user(
        self,
        *,
        user_id: str,
        body: _schemas.UpdateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.User:
        """Update user

        PATCH /api/v2/users/{userId}
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete user

        DELETE /api/v2/users/{userId}
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:delete, directory:user:hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_adjacents(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Adjacents:
        """Get adjacents

        GET /api/v2/users/{userId}/adjacents
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--adjacents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/adjacents',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_callforwarding(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Get a user's CallForwarding

        GET /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users, users:readonly
        Permissions (ANY): conversation:callForwarding:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--callforwarding
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_callforwarding(
        self,
        *,
        user_id: str,
        body: _schemas.CallForwarding | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Update a user's CallForwarding

        PUT /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users
        Permissions (ANY): conversation:callForwarding:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--callforwarding
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_callforwarding(
        self,
        *,
        user_id: str,
        body: _schemas.CallForwarding | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallForwarding:
        """Patch a user's CallForwarding

        PATCH /api/v2/users/{userId}/callforwarding
        OAuth Scopes: users
        Permissions (ANY): conversation:callForwarding:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--callforwarding
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/callforwarding',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_user_customattributes(
        self,
        *,
        user_id: str,
        body: _schemas.UserCustomAttributesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes:
        """Create or update a single custom attributes record. Updating replaces all data with the provided fields.

        PUT /api/v2/users/{userId}/customattributes
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--customattributes
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/customattributes',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_customattributes(
        self,
        *,
        user_id: str,
        body: _schemas.UserCustomAttributesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes | None:
        """Update a single custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/users/{userId}/customattributes
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/customattributes',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_customattributes_bulk(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[dict[str, _t.Any]]:
        """Get multiple custom attributes records by schema ids

        GET /api/v2/users/{userId}/customattributes/bulk
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: schemaIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/customattributes/bulk',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'schemaIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_customattributes_bulk(
        self,
        *,
        user_id: str,
        body: list[_schemas.UserCustomAttributesUpdateRequest] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes | None:
        """Update multiple custom attributes records by amending the data with only the provided fields.

        PATCH /api/v2/users/{userId}/customattributes/bulk
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/customattributes/bulk',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_customattribute(
        self,
        *,
        user_id: str,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserCustomAttributes:
        """Get custom attributes by schema id

        GET /api/v2/users/{userId}/customattributes/{schemaId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/customattributes/{schemaId}',
            path_params={'userId': user_id, 'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_customattribute(
        self,
        *,
        user_id: str,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom attributes record.

        DELETE /api/v2/users/{userId}/customattributes/{schemaId}
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--customattributes--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/customattributes/{schemaId}',
            path_params={'userId': user_id, 'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_directreports(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.User]:
        """Get direct reports

        GET /api/v2/users/{userId}/directreports
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--directreports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/directreports',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_externalid(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserExternalIdentifier]:
        """Get the external identifiers for a user.

        GET /api/v2/users/{userId}/externalid
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/externalid',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_user_externalid(
        self,
        *,
        user_id: str,
        body: _schemas.UserExternalIdentifier | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserExternalIdentifier]:
        """Create mapping between external identifier and user. Limit 100 per entity.

        POST /api/v2/users/{userId}/externalid
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--externalid
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/externalid',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_externalid_authority_name(
        self,
        *,
        user_id: str,
        authority_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserExternalIdentifier:
        """Get the external identifier of user for an authority.

        GET /api/v2/users/{userId}/externalid/{authorityName}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid--authorityName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/externalid/{authorityName}',
            path_params={'userId': user_id, 'authorityName': authority_name},
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_externalid_authority_name_external_key(
        self,
        *,
        user_id: str,
        authority_name: str,
        external_key: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the external identifier for user.

        DELETE /api/v2/users/{userId}/externalid/{authorityName}/{externalKey}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--externalid--authorityName---externalKey-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/externalid/{authorityName}/{externalKey}',
            path_params={'userId': user_id, 'authorityName': authority_name, 'externalKey': external_key},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_favorites(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Deprecated; will be revived with new contract

        GET /api/v2/users/{userId}/favorites
        OAuth Scopes: users, users:readonly
        Query params: pageSize, pageNumber, sortOrder, expand
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--favorites
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/favorites',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Get a user's Geolocation

        GET /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        body: _schemas.Geolocation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Patch a user's Geolocation

        PATCH /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_user_invite(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send an activation email to the user

        POST /api/v2/users/{userId}/invite
        OAuth Scopes: users
        Permissions (ANY): admin, directory:organization:admin, directory:user:setPassword
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--invite
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/invite',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_outofoffice(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutOfOffice:
        """Get a OutOfOffice

        GET /api/v2/users/{userId}/outofoffice
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--outofoffice
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/outofoffice',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_outofoffice(
        self,
        *,
        user_id: str,
        body: _schemas.OutOfOffice | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutOfOffice:
        """Update an OutOfOffice

        PUT /api/v2/users/{userId}/outofoffice
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--outofoffice
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/outofoffice',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_user_password(
        self,
        *,
        user_id: str,
        body: _schemas.ChangePasswordRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Change a users password

        POST /api/v2/users/{userId}/password
        OAuth Scopes: users
        Permissions (ANY): directory:user:setPassword
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--password
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/password',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_profile(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfile:
        """Get user profile

        GET /api/v2/users/{userId}/profile
        OAuth Scopes: users, users:readonly
        Query params: expand, integrationPresenceSource
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profile
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/profile',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_profileskills(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """List profile skills for a user

        GET /api/v2/users/{userId}/profileskills
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:userProfile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profileskills
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/profileskills',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_profileskills(
        self,
        *,
        user_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Update profile skills for a user

        PUT /api/v2/users/{userId}/profileskills
        OAuth Scopes: users
        Permissions (ANY): directory:userProfile:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--profileskills
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/profileskills',
            path_params={'userId': user_id},
            body=body,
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

    async def get_user_routingstatus(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingStatus:
        """Fetch the routing status of a user

        GET /api/v2/users/{userId}/routingstatus
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingstatus
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/routingstatus',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_routingstatus(
        self,
        *,
        user_id: str,
        body: _schemas.RoutingStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingStatus:
        """Update the routing status of a user

        PUT /api/v2/users/{userId}/routingstatus
        OAuth Scopes: users
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingstatus
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/routingstatus',
            path_params={'userId': user_id},
            body=body,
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

    async def get_user_state(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserState:
        """Get user state information.

        GET /api/v2/users/{userId}/state
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:userStateChange:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--state
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/state',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_state(
        self,
        *,
        user_id: str,
        body: _schemas.UserState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserState:
        """Update user state information.

        PUT /api/v2/users/{userId}/state
        OAuth Scopes: users
        Permissions (ANY): directory:user:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--state
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/state',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_station(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStations:
        """Get station information for user

        GET /api/v2/users/{userId}/station
        OAuth Scopes: users, users:readonly
        Permissions (ANY): telephony:otherStationAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--station
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/station',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_station_associatedstation(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear associated station

        DELETE /api/v2/users/{userId}/station/associatedstation
        OAuth Scopes: users
        Permissions (ANY): telephony:station:disassociate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-associatedstation
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/station/associatedstation',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_station_associatedstation_station_id(
        self,
        *,
        user_id: str,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set associated station

        PUT /api/v2/users/{userId}/station/associatedstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:otherStationAssociation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-associatedstation--stationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/station/associatedstation/{stationId}',
            path_params={'userId': user_id, 'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_station_defaultstation(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear default station

        DELETE /api/v2/users/{userId}/station/defaultstation
        OAuth Scopes: users
        Permissions (ANY): telephony:phone:assign, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-defaultstation
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/station/defaultstation',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_station_defaultstation_station_id(
        self,
        *,
        user_id: str,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set default station

        PUT /api/v2/users/{userId}/station/defaultstation/{stationId}
        OAuth Scopes: users
        Permissions (ANY): telephony:phone:assign, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-defaultstation--stationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/station/defaultstation/{stationId}',
            path_params={'userId': user_id, 'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_superiors(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.User]:
        """Get superiors

        GET /api/v2/users/{userId}/superiors
        OAuth Scopes: users, users:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--superiors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/superiors',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_trustors(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustorEntityListing:
        """List the organizations that have authorized/trusted the user.

        GET /api/v2/users/{userId}/trustors
        OAuth Scopes: users, users:readonly
        Permissions (ALL): authorization:orgTrustor:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--trustors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/trustors',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_verifiers(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VerifierEntityListing:
        """Get a list of verifiers

        GET /api/v2/users/{userId}/verifiers
        OAuth Scopes: users, users:readonly
        Permissions (ANY): mfa:verifier:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/verifiers',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Get a verifier

        GET /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users, users:readonly
        Permissions (ANY): mfa:verifier:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers--verifierId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        body: _schemas.UpdateVerifierRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Verifier:
        """Update a verifier

        PUT /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users
        Permissions (ANY): mfa:verifier:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--verifiers--verifierId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_verifier(
        self,
        *,
        user_id: str,
        verifier_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a verifier

        DELETE /api/v2/users/{userId}/verifiers/{verifierId}
        OAuth Scopes: users
        Permissions (ANY): mfa:verifier:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--verifiers--verifierId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/verifiers/{verifierId}',
            path_params={'userId': user_id, 'verifierId': verifier_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UsersApi', 'AsyncUsersApi']
