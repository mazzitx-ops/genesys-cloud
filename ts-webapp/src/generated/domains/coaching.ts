/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Coaching (coaching)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Coaching_getCoachingAppointmentsParams {
  query: {
    /** The user IDs for which to retrieve appointments */
    userIds: string[];
    /** Interval to filter data by. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Appointment Statuses to filter by */
    statuses?: ("Scheduled" | "InProgress" | "Completed" | "InvalidSchedule")[];
    /** The facilitator IDs for which to retrieve appointments */
    facilitatorIds?: string[];
    /** Sort (by due date) either Asc or Desc */
    sortOrder?: "Desc" | "Asc";
    /** Relationships to filter by */
    relationships?: ("Creator" | "Facilitator" | "Attendee")[];
    /** Appointment completion start and end to filter by. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Overdue status to filter by */
    overdue?: "True" | "False" | "Any";
    /** Filter condition for interval */
    intervalCondition?: "StartsIn" | "Overlaps";
  };
}

export interface Coaching_postCoachingAppointmentsParams {
  /** The appointment to add */
  body: Schemas.CreateCoachingAppointmentRequest;
}

export interface Coaching_postCoachingAppointmentsAggregatesQueryParams {
  /** Aggregate Request */
  body: Schemas.CoachingAppointmentAggregateRequest;
}

export interface Coaching_getCoachingAppointmentsMeParams {
  query?: {
    /** Interval to filter data by. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Appointment Statuses to filter by */
    statuses?: ("Scheduled" | "InProgress" | "Completed" | "InvalidSchedule")[];
    /** The facilitator IDs for which to retrieve appointments */
    facilitatorIds?: string[];
    /** Sort (by due date) either Asc or Desc */
    sortOrder?: "Desc" | "Asc";
    /** Relationships to filter by */
    relationships?: ("Creator" | "Facilitator" | "Attendee")[];
    /** Appointment completion start and end to filter by. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Overdue status to filter by */
    overdue?: "True" | "False" | "Any";
    /** Filter condition for interval */
    intervalCondition?: "StartsIn" | "Overlaps";
  };
}

export interface Coaching_getCoachingAppointmentParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
}

export interface Coaching_patchCoachingAppointmentParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** The new version of the appointment */
  body: Schemas.UpdateCoachingAppointmentRequest;
}

export interface Coaching_deleteCoachingAppointmentParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
}

export interface Coaching_getCoachingAppointmentAnnotationsParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Coaching_postCoachingAppointmentAnnotationsParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** The annotation to add */
  body: Schemas.CoachingAnnotationCreateRequest;
}

export interface Coaching_getCoachingAppointmentAnnotationParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** The ID of the annotation. */
  annotationId: string;
}

export interface Coaching_patchCoachingAppointmentAnnotationParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** The ID of the annotation. */
  annotationId: string;
  /** The new version of the annotation */
  body: Schemas.CoachingAnnotation;
}

export interface Coaching_deleteCoachingAppointmentAnnotationParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** The ID of the annotation. */
  annotationId: string;
}

export interface Coaching_postCoachingAppointmentConversationsParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** body */
  body: Schemas.AddConversationRequest;
}

export interface Coaching_patchCoachingAppointmentStatusParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  /** Updated status of the coaching appointment */
  body: Schemas.CoachingAppointmentStatusRequest;
}

export interface Coaching_getCoachingAppointmentStatusesParams {
  /** The ID of the coaching appointment. */
  appointmentId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Coaching_getCoachingNotificationsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Indicates a field in the response which should be expanded. */
    expand?: "appointment"[];
  };
}

export interface Coaching_getCoachingNotificationParams {
  /** The ID of the notification. */
  notificationId: string;
  query?: {
    /** Indicates a field in the response which should be expanded. */
    expand?: "appointment"[];
  };
}

export interface Coaching_patchCoachingNotificationParams {
  /** The ID of the notification. */
  notificationId: string;
  /** Change the read state of a notification */
  body: Schemas.CoachingNotification;
}

export interface Coaching_postCoachingScheduleslotsJobsParams {
  /** The slots search request */
  body: Schemas.CoachingScheduleSlotsJobRequest;
}

