/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Users (users)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Users_postAnalyticsUsersActivityQueryParams {
  /** query */
  body: Schemas.UserActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Users_postAnalyticsUsersAggregatesJobsParams {
  /** query */
  body: Schemas.UserAsyncAggregationQuery;
}

export interface Users_getAnalyticsUsersAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Users_deleteAnalyticsUsersAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Users_getAnalyticsUsersAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Users_postAnalyticsUsersAggregatesQueryParams {
  /** query */
  body: Schemas.UserAggregationQuery;
}

export interface Users_postAnalyticsUsersDetailsJobsParams {
  /** query */
  body: Schemas.AsyncUserDetailsQuery;
}

export interface Users_getAnalyticsUsersDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Users_deleteAnalyticsUsersDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Users_getAnalyticsUsersDetailsJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** The desired maximum number of results */
    pageSize?: number;
  };
}

export interface Users_postAnalyticsUsersDetailsQueryParams {
  /** query */
  body: Schemas.UserDetailsQuery;
}

export interface Users_postAnalyticsUsersObservationsQueryParams {
  /** query */
  body: Schemas.UserObservationQuery;
}

export interface Users_getAuthorizationDivisionspermittedMeParams {
  query: {
    /** Search term to filter by division name */
    name?: string;
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
  };
}

export interface Users_getAuthorizationDivisionspermittedPagedMeParams {
  query: {
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Users_getAuthorizationDivisionspermittedPagedSubjectIdParams {
  /** Subject ID (user or group) */
  subjectId: string;
  query: {
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Users_getAuthorizationSubjectsMeParams {
  query?: {
    /** Include multiple entries with the same role and division but different subjects */
    includeDuplicates?: "true" | "false";
    /** Include full role data with permission policies for each grant */
    includeFullRoles?: "true" | "false";
  };
}

export interface Users_getAuthorizationSubjectParams {
  /** Subject ID (user or group) */
  subjectId: string;
  query?: {
    /** Include multiple entries with the same role and division but different subjects */
    includeDuplicates?: "true" | "false";
    /** Include full role data with permission policies for each grant */
    includeFullRoles?: "true" | "false";
  };
}

export interface Users_postAuthorizationSubjectBulkaddParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
  query?: {
    /** what the type of the subject is (PC_GROUP, PC_USER or PC_OAUTH_CLIENT) */
    subjectType?: string;
  };
}

export interface Users_postAuthorizationSubjectBulkremoveParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
}

export interface Users_postAuthorizationSubjectBulkreplaceParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
  query?: {
    /** what the type of the subject is (PC_GROUP, PC_USER or PC_OAUTH_CLIENT) */
    subjectType?: string;
  };
}

export interface Users_postAuthorizationSubjectDivisionsQueryParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** DivisionPermissionQuery */
  body: string[];
}

export interface Users_postAuthorizationSubjectDivisionRoleParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** the id of the division to which to make the grant */
  divisionId: string;
  /** the id of the role to grant */
  roleId: string;
  query?: {
    /** what the type of the subject is: PC_GROUP, PC_USER or PC_OAUTH_CLIENT (note: for cross-org authorization, please use the Organization Authorization endpoints) */
    subjectType?: string;
  };
}

export interface Users_deleteAuthorizationSubjectDivisionRoleParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** the id of the division of the grant */
  divisionId: string;
  /** the id of the role of the grant */
  roleId: string;
}

export interface Users_getFieldconfigParams {
  query: {
    /** Field type */
    type: "person" | "group" | "org";
  };
}

export interface Users_getProfilesUsersParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** id */
    id?: string[];
    /** jid */
    jid?: string[];
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization")[];
    /** Gets an integration presence for users instead of their defaults. This parameter will only be used when presence is provided as an "expand". */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
  };
}

export interface Users_putRoutingDirectroutingbackupSettingsMeParams {
  /** directRoutingBackup */
  body: Schemas.AgentDirectRoutingBackupSettings;
}

export interface Users_getRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
}

export interface Users_putRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
  /** directRoutingBackup */
  body: Schemas.AgentDirectRoutingBackupSettings;
}

export interface Users_deleteRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
}

export interface Users_getRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
}

export interface Users_putRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
  /** utilization */
  body: Schemas.UtilizationRequest;
}

export interface Users_deleteRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
}

export interface Users_getUsersParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** A list of user IDs to fetch by bulk */
    id?: string[];
    /** A list of jabberIds to fetch by bulk (cannot be used with the "id" parameter) */
    jabberId?: string[];
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Which fields, if any, to expand. Note, expand parameters are resolved with a best effort approach and not guaranteed to be returned. If requested expand information is absolutely required, it's recommended to use specific API requests instead. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
    /** Gets an integration presence for users instead of their defaults. This parameter will only be used when presence is provided as an "expand". When using this parameter the maximum number of users that can be returned is 100. */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
    /** Gets custom user attribute values for given schemas set for user. This parameter will only be used when customAttributes is provided as an "expand". The maximum number of schemaIds that can be requested is 5 */
    userCustomAttributeSchemaIds?: string[];
    /** Only list users of this state */
    state?: "active" | "inactive" | "deleted" | "any";
  };
}

export interface Users_postUsersParams {
  /** User */
  body: Schemas.CreateUser;
}

export interface Users_patchUsersBulkParams {
  /** Users */
  body: Schemas.PatchUser[];
}

export interface Users_getUsersChatsMeParams {
  query?: {
    /** Whether or not to exclude closed chats */
    excludeClosed?: boolean;
    /** Whether or not to include user presence */
    includePresence?: boolean;
    /** Whether or not to include room owners */
    includeRoomOwners?: boolean;
    /** The key to start after */
    after?: string;
  };
}

export interface Users_postUsersCustomattributesSchemasParams {
  /** Schema */
  body: Schemas.DataSchema;
}

export interface Users_getUsersCustomattributesSchemasCoretypeParams {
  /** Name of the core type */
  coreTypeName: string;
}

export interface Users_getUsersCustomattributesSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface Users_putUsersCustomattributesSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Data Schema */
  body: Schemas.DataSchema;
}

export interface Users_deleteUsersCustomattributesSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface Users_getUsersCustomattributesSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface Users_getUsersCustomattributesSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface Users_getUsersDevelopmentActivitiesParams {
  query?: {
    /** Specifies the list of user IDs to be queried, up to 100 user IDs. It searches for any relationship for the userId. */
    userId?: string[];
    /** Specifies the ID of the learning module. */
    moduleId?: string;
    /** Specifies the dateDue range to be queried. Milliseconds will be truncated. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Specifies the range of completion dates to be used for filtering. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Specifies if non-overdue, overdue, or all activities are returned. If not specified, all activities are returned */
    overdue?: "True" | "False" | "Any";
    /** Specifies if only the failed (pass is "False") or passed (pass is "True") activities are returned. If pass is "Any" or if the pass parameter is not supplied, all activities are returned */
    pass?: "True" | "False" | "Any";
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Specifies result set sort order sorted by the date due; if not specified, default sort order is descending (Desc) */
    sortOrder?: "Asc" | "Desc";
    /** Specifies the activity types. Informational, AssessedContent and Assessment are deprecated */
    types?: ("Informational" | "Coaching" | "AssessedContent" | "Assessment" | "External" | "Native")[];
    /** Specifies the activity statuses to filter by */
    statuses?: ("Planned" | "InProgress" | "Completed" | "InvalidSchedule" | "NotCompleted")[];
    /** Specifies how the current user relation should be interpreted, and filters the activities returned to only the activities that have the specified relationship. If a value besides Attendee is specified, it will only return Coaching Appointments. If not specified, no filtering is applied. */
    relationship?: ("Creator" | "Facilitator" | "Attendee")[];
  };
}

export interface Users_postUsersDevelopmentActivitiesAggregatesQueryParams {
  /** Aggregate Request */
  body: Schemas.DevelopmentActivityAggregateParam;
}

