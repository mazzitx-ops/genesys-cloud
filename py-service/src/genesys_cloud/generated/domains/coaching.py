"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Coaching (coaching) — 21 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class CoachingApi:
    """Synchronous Coaching API (21 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_coaching_appointments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponseList:
        """Get appointments for users and optional date range

        GET /api/v2/coaching/appointments
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Query params: userIds, interval, pageNumber, pageSize, statuses, facilitatorIds, sortOrder, relationships, completionInterval, overdue, intervalCondition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments',
            query=query,
            query_collection_formats={'userIds': 'multi', 'statuses': 'multi', 'facilitatorIds': 'multi', 'relationships': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_appointments(
        self,
        *,
        body: _schemas.CreateCoachingAppointmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse | _schemas.CoachingAppointmentReference:
        """Create a new appointment

        POST /api/v2/coaching/appointments
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:add, coaching:appointmentOnSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_appointments_aggregates_query(
        self,
        *,
        body: _schemas.CoachingAppointmentAggregateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentAggregateResponse:
        """Retrieve aggregated appointment data

        POST /api/v2/coaching/appointments/aggregates/query
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_appointments_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponseList:
        """Get my appointments for a given date range

        GET /api/v2/coaching/appointments/me
        OAuth Scopes: coaching, coaching:readonly
        Query params: interval, pageNumber, pageSize, statuses, facilitatorIds, sortOrder, relationships, completionInterval, overdue, intervalCondition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/me',
            query=query,
            query_collection_formats={'statuses': 'multi', 'facilitatorIds': 'multi', 'relationships': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_appointment(
        self,
        *,
        appointment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse:
        """Retrieve an appointment

        GET /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_coaching_appointment(
        self,
        *,
        appointment_id: str,
        body: _schemas.UpdateCoachingAppointmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse | _schemas.CoachingAppointmentReference:
        """Update an existing appointment

        PATCH /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_coaching_appointment(
        self,
        *,
        appointment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentReference | None:
        """Delete an existing appointment

        DELETE /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_appointment_annotations(
        self,
        *,
        appointment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotationList:
        """Get a list of annotations.

        GET /api/v2/coaching/appointments/{appointmentId}/annotations
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations',
            path_params={'appointmentId': appointment_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_appointment_annotations(
        self,
        *,
        appointment_id: str,
        body: _schemas.CoachingAnnotationCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Create a new annotation.

        POST /api/v2/coaching/appointments/{appointmentId}/annotations
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:add, coaching:privateAnnotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--annotations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Retrieve an annotation.

        GET /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        body: _schemas.CoachingAnnotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Update an existing annotation.

        PATCH /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:edit, coaching:privateAnnotation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an existing annotation

        DELETE /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:delete, coaching:privateAnnotation:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_appointment_conversations(
        self,
        *,
        appointment_id: str,
        body: _schemas.AddConversationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AddConversationResponse:
        """Add a conversation to an appointment

        POST /api/v2/coaching/appointments/{appointmentId}/conversations
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:edit, coaching:appointmentConversation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--conversations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/{appointmentId}/conversations',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_coaching_appointment_status(
        self,
        *,
        appointment_id: str,
        body: _schemas.CoachingAppointmentStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentStatusResponse:
        """Update the status of a coaching appointment

        PATCH /api/v2/coaching/appointments/{appointmentId}/status
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointmentStatus:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--status
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}/status',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_appointment_statuses(
        self,
        *,
        appointment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentStatusResponseList:
        """Get the list of status changes for a coaching appointment.

        GET /api/v2/coaching/appointments/{appointmentId}/statuses
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointmentStatus:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--statuses
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/statuses',
            path_params={'appointmentId': appointment_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_notifications(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotificationList:
        """Retrieve the list of your notifications.

        GET /api/v2/coaching/notifications
        OAuth Scopes: coaching, coaching:readonly
        Query params: pageNumber, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/notifications',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_notification(
        self,
        *,
        notification_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotification:
        """Get an existing notification

        GET /api/v2/coaching/notifications/{notificationId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:notification:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications--notificationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/notifications/{notificationId}',
            path_params={'notificationId': notification_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_coaching_notification(
        self,
        *,
        notification_id: str,
        body: _schemas.CoachingNotification | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotification:
        """Update an existing notification.

        PATCH /api/v2/coaching/notifications/{notificationId}
        OAuth Scopes: coaching
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-notifications--notificationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/coaching/notifications/{notificationId}',
            path_params={'notificationId': notification_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_scheduleslots_jobs(
        self,
        *,
        body: _schemas.CoachingScheduleSlotsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingScheduleSlotsJobResponse:
        """Start job to retrieve the slots where a coaching appointment can be scheduled.

        POST /api/v2/coaching/scheduleslots/jobs
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlotJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/scheduleslots/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_coaching_scheduleslots_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingScheduleSlotsJobResponse:
        """Retrieve the status of the job for the slots where a coaching appointment can be scheduled.

        GET /api/v2/coaching/scheduleslots/jobs/{jobId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlotJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-scheduleslots-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/coaching/scheduleslots/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_coaching_scheduleslots_query(
        self,
        *,
        body: _schemas.CoachingSlotsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingSlotsResponse:
        """Get list of possible slots where a coaching appointment can be scheduled.

        POST /api/v2/coaching/scheduleslots/query
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/coaching/scheduleslots/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncCoachingApi:
    """Asynchronous Coaching API (21 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_coaching_appointments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponseList:
        """Get appointments for users and optional date range

        GET /api/v2/coaching/appointments
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Query params: userIds, interval, pageNumber, pageSize, statuses, facilitatorIds, sortOrder, relationships, completionInterval, overdue, intervalCondition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments',
            query=query,
            query_collection_formats={'userIds': 'multi', 'statuses': 'multi', 'facilitatorIds': 'multi', 'relationships': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_appointments(
        self,
        *,
        body: _schemas.CreateCoachingAppointmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse | _schemas.CoachingAppointmentReference:
        """Create a new appointment

        POST /api/v2/coaching/appointments
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:add, coaching:appointmentOnSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_appointments_aggregates_query(
        self,
        *,
        body: _schemas.CoachingAppointmentAggregateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentAggregateResponse:
        """Retrieve aggregated appointment data

        POST /api/v2/coaching/appointments/aggregates/query
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_appointments_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponseList:
        """Get my appointments for a given date range

        GET /api/v2/coaching/appointments/me
        OAuth Scopes: coaching, coaching:readonly
        Query params: interval, pageNumber, pageSize, statuses, facilitatorIds, sortOrder, relationships, completionInterval, overdue, intervalCondition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/me',
            query=query,
            query_collection_formats={'statuses': 'multi', 'facilitatorIds': 'multi', 'relationships': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_appointment(
        self,
        *,
        appointment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse:
        """Retrieve an appointment

        GET /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_coaching_appointment(
        self,
        *,
        appointment_id: str,
        body: _schemas.UpdateCoachingAppointmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentResponse | _schemas.CoachingAppointmentReference:
        """Update an existing appointment

        PATCH /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_coaching_appointment(
        self,
        *,
        appointment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentReference | None:
        """Delete an existing appointment

        DELETE /api/v2/coaching/appointments/{appointmentId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/coaching/appointments/{appointmentId}',
            path_params={'appointmentId': appointment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_appointment_annotations(
        self,
        *,
        appointment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotationList:
        """Get a list of annotations.

        GET /api/v2/coaching/appointments/{appointmentId}/annotations
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations',
            path_params={'appointmentId': appointment_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_appointment_annotations(
        self,
        *,
        appointment_id: str,
        body: _schemas.CoachingAnnotationCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Create a new annotation.

        POST /api/v2/coaching/appointments/{appointmentId}/annotations
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:add, coaching:privateAnnotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--annotations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Retrieve an annotation.

        GET /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        body: _schemas.CoachingAnnotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAnnotation:
        """Update an existing annotation.

        PATCH /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:edit, coaching:privateAnnotation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_coaching_appointment_annotation(
        self,
        *,
        appointment_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an existing annotation

        DELETE /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}
        OAuth Scopes: coaching
        Permissions (ANY): coaching:annotation:delete, coaching:privateAnnotation:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}',
            path_params={'appointmentId': appointment_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_appointment_conversations(
        self,
        *,
        appointment_id: str,
        body: _schemas.AddConversationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AddConversationResponse:
        """Add a conversation to an appointment

        POST /api/v2/coaching/appointments/{appointmentId}/conversations
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointment:edit, coaching:appointmentConversation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--conversations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/appointments/{appointmentId}/conversations',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_coaching_appointment_status(
        self,
        *,
        appointment_id: str,
        body: _schemas.CoachingAppointmentStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentStatusResponse:
        """Update the status of a coaching appointment

        PATCH /api/v2/coaching/appointments/{appointmentId}/status
        OAuth Scopes: coaching
        Permissions (ANY): coaching:appointmentStatus:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--status
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/coaching/appointments/{appointmentId}/status',
            path_params={'appointmentId': appointment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_appointment_statuses(
        self,
        *,
        appointment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingAppointmentStatusResponseList:
        """Get the list of status changes for a coaching appointment.

        GET /api/v2/coaching/appointments/{appointmentId}/statuses
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:appointmentStatus:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--statuses
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/appointments/{appointmentId}/statuses',
            path_params={'appointmentId': appointment_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_notifications(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotificationList:
        """Retrieve the list of your notifications.

        GET /api/v2/coaching/notifications
        OAuth Scopes: coaching, coaching:readonly
        Query params: pageNumber, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/notifications',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_notification(
        self,
        *,
        notification_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotification:
        """Get an existing notification

        GET /api/v2/coaching/notifications/{notificationId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:notification:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications--notificationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/notifications/{notificationId}',
            path_params={'notificationId': notification_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_coaching_notification(
        self,
        *,
        notification_id: str,
        body: _schemas.CoachingNotification | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingNotification:
        """Update an existing notification.

        PATCH /api/v2/coaching/notifications/{notificationId}
        OAuth Scopes: coaching
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-notifications--notificationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/coaching/notifications/{notificationId}',
            path_params={'notificationId': notification_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_scheduleslots_jobs(
        self,
        *,
        body: _schemas.CoachingScheduleSlotsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingScheduleSlotsJobResponse:
        """Start job to retrieve the slots where a coaching appointment can be scheduled.

        POST /api/v2/coaching/scheduleslots/jobs
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlotJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/scheduleslots/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_coaching_scheduleslots_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingScheduleSlotsJobResponse:
        """Retrieve the status of the job for the slots where a coaching appointment can be scheduled.

        GET /api/v2/coaching/scheduleslots/jobs/{jobId}
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlotJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-scheduleslots-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/coaching/scheduleslots/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_coaching_scheduleslots_query(
        self,
        *,
        body: _schemas.CoachingSlotsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoachingSlotsResponse:
        """Get list of possible slots where a coaching appointment can be scheduled.

        POST /api/v2/coaching/scheduleslots/query
        OAuth Scopes: coaching, coaching:readonly
        Permissions (ANY): coaching:scheduleSlot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/coaching/scheduleslots/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['CoachingApi', 'AsyncCoachingApi']