export interface Coaching_getCoachingScheduleslotsJobParams {
  /** The ID of job */
  jobId: string;
}

export interface Coaching_postCoachingScheduleslotsQueryParams {
  /** The slot search request */
  body: Schemas.CoachingSlotsRequest;
}

/**
 * Coaching API (21 operations).
 * Schedule and manage coaching appointments
 * @see https://developer.genesys.cloud/routing/conversations/coaching-apis
 */
export class CoachingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get appointments for users and optional date range
   *
   * `GET /api/v2/coaching/appointments`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:appointment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments
   */
  async getCoachingAppointments(params: Coaching_getCoachingAppointmentsParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentResponseList> {
    return this.http.request<Schemas.CoachingAppointmentResponseList>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userIds: "multi", statuses: "multi", facilitatorIds: "multi", relationships: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new appointment
   *
   * `POST /api/v2/coaching/appointments`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:appointment:add, coaching:appointmentOnSchedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments
   */
  async postCoachingAppointments(params: Coaching_postCoachingAppointmentsParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentResponse | Schemas.CoachingAppointmentReference> {
    return this.http.request<Schemas.CoachingAppointmentResponse | Schemas.CoachingAppointmentReference>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/appointments",
      body: params.body,
    });
  }

  /**
   * Retrieve aggregated appointment data
   *
   * `POST /api/v2/coaching/appointments/aggregates/query`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:appointment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments-aggregates-query
   */
  async postCoachingAppointmentsAggregatesQuery(params: Coaching_postCoachingAppointmentsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentAggregateResponse> {
    return this.http.request<Schemas.CoachingAppointmentAggregateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/appointments/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Get my appointments for a given date range
   *
   * `GET /api/v2/coaching/appointments/me`
   * OAuth Scopes: coaching, coaching:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments-me
   */
  async getCoachingAppointmentsMe(params: Coaching_getCoachingAppointmentsMeParams = {}, options?: RequestOptions): Promise<Schemas.CoachingAppointmentResponseList> {
    return this.http.request<Schemas.CoachingAppointmentResponseList>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { statuses: "multi", facilitatorIds: "multi", relationships: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Retrieve an appointment
   *
   * Permission not required if you are the attendee, creator or facilitator of the appointment
   *
   * `GET /api/v2/coaching/appointments/{appointmentId}`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:appointment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId-
   */
  async getCoachingAppointment(params: Coaching_getCoachingAppointmentParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentResponse> {
    return this.http.request<Schemas.CoachingAppointmentResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments/{appointmentId}",
      pathParams: { appointmentId: params.appointmentId },
    });
  }

  /**
   * Update an existing appointment
   *
   * Permission not required if you are the creator or facilitator of the appointment
   *
   * `PATCH /api/v2/coaching/appointments/{appointmentId}`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:appointment:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId-
   */
  async patchCoachingAppointment(params: Coaching_patchCoachingAppointmentParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentResponse | Schemas.CoachingAppointmentReference> {
    return this.http.request<Schemas.CoachingAppointmentResponse | Schemas.CoachingAppointmentReference>({
      ...options,
      method: "PATCH",
      path: "/api/v2/coaching/appointments/{appointmentId}",
      pathParams: { appointmentId: params.appointmentId },
      body: params.body,
    });
  }

  /**
   * Delete an existing appointment
   *
   * Permission not required if you are the creator of the appointment
   *
   * `DELETE /api/v2/coaching/appointments/{appointmentId}`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:appointment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId-
   */
  async deleteCoachingAppointment(params: Coaching_deleteCoachingAppointmentParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentReference | void> {
    return this.http.request<Schemas.CoachingAppointmentReference | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/coaching/appointments/{appointmentId}",
      pathParams: { appointmentId: params.appointmentId },
    });
  }

  /**
   * Get a list of annotations.
   *
   * You must have the appropriate permission for the type of annotation you are creating. Permission not required if you are related to the appointment (only the creator or facilitator can view private annotations).
   *
   * `GET /api/v2/coaching/appointments/{appointmentId}/annotations`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations
   */
  async getCoachingAppointmentAnnotations(params: Coaching_getCoachingAppointmentAnnotationsParams, options?: RequestOptions): Promise<Schemas.CoachingAnnotationList> {
    return this.http.request<Schemas.CoachingAnnotationList>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments/{appointmentId}/annotations",
      pathParams: { appointmentId: params.appointmentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new annotation.
   *
   * You must have the appropriate permission for the type of annotation you are creating. Permission not required if you are related to the appointment (only the creator or facilitator can create private annotations).
   *
   * `POST /api/v2/coaching/appointments/{appointmentId}/annotations`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:annotation:add, coaching:privateAnnotation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--annotations
   */
  async postCoachingAppointmentAnnotations(params: Coaching_postCoachingAppointmentAnnotationsParams, options?: RequestOptions): Promise<Schemas.CoachingAnnotation> {
    return this.http.request<Schemas.CoachingAnnotation>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/appointments/{appointmentId}/annotations",
      pathParams: { appointmentId: params.appointmentId },
      body: params.body,
    });
  }

  /**
   * Retrieve an annotation.
   *
   * You must have the appropriate permission for the type of annotation you are creating. Permission not required if you are related to the appointment (only the creator or facilitator can view private annotations).
   *
   * `GET /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:annotation:view, coaching:privateAnnotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
   */
  async getCoachingAppointmentAnnotation(params: Coaching_getCoachingAppointmentAnnotationParams, options?: RequestOptions): Promise<Schemas.CoachingAnnotation> {
    return this.http.request<Schemas.CoachingAnnotation>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}",
      pathParams: { appointmentId: params.appointmentId, annotationId: params.annotationId },
    });
  }

  /**
   * Update an existing annotation.
   *
   * You must have the appropriate permission for the type of annotation you are updating. Permission not required if you are the creator or facilitator of the appointment
   *
   * `PATCH /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:annotation:edit, coaching:privateAnnotation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
   */
  async patchCoachingAppointmentAnnotation(params: Coaching_patchCoachingAppointmentAnnotationParams, options?: RequestOptions): Promise<Schemas.CoachingAnnotation> {
    return this.http.request<Schemas.CoachingAnnotation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}",
      pathParams: { appointmentId: params.appointmentId, annotationId: params.annotationId },
      body: params.body,
    });
  }

  /**
   * Delete an existing annotation
   *
   * You must have the appropriate permission for the type of annotation you are updating. Permission not required if you are the creator or facilitator of the appointment
   *
   * `DELETE /api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:annotation:delete, coaching:privateAnnotation:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-coaching-appointments--appointmentId--annotations--annotationId-
   */
  async deleteCoachingAppointmentAnnotation(params: Coaching_deleteCoachingAppointmentAnnotationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/coaching/appointments/{appointmentId}/annotations/{annotationId}",
      pathParams: { appointmentId: params.appointmentId, annotationId: params.annotationId },
    });
  }

  /**
   * Add a conversation to an appointment
   *
   * Permission not required if you are the creator or facilitator of the appointment
   *
   * `POST /api/v2/coaching/appointments/{appointmentId}/conversations`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:appointment:edit, coaching:appointmentConversation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-appointments--appointmentId--conversations
   */
  async postCoachingAppointmentConversations(params: Coaching_postCoachingAppointmentConversationsParams, options?: RequestOptions): Promise<Schemas.AddConversationResponse> {
    return this.http.request<Schemas.AddConversationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/appointments/{appointmentId}/conversations",
      pathParams: { appointmentId: params.appointmentId },
      body: params.body,
    });
  }

  /**
   * Update the status of a coaching appointment
   *
   * Permission not required if you are an attendee, creator or facilitator of the appointment
   *
   * `PATCH /api/v2/coaching/appointments/{appointmentId}/status`
   * OAuth Scopes: coaching
   * Permissions (ANY): coaching:appointmentStatus:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-appointments--appointmentId--status
   */
  async patchCoachingAppointmentStatus(params: Coaching_patchCoachingAppointmentStatusParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentStatusResponse> {
    return this.http.request<Schemas.CoachingAppointmentStatusResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/coaching/appointments/{appointmentId}/status",
      pathParams: { appointmentId: params.appointmentId },
      body: params.body,
    });
  }

  /**
   * Get the list of status changes for a coaching appointment.
   *
   * Permission not required if you are an attendee, creator or facilitator of the appointment
   *
   * `GET /api/v2/coaching/appointments/{appointmentId}/statuses`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:appointmentStatus:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-appointments--appointmentId--statuses
   */
  async getCoachingAppointmentStatuses(params: Coaching_getCoachingAppointmentStatusesParams, options?: RequestOptions): Promise<Schemas.CoachingAppointmentStatusResponseList> {
    return this.http.request<Schemas.CoachingAppointmentStatusResponseList>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/appointments/{appointmentId}/statuses",
      pathParams: { appointmentId: params.appointmentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve the list of your notifications.
   *
   * `GET /api/v2/coaching/notifications`
   * OAuth Scopes: coaching, coaching:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications
   */
  async getCoachingNotifications(params: Coaching_getCoachingNotificationsParams = {}, options?: RequestOptions): Promise<Schemas.CoachingNotificationList> {
    return this.http.request<Schemas.CoachingNotificationList>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/notifications",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get an existing notification
   *
   * Permission not required if you are the owner of the notification.
   *
   * `GET /api/v2/coaching/notifications/{notificationId}`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:notification:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-notifications--notificationId-
   */
  async getCoachingNotification(params: Coaching_getCoachingNotificationParams, options?: RequestOptions): Promise<Schemas.CoachingNotification> {
    return this.http.request<Schemas.CoachingNotification>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/notifications/{notificationId}",
      pathParams: { notificationId: params.notificationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an existing notification.
   *
   * Can only update your own notifications.
   *
   * `PATCH /api/v2/coaching/notifications/{notificationId}`
   * OAuth Scopes: coaching
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-coaching-notifications--notificationId-
   */
  async patchCoachingNotification(params: Coaching_patchCoachingNotificationParams, options?: RequestOptions): Promise<Schemas.CoachingNotification> {
    return this.http.request<Schemas.CoachingNotification>({
      ...options,
      method: "PATCH",
      path: "/api/v2/coaching/notifications/{notificationId}",
      pathParams: { notificationId: params.notificationId },
      body: params.body,
    });
  }

  /**
   * Start job to retrieve the slots where a coaching appointment can be scheduled.
   *
   * `POST /api/v2/coaching/scheduleslots/jobs`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:scheduleSlotJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-jobs
   */
  async postCoachingScheduleslotsJobs(params: Coaching_postCoachingScheduleslotsJobsParams, options?: RequestOptions): Promise<Schemas.CoachingScheduleSlotsJobResponse> {
    return this.http.request<Schemas.CoachingScheduleSlotsJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/scheduleslots/jobs",
      body: params.body,
    });
  }

  /**
   * Retrieve the status of the job for the slots where a coaching appointment can be scheduled.
   *
   * `GET /api/v2/coaching/scheduleslots/jobs/{jobId}`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:scheduleSlotJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-coaching-scheduleslots-jobs--jobId-
   */
  async getCoachingScheduleslotsJob(params: Coaching_getCoachingScheduleslotsJobParams, options?: RequestOptions): Promise<Schemas.CoachingScheduleSlotsJobResponse> {
    return this.http.request<Schemas.CoachingScheduleSlotsJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/coaching/scheduleslots/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get list of possible slots where a coaching appointment can be scheduled.
   *
   * `POST /api/v2/coaching/scheduleslots/query`
   * OAuth Scopes: coaching, coaching:readonly
   * Permissions (ANY): coaching:scheduleSlot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-coaching-scheduleslots-query
   */
  async postCoachingScheduleslotsQuery(params: Coaching_postCoachingScheduleslotsQueryParams, options?: RequestOptions): Promise<Schemas.CoachingSlotsResponse> {
    return this.http.request<Schemas.CoachingSlotsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/coaching/scheduleslots/query",
      body: params.body,
    });
  }

}