export interface Users_getUsersDevelopmentActivitiesMeParams {
  query?: {
    /** Specifies the ID of the learning module. */
    moduleId?: string;
    /** Specifies the dateDue range to be queried. Milliseconds will be truncated. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Specifies the range of completion dates to be used for filtering. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Specifies if non-overdue, overdue, or all activities are returned. If not specified, all activities are returned */
    overdue?: "True" | "False" | "Any";
    /** Specifies if only the failed (pass is "False") or passed (pass is "True") activities are returned. If pass is "Any" or if the pass parameter is not supplied, all activities are returned */
    pass?: "True" | "False" | "Any";
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Specifies result set sort order sorted by the date due; if not specified, default sort order is descending (Desc) */
    sortOrder?: "Asc" | "Desc";
    /** Specifies the activity types. Informational, AssessedContent and Assessment are deprecated */
    types?: ("Informational" | "Coaching" | "AssessedContent" | "Assessment" | "External" | "Native")[];
    /** Specifies the activity statuses to filter by */
    statuses?: ("Planned" | "InProgress" | "Completed" | "InvalidSchedule" | "NotCompleted")[];
    /** Specifies how the current user relation should be interpreted, and filters the activities returned to only the activities that have the specified relationship. If a value besides Attendee is specified, it will only return Coaching Appointments. If not specified, no filtering is applied. */
    relationship?: ("Creator" | "Facilitator" | "Attendee")[];
  };
}

export interface Users_getUsersDevelopmentActivityParams {
  /** Specifies the activity ID, maps to either assignment or appointment ID */
  activityId: string;
  query: {
    /** Specifies the activity type. Informational, AssessedContent and Assessment are deprecated */
    type: "Informational" | "Coaching" | "AssessedContent" | "Assessment" | "External" | "Native";
  };
}

export interface Users_getUsersExternalidAuthorityNameExternalKeyParams {
  /** Authority Name */
  authorityName: string;
  /** External Key */
  externalKey: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Users_getUsersMeParams {
  query?: {
    /** Which fields, if any, to expand. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent" | "date" | "geolocationsettings" | "organization" | "presencedefinitions" | "divisionedpresencedefinitions" | "locationdefinitions" | "orgauthorization" | "orgproducts" | "favorites" | "superiors" | "directreports" | "adjacents" | "routingskills" | "routinglanguages" | "fieldconfigs" | "token" | "trustors" | "logCapture" | "autoanswersettings")[];
    /** Get your presence for a given integration. This parameter will only be used when presence is provided as an "expand". */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
    /** Gets custom user attribute values for given schemas set for user. This parameter will only be used when customAttributes is provided as an "expand". The maximum number of schemaIds that can be requested is 100 */
    userCustomAttributeSchemaIds?: string[];
  };
}

export interface Users_postUsersMePasswordParams {
  /** Password */
  body: Schemas.ChangeMyPasswordRequest;
}

export interface Users_postUsersMeVerifiersTotpParams {
  /** Verifier */
  body: Schemas.CreateVerifierRequest;
}

export interface Users_postUsersMeVerifiersTotpVerifierIdParams {
  /** Verifier ID */
  verifierId: string;
  /** Verifier Validate */
  body: Schemas.ValidateVerifierRequest;
}

export interface Users_postUsersMeVerifiersWebauthnRegisterParams {
  /** WebAuthn registration result */
  body: Schemas.FinishWebAuthnRegistrationRequest;
}

export interface Users_putUsersMeVerifierParams {
  /** Verifier ID */
  verifierId: string;
  /** Verifier Update */
  body: Schemas.UpdateVerifierRequest;
}

export interface Users_deleteUsersMeVerifierParams {
  /** Verifier ID */
  verifierId: string;
  query?: {
    /** The ID of an enabled verifier to make the default after deleting the current default */
    replacementDefaultVerifierId?: string;
  };
}

export interface Users_getUsersQueryParams {
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
    /** Page size */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ASC" | "DESC";
    /** Which fields, if any, to expand. Note, expand parameters are resolved with a best effort approach and not guaranteed to be returned. If requested expand information is absolutely required, it's recommended to use specific API requests instead. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
    /** Gets an integration presence for users instead of their defaults. This parameter will only be used when presence is provided as an "expand". When using this parameter the maximum number of users that can be returned is 100. */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
    /** Gets custom user attribute values for given schemas set for user. This parameter will only be used when customAttributes is provided as an "expand". The maximum number of schemaIds that can be requested is 5 */
    userCustomAttributeSchemaIds?: string[];
    /** Only list users of this state */
    state?: "active" | "inactive" | "deleted" | "any";
  };
}

export interface Users_getUsersSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
    /** integrationPresenceSource */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
  };
}

export interface Users_postUsersSearchParams {
  /** Search request options */
  body: Schemas.UserSearchRequest;
}

export interface Users_postUsersSearchTeamsAssignParams {
  /** Search request options */
  body: Schemas.UserSearchRequest;
}

export interface Users_putUsersStationsMeAssociatedstationStationIdParams {
  /** stationId */
  stationId: string;
}

export interface Users_getUserRolesParams {
  /** User ID */
  subjectId: string;
}

export interface Users_putUserRolesParams {
  /** User ID */
  subjectId: string;
  /** List of roles */
  body: string[];
}

export interface Users_getUserParams {
  /** User ID */
  userId: string;
  query?: {
    /** Which fields, if any, to expand. Note, expand parameters are resolved with a best effort approach and not guaranteed to be returned. If requested expand information is absolutely required, it's recommended to use specific API requests instead. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
    /** Gets an integration presence for a user instead of their default. */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
    /** Gets custom user attribute values for given schemas set for user. This parameter will only be used when customAttributes is provided as an "expand". The maximum number of schemaIds that can be requested is 100 */
    userCustomAttributeSchemaIds?: string[];
    /** Search for a user with this state */
    state?: "active" | "deleted";
  };
}

export interface Users_patchUserParams {
  /** User ID */
  userId: string;
  /** User */
  body: Schemas.UpdateUser;
}

export interface Users_deleteUserParams {
  /** User ID */
  userId: string;
}

export interface Users_getUserAdjacentsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Users_getUserCallforwardingParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserCallforwardingParams {
  /** User ID */
  userId: string;
  /** Call forwarding */
  body: Schemas.CallForwarding;
}

export interface Users_patchUserCallforwardingParams {
  /** User ID */
  userId: string;
  /** Call forwarding */
  body: Schemas.CallForwarding;
}

export interface Users_putUserCustomattributesParams {
  /** user ID */
  userId: string;
  body: Schemas.UserCustomAttributesUpdateRequest;
}

export interface Users_patchUserCustomattributesParams {
  /** user ID */
  userId: string;
  body: Schemas.UserCustomAttributesUpdateRequest;
}

export interface Users_getUserCustomattributesBulkParams {
  /** user ID */
  userId: string;
  query: {
    schemaIds: string[];
  };
}

export interface Users_patchUserCustomattributesBulkParams {
  /** user ID */
  userId: string;
  body: Schemas.UserCustomAttributesUpdateRequest[];
}

export interface Users_getUserCustomattributeParams {
  /** user ID */
  userId: string;
  /** schemaId */
  schemaId: string;
}

export interface Users_deleteUserCustomattributeParams {
  /** user ID */
  userId: string;
  /** schemaId */
  schemaId: string;
}

export interface Users_getUserDirectreportsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Users_getUserExternalidParams {
  /** User ID */
  userId: string;
}

export interface Users_postUserExternalidParams {
  /** User ID */
  userId: string;
  body: Schemas.UserExternalIdentifier;
}

export interface Users_getUserExternalidAuthorityNameParams {
  /** User ID */
  userId: string;
  /** Authority Name */
  authorityName: string;
}

export interface Users_deleteUserExternalidAuthorityNameExternalKeyParams {
  /** User ID */
  userId: string;
  /** Authority Name */
  authorityName: string;
  /** External Key */
  externalKey: string;
}

export interface Users_getUserFavoritesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: string;
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Users_getUserGeolocationParams {
  /** user Id */
  userId: string;
  /** client Id */
  clientId: string;
}

export interface Users_patchUserGeolocationParams {
  /** user Id */
  userId: string;
  /** client Id */
  clientId: string;
  /** Geolocation */
  body: Schemas.Geolocation;
}

export interface Users_postUserInviteParams {
  /** User ID */
  userId: string;
  query?: {
    /** Resend the invitation even if one is already outstanding */
    force?: boolean;
  };
}

export interface Users_getUserOutofofficeParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserOutofofficeParams {
  /** User ID */
  userId: string;
  /** The updated OutOffOffice */
  body: Schemas.OutOfOffice;
}

export interface Users_postUserPasswordParams {
  /** User ID */
  userId: string;
  /** Password */
  body: Schemas.ChangePasswordRequest;
}

export interface Users_getUserProfileParams {
  /** userId */
  userId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes")[];
    /** Gets an integration presence for a user instead of their default. */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
  };
}

export interface Users_getUserProfileskillsParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserProfileskillsParams {
  /** User ID */
  userId: string;
  /** Skills */
  body: string[];
}

export interface Users_getUserQueuesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Is joined to the queue */
    joined?: boolean;
    /** Division ID(s) */
    divisionId?: string[];
  };
}

export interface Users_patchUserQueuesParams {
  /** User ID */
  userId: string;
  /** User Queues */
  body: Schemas.UserQueue[];
  query?: {
    /** Division ID(s) */
    divisionId?: string[];
  };
}

export interface Users_patchUserQueueParams {
  /** Queue ID */
  queueId: string;
  /** User ID */
  userId: string;
  /** Queue Member */
  body: Schemas.UserQueue;
}

export interface Users_getUserRoutinglanguagesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Users_postUserRoutinglanguagesParams {
  /** User ID */
  userId: string;
  /** Language */
  body: Schemas.UserRoutingLanguagePost;
}

export interface Users_patchUserRoutinglanguagesBulkParams {
  /** User ID */
  userId: string;
  /** Language */
  body: Schemas.UserRoutingLanguagePost[];
}

export interface Users_patchUserRoutinglanguageParams {
  /** User ID */
  userId: string;
  /** languageId */
  languageId: string;
  /** Language */
  body: Schemas.UserRoutingLanguage;
}

export interface Users_deleteUserRoutinglanguageParams {
  /** User ID */
  userId: string;
  /** languageId */
  languageId: string;
}

export interface Users_getUserRoutingskillsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Users_postUserRoutingskillsParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost;
}

export interface Users_putUserRoutingskillsBulkParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost[];
}

export interface Users_patchUserRoutingskillsBulkParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost[];
}

export interface Users_putUserRoutingskillParams {
  /** User ID */
  userId: string;
  /** skillId */
  skillId: string;
  /** Skill */
  body: Schemas.UserRoutingSkill;
}

export interface Users_deleteUserRoutingskillParams {
  /** User ID */
  userId: string;
  /** skillId */
  skillId: string;
}

export interface Users_getUserRoutingstatusParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserRoutingstatusParams {
  /** User ID */
  userId: string;
  /** Routing Status */
  body: Schemas.RoutingStatus;
}

export interface Users_getUserSkillgroupsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** The cursor that points to the next page */
    after?: string;
    /** The cursor that points to the previous page */
    before?: string;
  };
}

export interface Users_getUserStateParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserStateParams {
  /** User ID */
  userId: string;
  /** User */
  body: Schemas.UserState;
}

export interface Users_getUserStationParams {
  /** User ID */
  userId: string;
}

export interface Users_deleteUserStationAssociatedstationParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserStationAssociatedstationStationIdParams {
  /** User ID */
  userId: string;
  /** stationId */
  stationId: string;
}

export interface Users_deleteUserStationDefaultstationParams {
  /** User ID */
  userId: string;
}

export interface Users_putUserStationDefaultstationStationIdParams {
  /** User ID */
  userId: string;
  /** stationId */
  stationId: string;
}

export interface Users_getUserSuperiorsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Users_getUserTrustorsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Users_getUserVerifiersParams {
  /** User ID */
  userId: string;
}

export interface Users_getUserVerifierParams {
  /** User ID */
  userId: string;
  /** Verifier ID */
  verifierId: string;
}

export interface Users_putUserVerifierParams {
  /** User ID */
  userId: string;
  /** Verifier ID */
  verifierId: string;
  /** Verifier Update */
  body: Schemas.UpdateVerifierRequest;
}

export interface Users_deleteUserVerifierParams {
  /** User ID */
  userId: string;
  /** Verifier ID */
  verifierId: string;
}

/**
 * Users API (130 operations).
 * Me, routing, roles
 * @see https://developer.genesys.cloud/useragentman/users/
 */
export class UsersApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for user activity observations
   *
   * `POST /api/v2/analytics/users/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
   */
  async postAnalyticsUsersActivityQuery(params: Users_postAnalyticsUsersActivityQueryParams, options?: RequestOptions): Promise<Schemas.UserActivityResponse> {
    return this.http.request<Schemas.UserActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for user aggregates asynchronously
   *
   * `POST /api/v2/analytics/users/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
   */
  async postAnalyticsUsersAggregatesJobs(params: Users_postAnalyticsUsersAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for user aggregates
   *
   * `GET /api/v2/analytics/users/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
   */
  async getAnalyticsUsersAggregatesJob(params: Users_getAnalyticsUsersAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for user aggregates
   *
   * `DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
   */
  async deleteAnalyticsUsersAggregatesJob(params: Users_deleteAnalyticsUsersAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
   */
  async getAnalyticsUsersAggregatesJobResults(params: Users_getAnalyticsUsersAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.UserAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.UserAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for user aggregates
   *
   * `POST /api/v2/analytics/users/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
   */
  async postAnalyticsUsersAggregatesQuery(params: Users_postAnalyticsUsersAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.UserAggregateQueryResponse> {
    return this.http.request<Schemas.UserAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for user details asynchronously
   *
   * `POST /api/v2/analytics/users/details/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
   */
  async postAnalyticsUsersDetailsJobs(params: Users_postAnalyticsUsersDetailsJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/details/jobs",
      body: params.body,
    });
  }

  /**
   * Lookup the datalake availability date and time
   *
   * `GET /api/v2/analytics/users/details/jobs/availability`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
   */
  async getAnalyticsUsersDetailsJobsAvailability(options?: RequestOptions): Promise<Schemas.DataAvailabilityResponse> {
    return this.http.request<Schemas.DataAvailabilityResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/availability",
    });
  }

  /**
   * Get status for async query for user details
   *
   * `GET /api/v2/analytics/users/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
   */
  async getAnalyticsUsersDetailsJob(params: Users_getAnalyticsUsersDetailsJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request
   *
   * `DELETE /api/v2/analytics/users/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
   */
  async deleteAnalyticsUsersDetailsJob(params: Users_deleteAnalyticsUsersDetailsJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/users/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async query
   *
   * `GET /api/v2/analytics/users/details/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
   */
  async getAnalyticsUsersDetailsJobResults(params: Users_getAnalyticsUsersDetailsJobResultsParams, options?: RequestOptions): Promise<Schemas.AnalyticsUserDetailsAsyncQueryResponse> {
    return this.http.request<Schemas.AnalyticsUserDetailsAsyncQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for user details
   *
   * `POST /api/v2/analytics/users/details/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
   */
  async postAnalyticsUsersDetailsQuery(params: Users_postAnalyticsUsersDetailsQueryParams, options?: RequestOptions): Promise<Schemas.AnalyticsUserDetailsQueryResponse> {
    return this.http.request<Schemas.AnalyticsUserDetailsQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/details/query",
      body: params.body,
    });
  }

  /**
   * Query for user observations
   *
   * `POST /api/v2/analytics/users/observations/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
   */
  async postAnalyticsUsersObservationsQuery(params: Users_postAnalyticsUsersObservationsQueryParams, options?: RequestOptions): Promise<Schemas.UserObservationQueryResponse> {
    return this.http.request<Schemas.UserObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/observations/query",
      body: params.body,
    });
  }

  /**
   * Returns which divisions the current user has the given permission in.
   *
   * This route is deprecated, use authorization/divisionspermitted/paged/me instead.
   *
   * `GET /api/v2/authorization/divisionspermitted/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
   */
  async getAuthorizationDivisionspermittedMe(params: Users_getAuthorizationDivisionspermittedMeParams, options?: RequestOptions): Promise<Schemas.AuthzDivision[]> {
    return this.http.request<Schemas.AuthzDivision[]>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns which divisions the current user has the given permission in.
   *
   * `GET /api/v2/authorization/divisionspermitted/paged/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
   */
  async getAuthorizationDivisionspermittedPagedMe(params: Users_getAuthorizationDivisionspermittedPagedMeParams, options?: RequestOptions): Promise<Schemas.DivsPermittedEntityListing> {
    return this.http.request<Schemas.DivsPermittedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/paged/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns which divisions the specified user has the given permission in.
   *
   * This route is deprecated, use authorization/divisionspermitted/paged/me instead.
   *
   * `GET /api/v2/authorization/divisionspermitted/paged/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
   */
  async getAuthorizationDivisionspermittedPagedSubjectId(params: Users_getAuthorizationDivisionspermittedPagedSubjectIdParams, options?: RequestOptions): Promise<Schemas.DivsPermittedEntityListing> {
    return this.http.request<Schemas.DivsPermittedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/paged/{subjectId}",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns a listing of roles and permissions for the currently authenticated user.
   *
   * `GET /api/v2/authorization/subjects/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
   */
  async getAuthorizationSubjectsMe(params: Users_getAuthorizationSubjectsMeParams = {}, options?: RequestOptions): Promise<Schemas.AuthzSubject> {
    return this.http.request<Schemas.AuthzSubject>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/subjects/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns a listing of roles and permissions for a user.
   *
   * `GET /api/v2/authorization/subjects/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
   */
  async getAuthorizationSubject(params: Users_getAuthorizationSubjectParams, options?: RequestOptions): Promise<Schemas.AuthzSubject> {
    return this.http.request<Schemas.AuthzSubject>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/subjects/{subjectId}",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Bulk-grant roles and divisions to a subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkadd`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
   */
  async postAuthorizationSubjectBulkadd(params: Users_postAuthorizationSubjectBulkaddParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkadd",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Bulk-remove grants from a subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkremove`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
   */
  async postAuthorizationSubjectBulkremove(params: Users_postAuthorizationSubjectBulkremoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkremove",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

  /**
   * Replace subject's roles and divisions with the exact list supplied in the request.
   *
   * This operation will not remove grants that are inherited from group membership. It will only set the grants directly applied to the subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkreplace`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add, authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
   */
  async postAuthorizationSubjectBulkreplace(params: Users_postAuthorizationSubjectBulkreplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkreplace",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Gets all divisions for a particular user in an org.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/divisions/query`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
   */
  async postAuthorizationSubjectDivisionsQuery(params: Users_postAuthorizationSubjectDivisionsQueryParams, options?: RequestOptions): Promise<Schemas.DomainUserDivisionsResultListing> {
    return this.http.request<Schemas.DomainUserDivisionsResultListing>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/query",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

  /**
   * Make a grant of a role in a division
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
   */
  async postAuthorizationSubjectDivisionRole(params: Users_postAuthorizationSubjectDivisionRoleParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}",
      pathParams: { subjectId: params.subjectId, divisionId: params.divisionId, roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Delete a grant of a role in a division
   *
   * `DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
   */
  async deleteAuthorizationSubjectDivisionRole(params: Users_deleteAuthorizationSubjectDivisionRoleParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}",
      pathParams: { subjectId: params.subjectId, divisionId: params.divisionId, roleId: params.roleId },
    });
  }

  /**
   * Fetch field config for an entity type
   *
   * `GET /api/v2/fieldconfig`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
   */
  async getFieldconfig(params: Users_getFieldconfigParams, options?: RequestOptions): Promise<Schemas.FieldConfig> {
    return this.http.request<Schemas.FieldConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/fieldconfig",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a user profile listing
   *
   * This api is deprecated. User /api/v2/users
   *
   * `GET /api/v2/profiles/users`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-users
   */
  async getProfilesUsers(params: Users_getProfilesUsersParams = {}, options?: RequestOptions): Promise<Schemas.UserProfileEntityListing> {
    return this.http.request<Schemas.UserProfileEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/profiles/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", jid: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the user's Direct Routing Backup settings.
   *
   * `GET /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:directRoutingBackup:selfView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-directroutingbackup-settings-me
   */
  async getRoutingDirectroutingbackupSettingsMe(options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/directroutingbackup/settings/me",
    });
  }

  /**
   * Update the user's Direct Routing Backup settings.
   *
   * `PUT /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:selfEdit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-directroutingbackup-settings-me
   */
  async putRoutingDirectroutingbackupSettingsMe(params: Users_putRoutingDirectroutingbackupSettingsMeParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/directroutingbackup/settings/me",
      body: params.body,
    });
  }

  /**
   * Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.
   *
   * `DELETE /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:selfDelete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-directroutingbackup-settings-me
   */
  async deleteRoutingDirectroutingbackupSettingsMe(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/directroutingbackup/settings/me",
    });
  }

  /**
   * Get the user's Direct Routing Backup settings.
   *
   * `GET /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:directRoutingBackup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async getRoutingUserDirectroutingbackupSettings(params: Users_getRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update the user's Direct Routing Backup settings.
   *
   * `PUT /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async putRoutingUserDirectroutingbackupSettings(params: Users_putRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.
   *
   * `DELETE /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async deleteRoutingUserDirectroutingbackupSettings(params: Users_deleteRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get the user's max utilization settings.  If not configured, the organization-wide default is returned.
   *
   * `GET /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:utilization:manage, routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--utilization
   */
  async getRoutingUserUtilization(params: Users_getRoutingUserUtilizationParams, options?: RequestOptions): Promise<Schemas.AgentMaxUtilizationResponse> {
    return this.http.request<Schemas.AgentMaxUtilizationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update the user's max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the organization's default values.
   *
   * `PUT /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--utilization
   */
  async putRoutingUserUtilization(params: Users_putRoutingUserUtilizationParams, options?: RequestOptions): Promise<Schemas.AgentMaxUtilizationResponse> {
    return this.http.request<Schemas.AgentMaxUtilizationResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Delete the user's max utilization settings and revert to the organization-wide default.
   *
   * `DELETE /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--utilization
   */
  async deleteRoutingUserUtilization(params: Users_deleteRoutingUserUtilizationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get the list of available users.
   *
   * `GET /api/v2/users`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users
   */
  async getUsers(params: Users_getUsersParams = {}, options?: RequestOptions): Promise<Schemas.UserEntityListing> {
    return this.http.request<Schemas.UserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", jabberId: "multi", expand: "multi", userCustomAttributeSchemaIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create user
   *
   * If user creation is successful but the provided password is invalid or configuration fails, POST api/v2/users/{userId}/password can be used to re-attempt password configuration.
   *
   * `POST /api/v2/users`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users
   */
  async postUsers(params: Users_postUsersParams, options?: RequestOptions): Promise<Schemas.User> {
    return this.http.request<Schemas.User>({
      ...options,
      method: "POST",
      path: "/api/v2/users",
      body: params.body,
    });
  }

  /**
   * Update bulk acd autoanswer on users. Max 50 users can be updated at a time.
   *
   * `PATCH /api/v2/users/bulk`
   * OAuth Scopes: users
   * Permissions (ANY): directory:organization:admin, directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-bulk
   */
  async patchUsersBulk(params: Users_patchUsersBulkParams, options?: RequestOptions): Promise<Schemas.UserEntityListing> {
    return this.http.request<Schemas.UserEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/bulk",
      body: params.body,
    });
  }

  /**
   * Get chats for a user
   *
   * `GET /api/v2/users/chats/me`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, user:chats:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-chats-me
   */
  async getUsersChatsMe(params: Users_getUsersChatsMeParams = {}, options?: RequestOptions): Promise<Schemas.ChatItemCursorListing> {
    return this.http.request<Schemas.ChatItemCursorListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/chats/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/users/customattributes/schemas`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas
   */
  async getUsersCustomattributesSchemas(options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/users/customattributes/schemas`
   * OAuth Scopes: users
   * Permissions (ANY): users:customAttributesSchema:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-customattributes-schemas
   */
  async postUsersCustomattributesSchemas(params: Users_postUsersCustomattributesSchemasParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/users/customattributes/schemas",
      body: params.body,
    });
  }

  /**
   * Get the list of core types enabled for a specific namespace.
   *
   * `GET /api/v2/users/customattributes/schemas/coretypes`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes
   */
  async getUsersCustomattributesSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/coretypes",
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/users/customattributes/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-coretypes--coreTypeName-
   */
  async getUsersCustomattributesSchemasCoretype(params: Users_getUsersCustomattributesSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/users/customattributes/schemas/limits`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas-limits
   */
  async getUsersCustomattributesSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/users/customattributes/schemas/{schemaId}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId-
   */
  async getUsersCustomattributesSchema(params: Users_getUsersCustomattributesSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/users/customattributes/schemas/{schemaId}`
   * OAuth Scopes: users
   * Permissions (ANY): users:customAttributesSchema:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-customattributes-schemas--schemaId-
   */
  async putUsersCustomattributesSchema(params: Users_putUsersCustomattributesSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/customattributes/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Delete a schema
   *
   * `DELETE /api/v2/users/customattributes/schemas/{schemaId}`
   * OAuth Scopes: users
   * Permissions (ANY): users:customAttributesSchema:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-customattributes-schemas--schemaId-
   */
  async deleteUsersCustomattributesSchema(params: Users_deleteUsersCustomattributesSchemaParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/customattributes/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get all versions of a user schema
   *
   * `GET /api/v2/users/customattributes/schemas/{schemaId}/versions`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions
   */
  async getUsersCustomattributesSchemaVersions(params: Users_getUsersCustomattributesSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): users:customAttributesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-customattributes-schemas--schemaId--versions--versionId-
   */
  async getUsersCustomattributesSchemaVersion(params: Users_getUsersCustomattributesSchemaVersionParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/users/customattributes/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Get list of Development Activities
   *
   * Either moduleId or userId is required. Results are filtered based on the applicable permissions.
   *
   * `GET /api/v2/users/development/activities`
   * OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
   * Permissions (ANY): coaching:appointment:view, learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities
   */
  async getUsersDevelopmentActivities(params: Users_getUsersDevelopmentActivitiesParams = {}, options?: RequestOptions): Promise<Schemas.DevelopmentActivityListing> {
    return this.http.request<Schemas.DevelopmentActivityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/development/activities",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userId: "multi", types: "multi", statuses: "multi", relationship: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Retrieve aggregated development activity data
   *
   * Results are filtered based on the applicable permissions.
   *
   * `POST /api/v2/users/development/activities/aggregates/query`
   * OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
   * Permissions (ANY): coaching:appointment:view, learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-development-activities-aggregates-query
   */
  async postUsersDevelopmentActivitiesAggregatesQuery(params: Users_postUsersDevelopmentActivitiesAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.DevelopmentActivityAggregateResponse> {
    return this.http.request<Schemas.DevelopmentActivityAggregateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/development/activities/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Get list of Development Activities for current user
   *
   * Results are filtered based on the applicable permissions.
   *
   * `GET /api/v2/users/development/activities/me`
   * OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities-me
   */
  async getUsersDevelopmentActivitiesMe(params: Users_getUsersDevelopmentActivitiesMeParams = {}, options?: RequestOptions): Promise<Schemas.DevelopmentActivityListing> {
    return this.http.request<Schemas.DevelopmentActivityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/development/activities/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { types: "multi", statuses: "multi", relationship: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Development Activity
   *
   * Permission not required if you are the attendee, creator or facilitator of the coaching appointment or you are the assigned user of the learning assignment.
   *
   * `GET /api/v2/users/development/activities/{activityId}`
   * OAuth Scopes: coaching, coaching:readonly, learning, learning:readonly
   * Permissions (ANY): coaching:appointment:view, learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-development-activities--activityId-
   */
  async getUsersDevelopmentActivity(params: Users_getUsersDevelopmentActivityParams, options?: RequestOptions): Promise<Schemas.DevelopmentActivity> {
    return this.http.request<Schemas.DevelopmentActivity>({
      ...options,
      method: "GET",
      path: "/api/v2/users/development/activities/{activityId}",
      pathParams: { activityId: params.activityId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the user associated with external identifier.
   *
   * Authority name and external key are case sensitive.
   *
   * `GET /api/v2/users/externalid/{authorityName}/{externalKey}`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-externalid--authorityName---externalKey-
   */
  async getUsersExternalidAuthorityNameExternalKey(params: Users_getUsersExternalidAuthorityNameExternalKeyParams, options?: RequestOptions): Promise<Schemas.User> {
    return this.http.request<Schemas.User>({
      ...options,
      method: "GET",
      path: "/api/v2/users/externalid/{authorityName}/{externalKey}",
      pathParams: { authorityName: params.authorityName, externalKey: params.externalKey },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get current user details.
   *
   * This request is not valid when using the Client Credentials OAuth grant.
   *
   * `GET /api/v2/users/me`
   * OAuth Scopes: user-basic-info
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me
   */
  async getUsersMe(params: Users_getUsersMeParams = {}, options?: RequestOptions): Promise<Schemas.UserMe> {
    return this.http.request<Schemas.UserMe>({
      ...options,
      method: "GET",
      path: "/api/v2/users/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", userCustomAttributeSchemaIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Change your password
   *
   * `POST /api/v2/users/me/password`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-password
   */
  async postUsersMePassword(params: Users_postUsersMePasswordParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/users/me/password",
      body: params.body,
    });
  }

  /**
   * Get a list of my verifiers
   *
   * `GET /api/v2/users/me/verifiers`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-me-verifiers
   */
  async getUsersMeVerifiers(options?: RequestOptions): Promise<Schemas.VerifierEntityListing> {
    return this.http.request<Schemas.VerifierEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/me/verifiers",
    });
  }

  /**
   * Add a new TOTP verifier
   *
   * `POST /api/v2/users/me/verifiers/totp`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp
   */
  async postUsersMeVerifiersTotp(params: Users_postUsersMeVerifiersTotpParams, options?: RequestOptions): Promise<Schemas.CreateVerifierResponse> {
    return this.http.request<Schemas.CreateVerifierResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/me/verifiers/totp",
      body: params.body,
    });
  }

  /**
   * Validate a TOTP verifier
   *
   * `POST /api/v2/users/me/verifiers/totp/{verifierId}`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-totp--verifierId-
   */
  async postUsersMeVerifiersTotpVerifierId(params: Users_postUsersMeVerifiersTotpVerifierIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/users/me/verifiers/totp/{verifierId}",
      pathParams: { verifierId: params.verifierId },
      body: params.body,
    });
  }

  /**
   * Finish WebAuthn verifier registration
   *
   * Completes registration of a new WebAuthn authenticator by submitting the credential creation response produced by navigator.credentials.create().
   *
   * `POST /api/v2/users/me/verifiers/webauthn/register`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register
   */
  async postUsersMeVerifiersWebauthnRegister(params: Users_postUsersMeVerifiersWebauthnRegisterParams, options?: RequestOptions): Promise<Schemas.Verifier> {
    return this.http.request<Schemas.Verifier>({
      ...options,
      method: "POST",
      path: "/api/v2/users/me/verifiers/webauthn/register",
      body: params.body,
    });
  }

  /**
   * Begin WebAuthn verifier registration
   *
   * Returns the public key credential creation options the client passes to navigator.credentials.create() to start registering a new WebAuthn authenticator.
   *
   * `POST /api/v2/users/me/verifiers/webauthn/register/options`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-me-verifiers-webauthn-register-options
   */
  async postUsersMeVerifiersWebauthnRegisterOptions(options?: RequestOptions): Promise<Schemas.BeginWebAuthnRegistrationResponse> {
    return this.http.request<Schemas.BeginWebAuthnRegistrationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/me/verifiers/webauthn/register/options",
    });
  }

  /**
   * Update a verifier
   *
   * `PUT /api/v2/users/me/verifiers/{verifierId}`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-me-verifiers--verifierId-
   */
  async putUsersMeVerifier(params: Users_putUsersMeVerifierParams, options?: RequestOptions): Promise<Schemas.Verifier> {
    return this.http.request<Schemas.Verifier>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/me/verifiers/{verifierId}",
      pathParams: { verifierId: params.verifierId },
      body: params.body,
    });
  }

  /**
   * Delete a verifier
   *
   * `DELETE /api/v2/users/me/verifiers/{verifierId}`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-me-verifiers--verifierId-
   */
  async deleteUsersMeVerifier(params: Users_deleteUsersMeVerifierParams, options?: RequestOptions): Promise<Schemas.DeleteVerifierResponse> {
    return this.http.request<Schemas.DeleteVerifierResponse>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/me/verifiers/{verifierId}",
      pathParams: { verifierId: params.verifierId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of available users, paged by cursor token, No division filtering available so directory:user:view permission for all divisions is required
   *
   * `GET /api/v2/users/query`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-query
   */
  async getUsersQuery(params: Users_getUsersQueryParams = {}, options?: RequestOptions): Promise<Schemas.UserCursorEntityListing> {
    return this.http.request<Schemas.UserCursorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", userCustomAttributeSchemaIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search users using the q64 value returned from a previous search
   *
   * `GET /api/v2/users/search`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
   */
  async getUsersSearch(params: Users_getUsersSearchParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/users/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search users
   *
   * `POST /api/v2/users/search`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
   */
  async postUsersSearch(params: Users_postUsersSearchParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/search",
      body: params.body,
    });
  }

  /**
   * Search users assigned to teams
   *
   * `POST /api/v2/users/search/teams/assign`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
   */
  async postUsersSearchTeamsAssign(params: Users_postUsersSearchTeamsAssignParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/search/teams/assign",
      body: params.body,
    });
  }

  /**
   * Get station information for self
   *
   * `GET /api/v2/users/stations/me`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): telephony:selfStationAssociation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-stations-me
   */
  async getUsersStationsMe(options?: RequestOptions): Promise<Schemas.UserStations> {
    return this.http.request<Schemas.UserStations>({
      ...options,
      method: "GET",
      path: "/api/v2/users/stations/me",
    });
  }

  /**
   * Clear self associated station
   *
   * `DELETE /api/v2/users/stations/me/associatedstation`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:station:disassociateSelf
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-stations-me-associatedstation
   */
  async deleteUsersStationsMeAssociatedstation(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/stations/me/associatedstation",
    });
  }

  /**
   * Set self associated station
   *
   * `PUT /api/v2/users/stations/me/associatedstation/{stationId}`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:selfStationAssociation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-stations-me-associatedstation--stationId-
   */
  async putUsersStationsMeAssociatedstationStationId(params: Users_putUsersStationsMeAssociatedstationStationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/stations/me/associatedstation/{stationId}",
      pathParams: { stationId: params.stationId },
    });
  }

  /**
   * Returns a listing of roles and permissions for a user.
   *
   * `GET /api/v2/users/{subjectId}/roles`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
   */
  async getUserRoles(params: Users_getUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{subjectId}/roles",
      pathParams: { subjectId: params.subjectId },
    });
  }

  /**
   * Sets the user's roles
   *
   * `PUT /api/v2/users/{subjectId}/roles`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
   */
  async putUserRoles(params: Users_putUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{subjectId}/roles",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

  /**
   * Get user.
   *
   * `GET /api/v2/users/{userId}`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId-
   */
  async getUser(params: Users_getUserParams, options?: RequestOptions): Promise<Schemas.User> {
    return this.http.request<Schemas.User>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", userCustomAttributeSchemaIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update user
   *
   * Updating some fields, like a user's extension, requires the telephony:extension:assign permission for the relevant division. Without it, the request will return 403 Forbidden.
   *
   * `PATCH /api/v2/users/{userId}`
   * OAuth Scopes: users
   * Permissions (ANY): admin, directory:organization:admin, directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId-
   */
  async patchUser(params: Users_patchUserParams, options?: RequestOptions): Promise<Schemas.User> {
    return this.http.request<Schemas.User>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Delete user
   *
   * `DELETE /api/v2/users/{userId}`
   * OAuth Scopes: users
   * Permissions (ANY): admin, directory:organization:admin, directory:user:delete, directory:user:hardDelete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId-
   */
  async deleteUser(params: Users_deleteUserParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get adjacents
   *
   * `GET /api/v2/users/{userId}/adjacents`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--adjacents
   */
  async getUserAdjacents(params: Users_getUserAdjacentsParams, options?: RequestOptions): Promise<Schemas.Adjacents> {
    return this.http.request<Schemas.Adjacents>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/adjacents",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a user's CallForwarding
   *
   * `GET /api/v2/users/{userId}/callforwarding`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): conversation:callForwarding:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--callforwarding
   */
  async getUserCallforwarding(params: Users_getUserCallforwardingParams, options?: RequestOptions): Promise<Schemas.CallForwarding> {
    return this.http.request<Schemas.CallForwarding>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/callforwarding",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update a user's CallForwarding
   *
   * `PUT /api/v2/users/{userId}/callforwarding`
   * OAuth Scopes: users
   * Permissions (ANY): conversation:callForwarding:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--callforwarding
   */
  async putUserCallforwarding(params: Users_putUserCallforwardingParams, options?: RequestOptions): Promise<Schemas.CallForwarding> {
    return this.http.request<Schemas.CallForwarding>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/callforwarding",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Patch a user's CallForwarding
   *
   * `PATCH /api/v2/users/{userId}/callforwarding`
   * OAuth Scopes: users
   * Permissions (ANY): conversation:callForwarding:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--callforwarding
   */
  async patchUserCallforwarding(params: Users_patchUserCallforwardingParams, options?: RequestOptions): Promise<Schemas.CallForwarding> {
    return this.http.request<Schemas.CallForwarding>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/callforwarding",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Create or update a single custom attributes record. Updating replaces all data with the provided fields.
   *
   * `PUT /api/v2/users/{userId}/customattributes`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--customattributes
   */
  async putUserCustomattributes(params: Users_putUserCustomattributesParams, options?: RequestOptions): Promise<Schemas.UserCustomAttributes> {
    return this.http.request<Schemas.UserCustomAttributes>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/customattributes",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update a single custom attributes record by amending the data with only the provided fields.
   *
   * `PATCH /api/v2/users/{userId}/customattributes`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes
   */
  async patchUserCustomattributes(params: Users_patchUserCustomattributesParams, options?: RequestOptions): Promise<Schemas.UserCustomAttributes | void> {
    return this.http.request<Schemas.UserCustomAttributes | void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/customattributes",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get multiple custom attributes records by schema ids
   *
   * `GET /api/v2/users/{userId}/customattributes/bulk`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes-bulk
   */
  async getUserCustomattributesBulk(params: Users_getUserCustomattributesBulkParams, options?: RequestOptions): Promise<{ [key: string]: unknown }[]> {
    return this.http.request<{ [key: string]: unknown }[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/customattributes/bulk",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { schemaIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update multiple custom attributes records by amending the data with only the provided fields.
   *
   * `PATCH /api/v2/users/{userId}/customattributes/bulk`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--customattributes-bulk
   */
  async patchUserCustomattributesBulk(params: Users_patchUserCustomattributesBulkParams, options?: RequestOptions): Promise<Schemas.UserCustomAttributes | void> {
    return this.http.request<Schemas.UserCustomAttributes | void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/customattributes/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get custom attributes by schema id
   *
   * `GET /api/v2/users/{userId}/customattributes/{schemaId}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--customattributes--schemaId-
   */
  async getUserCustomattribute(params: Users_getUserCustomattributeParams, options?: RequestOptions): Promise<Schemas.UserCustomAttributes> {
    return this.http.request<Schemas.UserCustomAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/customattributes/{schemaId}",
      pathParams: { userId: params.userId, schemaId: params.schemaId },
    });
  }

  /**
   * Delete a custom attributes record.
   *
   * `DELETE /api/v2/users/{userId}/customattributes/{schemaId}`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--customattributes--schemaId-
   */
  async deleteUserCustomattribute(params: Users_deleteUserCustomattributeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/customattributes/{schemaId}",
      pathParams: { userId: params.userId, schemaId: params.schemaId },
    });
  }

  /**
   * Get direct reports
   *
   * `GET /api/v2/users/{userId}/directreports`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--directreports
   */
  async getUserDirectreports(params: Users_getUserDirectreportsParams, options?: RequestOptions): Promise<Schemas.User[]> {
    return this.http.request<Schemas.User[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/directreports",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the external identifiers for a user.
   *
   * `GET /api/v2/users/{userId}/externalid`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid
   */
  async getUserExternalid(params: Users_getUserExternalidParams, options?: RequestOptions): Promise<Schemas.UserExternalIdentifier[]> {
    return this.http.request<Schemas.UserExternalIdentifier[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/externalid",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Create mapping between external identifier and user. Limit 100 per entity.
   *
   * Authority Name and External key are case sensitive.
   *
   * `POST /api/v2/users/{userId}/externalid`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--externalid
   */
  async postUserExternalid(params: Users_postUserExternalidParams, options?: RequestOptions): Promise<Schemas.UserExternalIdentifier[]> {
    return this.http.request<Schemas.UserExternalIdentifier[]>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/externalid",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get the external identifier of user for an authority.
   *
   * Authority name and external key are case sensitive.
   *
   * `GET /api/v2/users/{userId}/externalid/{authorityName}`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--externalid--authorityName-
   */
  async getUserExternalidAuthorityName(params: Users_getUserExternalidAuthorityNameParams, options?: RequestOptions): Promise<Schemas.UserExternalIdentifier> {
    return this.http.request<Schemas.UserExternalIdentifier>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/externalid/{authorityName}",
      pathParams: { userId: params.userId, authorityName: params.authorityName },
    });
  }

  /**
   * Delete the external identifier for user.
   *
   * `DELETE /api/v2/users/{userId}/externalid/{authorityName}/{externalKey}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--externalid--authorityName---externalKey-
   */
  async deleteUserExternalidAuthorityNameExternalKey(params: Users_deleteUserExternalidAuthorityNameExternalKeyParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/externalid/{authorityName}/{externalKey}",
      pathParams: { userId: params.userId, authorityName: params.authorityName, externalKey: params.externalKey },
    });
  }

  /**
   * Deprecated; will be revived with new contract
   *
   * `GET /api/v2/users/{userId}/favorites`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--favorites
   */
  async getUserFavorites(params: Users_getUserFavoritesParams, options?: RequestOptions): Promise<Schemas.UserEntityListing> {
    return this.http.request<Schemas.UserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/favorites",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a user's Geolocation
   *
   * `GET /api/v2/users/{userId}/geolocations/{clientId}`
   * OAuth Scopes: geolocation, geolocation:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
   */
  async getUserGeolocation(params: Users_getUserGeolocationParams, options?: RequestOptions): Promise<Schemas.Geolocation> {
    return this.http.request<Schemas.Geolocation>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/geolocations/{clientId}",
      pathParams: { userId: params.userId, clientId: params.clientId },
    });
  }

  /**
   * Patch a user's Geolocation
   *
   * The geolocation object can be patched one of three ways. Option 1: Set the 'primary' property to true. This will set the client as the user's primary geolocation source.  Option 2: Provide the 'latitude' and 'longitude' values.  This will enqueue an asynchronous update of the 'city', 'region', and 'country', generating a notification. A subsequent GET operation will include the new values for 'city', 'region' and 'country'.  Option 3:  Provide the 'city', 'region', 'country' values.  Option 1 can be combined with Option 2 or Option 3.  For example, update the client as primary and provide latitude and longitude values.
   *
   * `PATCH /api/v2/users/{userId}/geolocations/{clientId}`
   * OAuth Scopes: geolocation
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
   */
  async patchUserGeolocation(params: Users_patchUserGeolocationParams, options?: RequestOptions): Promise<Schemas.Geolocation> {
    return this.http.request<Schemas.Geolocation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/geolocations/{clientId}",
      pathParams: { userId: params.userId, clientId: params.clientId },
      body: params.body,
    });
  }

  /**
   * Send an activation email to the user
   *
   * `POST /api/v2/users/{userId}/invite`
   * OAuth Scopes: users
   * Permissions (ANY): admin, directory:organization:admin, directory:user:setPassword
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--invite
   */
  async postUserInvite(params: Users_postUserInviteParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/invite",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a OutOfOffice
   *
   * `GET /api/v2/users/{userId}/outofoffice`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--outofoffice
   */
  async getUserOutofoffice(params: Users_getUserOutofofficeParams, options?: RequestOptions): Promise<Schemas.OutOfOffice> {
    return this.http.request<Schemas.OutOfOffice>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/outofoffice",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update an OutOfOffice
   *
   * `PUT /api/v2/users/{userId}/outofoffice`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--outofoffice
   */
  async putUserOutofoffice(params: Users_putUserOutofofficeParams, options?: RequestOptions): Promise<Schemas.OutOfOffice> {
    return this.http.request<Schemas.OutOfOffice>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/outofoffice",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Change a users password
   *
   * `POST /api/v2/users/{userId}/password`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:setPassword
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--password
   */
  async postUserPassword(params: Users_postUserPasswordParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/password",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get user profile
   *
   * This api has been deprecated. Use api/v2/users instead
   *
   * `GET /api/v2/users/{userId}/profile`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profile
   */
  async getUserProfile(params: Users_getUserProfileParams, options?: RequestOptions): Promise<Schemas.UserProfile> {
    return this.http.request<Schemas.UserProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/profile",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * List profile skills for a user
   *
   * `GET /api/v2/users/{userId}/profileskills`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:userProfile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--profileskills
   */
  async getUserProfileskills(params: Users_getUserProfileskillsParams, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/profileskills",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update profile skills for a user
   *
   * `PUT /api/v2/users/{userId}/profileskills`
   * OAuth Scopes: users
   * Permissions (ANY): directory:userProfile:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--profileskills
   */
  async putUserProfileskills(params: Users_putUserProfileskillsParams, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/profileskills",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get queues for user
   *
   * `GET /api/v2/users/{userId}/queues`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--queues
   */
  async getUserQueues(params: Users_getUserQueuesParams, options?: RequestOptions): Promise<Schemas.UserQueueEntityListing> {
    return this.http.request<Schemas.UserQueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/queues",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Join or unjoin a set of queues for a user
   *
   * Users can only be joined to queues where they have membership. Non-member user-queue pairs in the request will be disregarded. Note: This operation is processed asynchronously and the response data may not reflect the final state. Changes may take time to propagate. Query the GET endpoint after a delay to retrieve the current membership status.
   *
   * `PATCH /api/v2/users/{userId}/queues`
   * OAuth Scopes: users
   * Permissions (ANY): routing:queue:join, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues
   */
  async patchUserQueues(params: Users_patchUserQueuesParams, options?: RequestOptions): Promise<Schemas.UserQueueEntityListing> {
    return this.http.request<Schemas.UserQueueEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/queues",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Join or unjoin a queue for a user
   *
   * `PATCH /api/v2/users/{userId}/queues/{queueId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:queue:join, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues--queueId-
   */
  async patchUserQueue(params: Users_patchUserQueueParams, options?: RequestOptions): Promise<Schemas.UserQueue> {
    return this.http.request<Schemas.UserQueue>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/queues/{queueId}",
      pathParams: { queueId: params.queueId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * List routing languages assigned to a user
   *
   * `GET /api/v2/users/{userId}/routinglanguages`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routinglanguages
   */
  async getUserRoutinglanguages(params: Users_getUserRoutinglanguagesParams, options?: RequestOptions): Promise<Schemas.UserLanguageEntityListing> {
    return this.http.request<Schemas.UserLanguageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/routinglanguages",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Assign a routing language to a user
   *
   * `POST /api/v2/users/{userId}/routinglanguages`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routinglanguages
   */
  async postUserRoutinglanguages(params: Users_postUserRoutinglanguagesParams, options?: RequestOptions): Promise<Schemas.UserRoutingLanguage> {
    return this.http.request<Schemas.UserRoutingLanguage>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/routinglanguages",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing languages to a user. Max 50 routing languages in request body
   *
   * `PATCH /api/v2/users/{userId}/routinglanguages/bulk`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages-bulk
   */
  async patchUserRoutinglanguagesBulk(params: Users_patchUserRoutinglanguagesBulkParams, options?: RequestOptions): Promise<Schemas.UserLanguageEntityListing> {
    return this.http.request<Schemas.UserLanguageEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routinglanguages/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update an assigned routing language's proficiency
   *
   * `PATCH /api/v2/users/{userId}/routinglanguages/{languageId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages--languageId-
   */
  async patchUserRoutinglanguage(params: Users_patchUserRoutinglanguageParams, options?: RequestOptions): Promise<Schemas.UserRoutingLanguage> {
    return this.http.request<Schemas.UserRoutingLanguage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routinglanguages/{languageId}",
      pathParams: { userId: params.userId, languageId: params.languageId },
      body: params.body,
    });
  }

  /**
   * Remove a routing language from a user
   *
   * `DELETE /api/v2/users/{userId}/routinglanguages/{languageId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routinglanguages--languageId-
   */
  async deleteUserRoutinglanguage(params: Users_deleteUserRoutinglanguageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/routinglanguages/{languageId}",
      pathParams: { userId: params.userId, languageId: params.languageId },
    });
  }

  /**
   * List routing skills assigned to a user
   *
   * `GET /api/v2/users/{userId}/routingskills`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingskills
   */
  async getUserRoutingskills(params: Users_getUserRoutingskillsParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/routingskills",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Assign a routing skill to a user
   *
   * `POST /api/v2/users/{userId}/routingskills`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routingskills
   */
  async postUserRoutingskills(params: Users_postUserRoutingskillsParams, options?: RequestOptions): Promise<Schemas.UserRoutingSkill> {
    return this.http.request<Schemas.UserRoutingSkill>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/routingskills",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing skills to a user, replacing any current assignments
   *
   * `PUT /api/v2/users/{userId}/routingskills/bulk`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills-bulk
   */
  async putUserRoutingskillsBulk(params: Users_putUserRoutingskillsBulkParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/routingskills/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing skills to a user
   *
   * `PATCH /api/v2/users/{userId}/routingskills/bulk`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routingskills-bulk
   */
  async patchUserRoutingskillsBulk(params: Users_patchUserRoutingskillsBulkParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routingskills/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update an assigned routing skill's proficiency
   *
   * `PUT /api/v2/users/{userId}/routingskills/{skillId}`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills--skillId-
   */
  async putUserRoutingskill(params: Users_putUserRoutingskillParams, options?: RequestOptions): Promise<Schemas.UserRoutingSkill> {
    return this.http.request<Schemas.UserRoutingSkill>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/routingskills/{skillId}",
      pathParams: { userId: params.userId, skillId: params.skillId },
      body: params.body,
    });
  }

  /**
   * Remove a routing skill from a user
   *
   * `DELETE /api/v2/users/{userId}/routingskills/{skillId}`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routingskills--skillId-
   */
  async deleteUserRoutingskill(params: Users_deleteUserRoutingskillParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/routingskills/{skillId}",
      pathParams: { userId: params.userId, skillId: params.skillId },
    });
  }

  /**
   * Fetch the routing status of a user
   *
   * `GET /api/v2/users/{userId}/routingstatus`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingstatus
   */
  async getUserRoutingstatus(params: Users_getUserRoutingstatusParams, options?: RequestOptions): Promise<Schemas.RoutingStatus> {
    return this.http.request<Schemas.RoutingStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/routingstatus",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update the routing status of a user
   *
   * `PUT /api/v2/users/{userId}/routingstatus`
   * OAuth Scopes: users
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingstatus
   */
  async putUserRoutingstatus(params: Users_putUserRoutingstatusParams, options?: RequestOptions): Promise<Schemas.RoutingStatus> {
    return this.http.request<Schemas.RoutingStatus>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/routingstatus",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get skill groups for a user
   *
   * `GET /api/v2/users/{userId}/skillgroups`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--skillgroups
   */
  async getUserSkillgroups(params: Users_getUserSkillgroupsParams, options?: RequestOptions): Promise<Schemas.UserSkillGroupEntityListing> {
    return this.http.request<Schemas.UserSkillGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/skillgroups",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get user state information.
   *
   * `GET /api/v2/users/{userId}/state`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:userStateChange:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--state
   */
  async getUserState(params: Users_getUserStateParams, options?: RequestOptions): Promise<Schemas.UserState> {
    return this.http.request<Schemas.UserState>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/state",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update user state information.
   *
   * `PUT /api/v2/users/{userId}/state`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--state
   */
  async putUserState(params: Users_putUserStateParams, options?: RequestOptions): Promise<Schemas.UserState> {
    return this.http.request<Schemas.UserState>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/state",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get station information for user
   *
   * `GET /api/v2/users/{userId}/station`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): telephony:otherStationAssociation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--station
   */
  async getUserStation(params: Users_getUserStationParams, options?: RequestOptions): Promise<Schemas.UserStations> {
    return this.http.request<Schemas.UserStations>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/station",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Clear associated station
   *
   * `DELETE /api/v2/users/{userId}/station/associatedstation`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:station:disassociate
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-associatedstation
   */
  async deleteUserStationAssociatedstation(params: Users_deleteUserStationAssociatedstationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/station/associatedstation",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Set associated station
   *
   * `PUT /api/v2/users/{userId}/station/associatedstation/{stationId}`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:otherStationAssociation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-associatedstation--stationId-
   */
  async putUserStationAssociatedstationStationId(params: Users_putUserStationAssociatedstationStationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/station/associatedstation/{stationId}",
      pathParams: { userId: params.userId, stationId: params.stationId },
    });
  }

  /**
   * Clear default station
   *
   * `DELETE /api/v2/users/{userId}/station/defaultstation`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:phone:assign, telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--station-defaultstation
   */
  async deleteUserStationDefaultstation(params: Users_deleteUserStationDefaultstationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/station/defaultstation",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Set default station
   *
   * `PUT /api/v2/users/{userId}/station/defaultstation/{stationId}`
   * OAuth Scopes: users
   * Permissions (ANY): telephony:phone:assign, telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--station-defaultstation--stationId-
   */
  async putUserStationDefaultstationStationId(params: Users_putUserStationDefaultstationStationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/station/defaultstation/{stationId}",
      pathParams: { userId: params.userId, stationId: params.stationId },
    });
  }

  /**
   * Get superiors
   *
   * `GET /api/v2/users/{userId}/superiors`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--superiors
   */
  async getUserSuperiors(params: Users_getUserSuperiorsParams, options?: RequestOptions): Promise<Schemas.User[]> {
    return this.http.request<Schemas.User[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/superiors",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * List the organizations that have authorized/trusted the user.
   *
   * `GET /api/v2/users/{userId}/trustors`
   * OAuth Scopes: users, users:readonly
   * Permissions (ALL): authorization:orgTrustor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--trustors
   */
  async getUserTrustors(params: Users_getUserTrustorsParams, options?: RequestOptions): Promise<Schemas.TrustorEntityListing> {
    return this.http.request<Schemas.TrustorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/trustors",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of verifiers
   *
   * `GET /api/v2/users/{userId}/verifiers`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): mfa:verifier:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers
   */
  async getUserVerifiers(params: Users_getUserVerifiersParams, options?: RequestOptions): Promise<Schemas.VerifierEntityListing> {
    return this.http.request<Schemas.VerifierEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/verifiers",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get a verifier
   *
   * `GET /api/v2/users/{userId}/verifiers/{verifierId}`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): mfa:verifier:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--verifiers--verifierId-
   */
  async getUserVerifier(params: Users_getUserVerifierParams, options?: RequestOptions): Promise<Schemas.Verifier> {
    return this.http.request<Schemas.Verifier>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/verifiers/{verifierId}",
      pathParams: { userId: params.userId, verifierId: params.verifierId },
    });
  }

  /**
   * Update a verifier
   *
   * `PUT /api/v2/users/{userId}/verifiers/{verifierId}`
   * OAuth Scopes: users
   * Permissions (ANY): mfa:verifier:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--verifiers--verifierId-
   */
  async putUserVerifier(params: Users_putUserVerifierParams, options?: RequestOptions): Promise<Schemas.Verifier> {
    return this.http.request<Schemas.Verifier>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/verifiers/{verifierId}",
      pathParams: { userId: params.userId, verifierId: params.verifierId },
      body: params.body,
    });
  }

  /**
   * Delete a verifier
   *
   * `DELETE /api/v2/users/{userId}/verifiers/{verifierId}`
   * OAuth Scopes: users
   * Permissions (ANY): mfa:verifier:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--verifiers--verifierId-
   */
  async deleteUserVerifier(params: Users_deleteUserVerifierParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/verifiers/{verifierId}",
      pathParams: { userId: params.userId, verifierId: params.verifierId },
    });
  }

}
