/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: External Contacts (external-contacts)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface ExternalContacts_postExternalcontactsBulkContactsParams {
  /** Contact ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkContactsAddParams {
  /** Contacts */
  body: Schemas.BulkContactsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkContactsDivisionviewsParams {
  /** Contact ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkContactsEnrichParams {
  /** Contact Enrich Requests */
  body: Schemas.BulkContactsEnrichRequest;
  query?: {
    /** If true, the request will not make any modifications, but will show you what the end result *would* be. */
    dryRun?: boolean;
  };
}

export interface ExternalContacts_postExternalcontactsBulkContactsRemoveParams {
  /** Contact ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkContactsUnresolvedParams {
  /** Contact ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkContactsUpdateParams {
  /** Contacts */
  body: Schemas.BulkContactsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkNotesParams {
  /** Note ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkNotesAddParams {
  /** Notes */
  body: Schemas.BulkNotesRequest;
}

export interface ExternalContacts_postExternalcontactsBulkNotesRemoveParams {
  /** Note ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkNotesUpdateParams {
  /** Notes */
  body: Schemas.BulkNotesRequest;
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsParams {
  /** Organizations ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsAddParams {
  /** Organizations */
  body: Schemas.BulkOrganizationsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsDivisionviewsParams {
  /** Organizations ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsEnrichParams {
  /** External Organization Enrich Requests */
  body: Schemas.BulkOrganizationsEnrichRequest;
  query?: {
    /** If true, the request will not make any modifications, but will show you what the end result *would* be. */
    dryRun?: boolean;
  };
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsRemoveParams {
  /** Organization ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkOrganizationsUpdateParams {
  /** Organizations */
  body: Schemas.BulkOrganizationsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkRelationshipsParams {
  /** Relationships ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkRelationshipsAddParams {
  /** Relationships */
  body: Schemas.BulkRelationshipsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkRelationshipsRemoveParams {
  /** Relationships ids */
  body: Schemas.BulkIdsRequest;
}

export interface ExternalContacts_postExternalcontactsBulkRelationshipsUpdateParams {
  /** Relationships */
  body: Schemas.BulkRelationshipsRequest;
}

export interface ExternalContacts_getExternalcontactsContactsParams {
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** User supplied search keywords (no special syntax is currently supported) */
    q?: string;
    /** The External Contact field to sort by. Any of: [firstName, lastName, middleName, title]. Direction: [asc, desc]. e.g. "firstName:asc", "title:desc" */
    sortOrder?: string;
    /** which fields, if any, to expand */
    expand?: ("externalOrganization" | "externalDataSources" | "identifiers" | "externalSources" | "division")[];
    /** which divisions to search, up to 50 */
    divisionIds?: string[];
  };
}

export interface ExternalContacts_postExternalcontactsContactsParams {
  /** ExternalContact */
  body: Schemas.ExternalContact;
}

export interface ExternalContacts_postExternalcontactsContactsEnrichParams {
  /** ContactEnrichRequest */
  body: Schemas.ContactEnrichRequest;
  query?: {
    /** If true, the request will not make any modifications, but will show you what the end result *would* be. */
    dryRun?: boolean;
  };
}

export interface ExternalContacts_getExternalcontactsContactsExportsParams {
  query?: {
    /** Division IDs of entities. If omitted or empty, the caller's divisions are used. * means the Unassigned division */
    divisionIds?: string[];
    /** The cursor that points to the end of the set of entities */
    after?: string;
    /** Number of entities to return */
    pageSize?: number;
  };
}

export interface ExternalContacts_postExternalcontactsContactsExportsParams {
  /** Export */
  body: Schemas.ContactsExport;
}

export interface ExternalContacts_getExternalcontactsContactsExportParams {
  /** Export id */
  exportId: string;
}

export interface ExternalContacts_postExternalcontactsContactsMergeParams {
  /** MergeRequest */
  body: Schemas.MergeContactsRequest;
}

export interface ExternalContacts_postExternalcontactsContactsSchemasParams {
  /** Schema */
  body: Schemas.DataSchema;
}

export interface ExternalContacts_getExternalcontactsContactsSchemasCoretypeParams {
  /** Name of the core type */
  coreTypeName: string;
}

export interface ExternalContacts_getExternalcontactsContactsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface ExternalContacts_putExternalcontactsContactsSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Data Schema */
  body: Schemas.DataSchema;
}

export interface ExternalContacts_deleteExternalcontactsContactsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface ExternalContacts_getExternalcontactsContactsSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface ExternalContacts_getExternalcontactsContactsSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface ExternalContacts_postExternalcontactsContactsSearchParams {
  /** Search request */
  body: Schemas.ContactSearchRequest;
}

export interface ExternalContacts_getExternalcontactsContactParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("externalOrganization" | "externalDataSources" | "identifiers" | "externalSources" | "division")[];
  };
}

export interface ExternalContacts_putExternalcontactsContactParams {
  /** ExternalContact ID */
  contactId: string;
  /** ExternalContact */
  body: Schemas.ExternalContact;
}

export interface ExternalContacts_patchExternalcontactsContactParams {
  /** ExternalContact ID */
  contactId: string;
  /** Contact fields to update */
  body: Schemas.ExternalContactsPatchRequest;
}

export interface ExternalContacts_deleteExternalcontactsContactParams {
  /** ExternalContact ID */
  contactId: string;
}

export interface ExternalContacts_getExternalcontactsContactIdentifiersParams {
  /** ExternalContact ID */
  contactId: string;
}

export interface ExternalContacts_patchExternalcontactsContactIdentifiersParams {
  /** ExternalContact ID */
  contactId: string;
  /** ClaimRequest */
  body: Schemas.IdentifierClaimRequest;
}

export interface ExternalContacts_getExternalcontactsContactJourneySegmentsParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** Indicates whether to return segment assignments from all external contacts in the merge-set of the given one. */
    includeMerged?: boolean;
    /** Number of entities to return. Default of 25, maximum of 500. */
    limit?: number;
    /** Expand the response with additional fields. */
    expand?: "segment"[];
    /** IDs of segments to return. Maximum of 5 */
    segmentIds?: string[];
  };
}

export interface ExternalContacts_postExternalcontactsContactJourneySegmentsParams {
  /** ExternalContact ID */
  contactId: string;
  body?: Schemas.UpdateSegmentAssignmentRequest;
}

export interface ExternalContacts_getExternalcontactsContactJourneySessionsParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Indicates whether to return sessions from all external contacts in the merge-set of the given one. */
    includeMerged?: boolean;
  };
}

export interface ExternalContacts_getExternalcontactsContactNotesParams {
  /** ExternalContact Id */
  contactId: string;
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageSize <= 100; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** The Note field to sort by. Any of: [createDate]. Direction: [asc, desc].  e.g. "createDate:asc", "createDate:desc" */
    sortOrder?: string;
    /** which fields, if any, to expand. mergeset will include notes attached to ancestor contacts which have been merged into this one. */
    expand?: ("author" | "externalDataSources" | "division" | "mergeset")[];
  };
}

export interface ExternalContacts_postExternalcontactsContactNotesParams {
  /** ExternalContact Id */
  contactId: string;
  /** ExternalContact */
  body: Schemas.Note;
}

export interface ExternalContacts_getExternalcontactsContactNoteParams {
  /** ExternalContact Id */
  contactId: string;
  /** Note Id */
  noteId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("author" | "externalDataSources" | "division")[];
  };
}

export interface ExternalContacts_putExternalcontactsContactNoteParams {
  /** ExternalContact Id */
  contactId: string;
  /** Note Id */
  noteId: string;
  /** Note */
  body: Schemas.Note;
}

export interface ExternalContacts_patchExternalcontactsContactNoteParams {
  /** ExternalContact Id */
  contactId: string;
  /** Note Id */
  noteId: string;
  /** Note field to update */
  body: Schemas.ExternalContactsPatchRequest;
}

export interface ExternalContacts_deleteExternalcontactsContactNoteParams {
  /** ExternalContact Id */
  contactId: string;
  /** Note Id */
  noteId: string;
}

export interface ExternalContacts_postExternalcontactsContactPromotionParams {
  /** ExternalContact ID */
  contactId: string;
}

export interface ExternalContacts_getExternalcontactsContactUnresolvedParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("externalOrganization" | "externalDataSources" | "identifiers" | "division")[];
  };
}

export interface ExternalContacts_putExternalcontactsConversationParams {
  /** Conversation ID */
  conversationId: string;
  /** ConversationAssociation */
  body: Schemas.ConversationAssociation;
}

export interface ExternalContacts_getExternalcontactsExternalsourcesParams {
  query?: {
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
    /** The number of ExternalSources per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Filter by external source name. Filtering is prefix filtering and not an exact match */
    name?: string;
    /** Filter by active status of external source */
    active?: boolean;
  };
}

export interface ExternalContacts_postExternalcontactsExternalsourcesParams {
  /** External Source */
  body: Schemas.ExternalSource;
}

export interface ExternalContacts_getExternalcontactsExternalsourceParams {
  /** External Source ID */
  externalSourceId: string;
}

export interface ExternalContacts_putExternalcontactsExternalsourceParams {
  /** External Source ID */
  externalSourceId: string;
  /** External Source */
  body: Schemas.ExternalSource;
}

export interface ExternalContacts_deleteExternalcontactsExternalsourceParams {
  /** External Source ID */
  externalSourceId: string;
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscansParams {
  query?: {
    /** Max number of records to return (must be between 1 and 100) */
    limit?: number;
    /** Cursor to continue scanning */
    cursor?: string;
    /** which fields, if any, to expand */
    expand?: "statistics.aggregated"[];
  };
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscansLatestParams {
  query?: {
    /** which fields, if any, to expand */
    expand?: ("statistics.aggregated" | "settings")[];
  };
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscanParams {
  /** Cluster scan ID */
  scanId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: "statistics.aggregated"[];
  };
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscanClustersParams {
  /** Cluster scan ID */
  scanId: string;
  query?: {
    /** Max number of records to return (must be between 1 and 100) */
    limit?: number;
    /** Cursor to continue scanning */
    cursor?: string;
    /** which divisions to filter results to, up to 50 (defaults to all divisions use has access to) */
    divisionIds?: string[];
    /** which merge statuses to filter results to */
    "mergeInfo.status"?: "AutoQueued" | "AutoSucceeded" | "AutoFailed" | "ManualQueued" | "ManualSucceeded" | "ManualFailed" | "NotMerged";
  };
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscanClusterParams {
  /** Cluster scan ID */
  scanId: string;
  /** Cluster ID */
  clusterId: string;
}

export interface ExternalContacts_putExternalcontactsGraphsClusterscanClusterMergeParams {
  /** Cluster scan ID */
  scanId: string;
  /** Cluster ID */
  clusterId: string;
}

export interface ExternalContacts_getExternalcontactsGraphsClusterscanStatisticsParams {
  /** Cluster scan ID */
  scanId: string;
}

export interface ExternalContacts_putExternalcontactsGraphsSettingsParams {
  /** OrgConfiguration */
  body: Schemas.GraphSettings;
}

export interface ExternalContacts_postExternalcontactsIdentifierlookupParams {
  body: Schemas.ContactIdentifier;
  query?: {
    /** which field, if any, to expand */
    expand?: ("externalOrganization" | "identifiers" | "externalSources" | "division")[];
  };
}

export interface ExternalContacts_postExternalcontactsIdentifierlookupContactsParams {
  body: Schemas.ContactIdentifier;
  query?: {
    /** which field, if any, to expand */
    expand?: ("externalOrganization" | "identifiers" | "externalSources" | "division")[];
  };
}

export interface ExternalContacts_postExternalcontactsIdentifierlookupOrganizationsParams {
  body: Schemas.ExternalOrganizationIdentifier;
  query?: {
    /** which field, if any, to expand */
    expand?: ("identifiers" | "externalSources" | "division")[];
  };
}

export interface ExternalContacts_postExternalcontactsImportCsvJobsParams {
  /** ImportRequest */
  body: Schemas.CsvJobRequest;
}

export interface ExternalContacts_getExternalcontactsImportCsvSettingsParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** External Settings Id to filter the list. */
    externalSettingsId?: string;
  };
}

export interface ExternalContacts_postExternalcontactsImportCsvSettingsParams {
  /** Settings */
  body: Schemas.CsvSettings;
}

export interface ExternalContacts_getExternalcontactsImportCsvSettingParams {
  /** Settings id */
  settingsId: string;
}

export interface ExternalContacts_putExternalcontactsImportCsvSettingParams {
  /** Settings id */
  settingsId: string;
  /** Settings */
  body: Schemas.CsvSettings;
}

export interface ExternalContacts_deleteExternalcontactsImportCsvSettingParams {
  /** Settings id */
  settingsId: string;
}

export interface ExternalContacts_postExternalcontactsImportCsvUploadsParams {
  /** UploadRequest */
  body: Schemas.CsvUploadRequest;
}

export interface ExternalContacts_getExternalcontactsImportCsvUploadDetailsParams {
  /** Upload id */
  uploadId: string;
}

export interface ExternalContacts_getExternalcontactsImportCsvUploadPreviewParams {
  /** Upload id */
  uploadId: string;
}

export interface ExternalContacts_getExternalcontactsImportJobsParams {
  query?: {
    /** which fields, if any, to expand */
    expand?: "division"[];
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** Direction of sorting. */
    sortOrder?: "Ascending" | "Descending";
    /** Search term to filter by jobStatus */
    jobStatus?: "Created" | "Running" | "Completed" | "Failed" | "Cancelled";
  };
}

export interface ExternalContacts_postExternalcontactsImportJobsParams {
  /** Job */
  body: Schemas.ContactImportJobRequest;
}

export interface ExternalContacts_getExternalcontactsImportJobParams {
  /** Job id */
  jobId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: "division"[];
  };
}

export interface ExternalContacts_putExternalcontactsImportJobParams {
  /** Job id */
  jobId: string;
  /** Status of the Job's workflow */
  body: Schemas.ContactImportJobStatusUpdateRequest;
}

export interface ExternalContacts_getExternalcontactsImportSettingsParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** Direction of sorting. */
    sortOrder?: "Ascending" | "Descending";
    /** Search term to filter by settings name */
    name?: string;
  };
}

export interface ExternalContacts_postExternalcontactsImportSettingsParams {
  /** Setting */
  body: Schemas.ContactImportSettings;
}

export interface ExternalContacts_getExternalcontactsImportSettingParams {
  /** Settings id */
  settingsId: string;
}

export interface ExternalContacts_putExternalcontactsImportSettingParams {
  /** Settings id */
  settingsId: string;
  /** Setting */
  body: Schemas.ContactImportSettings;
}

export interface ExternalContacts_deleteExternalcontactsImportSettingParams {
  /** Settings id */
  settingsId: string;
}

export interface ExternalContacts_postExternalcontactsMergeContactsParams {
  /** MergeRequest */
  body: Schemas.MergeRequest;
}

export interface ExternalContacts_getExternalcontactsNotesExportsParams {
  query?: {
    /** Division IDs of entities. If omitted or empty, the caller's divisions are used. * means the Unassigned division */
    divisionIds?: string[];
    /** The cursor that points to the end of the set of entities */
    after?: string;
    /** Number of entities to return */
    pageSize?: number;
  };
}

export interface ExternalContacts_postExternalcontactsNotesExportsParams {
  /** Export */
  body: Schemas.NotesExport;
}

export interface ExternalContacts_getExternalcontactsNotesExportParams {
  /** Export id */
  exportId: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationsParams {
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** Search query */
    q?: string;
    /** Search for external organizations by trustorIds (limit 25). If supplied, the 'q' parameters is ignored. Items are returned in the order requested */
    trustorId?: string[];
    /** The Organization field to sort by. Any of: [companyType, industry, name]. Direction: [asc, desc]. e.g. "companyType:asc", "industry:desc" */
    sortOrder?: string;
    /** which fields, if any, to expand */
    expand?: ("externalDataSources" | "division" | "identifiers" | "externalSources")[];
    /** (true or false) whether or not to include trustor information embedded in the externalOrganization */
    includeTrustors?: boolean;
    /** which divisions to search, up to 50 */
    divisionIds?: string[];
  };
}

export interface ExternalContacts_postExternalcontactsOrganizationsParams {
  /** ExternalOrganization */
  body: Schemas.ExternalOrganization;
}

export interface ExternalContacts_postExternalcontactsOrganizationsEnrichParams {
  /** ExternalOrgEnrichRequest */
  body: Schemas.ExternalOrganizationEnrichRequest;
  query?: {
    /** If true, the request will not make any modifications, but will show you what the end result *would* be. */
    dryRun?: boolean;
  };
}

export interface ExternalContacts_getExternalcontactsOrganizationsExportsParams {
  query?: {
    /** Division IDs of entities. If omitted or empty, the caller's divisions are used. * means the Unassigned division */
    divisionIds?: string[];
    /** The cursor that points to the end of the set of entities */
    after?: string;
    /** Number of entities to return */
    pageSize?: number;
  };
}

export interface ExternalContacts_postExternalcontactsOrganizationsExportsParams {
  /** Export */
  body: Schemas.OrganizationsExport;
}

export interface ExternalContacts_getExternalcontactsOrganizationsExportParams {
  /** Export id */
  exportId: string;
}

export interface ExternalContacts_postExternalcontactsOrganizationsSchemasParams {
  /** Schema */
  body: Schemas.DataSchema;
}

export interface ExternalContacts_getExternalcontactsOrganizationsSchemasCoretypeParams {
  /** Name of the core type */
  coreTypeName: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface ExternalContacts_putExternalcontactsOrganizationsSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Data Schema */
  body: Schemas.DataSchema;
}

export interface ExternalContacts_getExternalcontactsOrganizationsSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationsSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationParams {
  /** External Organization ID */
  externalOrganizationId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("externalDataSources" | "division" | "identifiers" | "externalSources")[];
    /** (true or false) whether or not to include trustor information embedded in the externalOrganization */
    includeTrustors?: boolean;
  };
}

export interface ExternalContacts_putExternalcontactsOrganizationParams {
  /** External Organization ID */
  externalOrganizationId: string;
  /** ExternalOrganization */
  body: Schemas.ExternalOrganization;
}

export interface ExternalContacts_patchExternalcontactsOrganizationParams {
  /** External Organization ID */
  externalOrganizationId: string;
  /** External Organization fields to update */
  body: Schemas.ExternalContactsPatchRequest;
}

export interface ExternalContacts_deleteExternalcontactsOrganizationParams {
  /** External Organization ID */
  externalOrganizationId: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationContactsParams {
  /** External Organization ID */
  externalOrganizationId: string;
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** User supplied search keywords (no special syntax is currently supported) */
    q?: string;
    /** The External Contact field to sort by. Any of: [firstName, lastName, middleName, title]. Direction: [asc, desc]. e.g. "firstName:asc", "title:desc" */
    sortOrder?: string;
    /** which fields, if any, to expand */
    expand?: ("externalOrganization" | "externalDataSources" | "identifiers" | "externalSources" | "division")[];
  };
}

export interface ExternalContacts_getExternalcontactsOrganizationIdentifiersParams {
  /** External Organization ID */
  externalOrganizationId: string;
}

export interface ExternalContacts_patchExternalcontactsOrganizationIdentifiersParams {
  /** External Organization ID */
  externalOrganizationId: string;
  /** ClaimRequest */
  body: Schemas.ExternalOrganizationIdentifierClaimRequest;
}

export interface ExternalContacts_getExternalcontactsOrganizationNotesParams {
  /** External Organization Id */
  externalOrganizationId: string;
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** The Note field to sort by. Any of: [createDate]. Direction: [asc, desc]. e.g. "createDate:asc", "createDate:desc" */
    sortOrder?: string;
    /** which fields, if any, to expand */
    expand?: ("author" | "externalDataSources" | "division")[];
  };
}

export interface ExternalContacts_postExternalcontactsOrganizationNotesParams {
  /** External Organization Id */
  externalOrganizationId: string;
  /** ExternalContact */
  body: Schemas.Note;
}

export interface ExternalContacts_getExternalcontactsOrganizationNoteParams {
  /** External Organization Id */
  externalOrganizationId: string;
  /** Note Id */
  noteId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("author" | "externalDataSources" | "division")[];
  };
}

export interface ExternalContacts_putExternalcontactsOrganizationNoteParams {
  /** External Organization Id */
  externalOrganizationId: string;
  /** Note Id */
  noteId: string;
  /** Note */
  body: Schemas.Note;
}

export interface ExternalContacts_patchExternalcontactsOrganizationNoteParams {
  /** External Organization Id */
  externalOrganizationId: string;
  /** Note Id */
  noteId: string;
  /** Note field to update */
  body: Schemas.ExternalContactsPatchRequest;
}

export interface ExternalContacts_deleteExternalcontactsOrganizationNoteParams {
  /** External Organization Id */
  externalOrganizationId: string;
  /** Note Id */
  noteId: string;
}

export interface ExternalContacts_getExternalcontactsOrganizationRelationshipsParams {
  /** External Organization ID */
  externalOrganizationId: string;
  query?: {
    /** Page size (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageSize?: number;
    /** Page number (limited to fetching first 1,000 records; pageNumber * pageSize must be <= 1,000) */
    pageNumber?: number;
    /** which fields, if any, to expand */
    expand?: ("externalDataSources" | "division")[];
    /** The Relationship field to sort by. Any of: [createDate, relationship]. Direction: [asc, desc]. e.g. "createDate:asc", "relationship:desc" */
    sortOrder?: string;
  };
}

export interface ExternalContacts_deleteExternalcontactsOrganizationTrustorParams {
  /** External Organization ID */
  externalOrganizationId: string;
}

export interface ExternalContacts_putExternalcontactsOrganizationTrustorTrustorIdParams {
  /** External Organization ID */
  externalOrganizationId: string;
  /** Trustor ID */
  trustorId: string;
}

export interface ExternalContacts_postExternalcontactsRelationshipsParams {
  /** Relationship */
  body: Schemas.Relationship;
}

export interface ExternalContacts_getExternalcontactsRelationshipsExportsParams {
  query?: {
    /** Division IDs of entities. If omitted or empty, the caller's divisions are used. * means the Unassigned division */
    divisionIds?: string[];
    /** The cursor that points to the end of the set of entities */
    after?: string;
    /** Number of entities to return */
    pageSize?: number;
  };
}

export interface ExternalContacts_postExternalcontactsRelationshipsExportsParams {
  /** Export */
  body: Schemas.RelationshipsExport;
}

export interface ExternalContacts_getExternalcontactsRelationshipsExportParams {
  /** Export id */
  exportId: string;
}

export interface ExternalContacts_getExternalcontactsRelationshipParams {
  /** Relationship Id */
  relationshipId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: ("externalDataSources" | "division")[];
  };
}

export interface ExternalContacts_putExternalcontactsRelationshipParams {
  /** Relationship Id */
  relationshipId: string;
  /** Relationship */
  body: Schemas.Relationship;
}

export interface ExternalContacts_patchExternalcontactsRelationshipParams {
  /** Relationship Id */
  relationshipId: string;
  /** Relationship fields to update */
  body: Schemas.ExternalContactsPatchRequest;
}

export interface ExternalContacts_deleteExternalcontactsRelationshipParams {
  /** Relationship Id */
  relationshipId: string;
}

export interface ExternalContacts_getExternalcontactsReversewhitepageslookupParams {
  query: {
    /** User supplied value to lookup contacts (supports email addresses, e164 phone numbers, Twitter screen names) */
    lookupVal: string;
    /** which field, if any, to expand */
    expand?: ("contacts.externalOrganization" | "externalDataSources" | "division")[];
    /** Specifies which division to lookup contacts in, for the given lookup value */
    divisionId?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanContactsParams {
  query?: {
    /** The number of contacts per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
    /** The division to scan over */
    divisionId?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanContactsDivisionviewsAllParams {
  query?: {
    /** The number of contacts per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanNotesParams {
  query?: {
    /** The number of notes per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
    /** The division to scan over */
    divisionId?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanNotesDivisionviewsAllParams {
  query?: {
    /** The number of notes per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanOrganizationsParams {
  query?: {
    /** The number of organizations per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
    /** The division to scan over */
    divisionId?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanOrganizationsDivisionviewsAllParams {
  query?: {
    /** The number of organizations per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanRelationshipsParams {
  query?: {
    /** The number of relationships per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
    /** The division to scan over */
    divisionId?: string;
  };
}

export interface ExternalContacts_getExternalcontactsScanRelationshipsDivisionviewsAllParams {
  query?: {
    /** The number of relationships per page; must be between 10 and 200, default is 100 */
    limit?: number;
    /** Indicates where to resume query results (not required for first page), each page returns a new cursor with a 24h TTL */
    cursor?: string;
  };
}

/**
 * External Contacts API (145 operations).
 * External Organizations, contacts, notes and relationships
 * @see https://developer.genesys.cloud/commdigital/externalcontacts/externalcontacts-apis
 */
export class ExternalContactsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Bulk fetch contacts
   *
   * `POST /api/v2/externalcontacts/bulk/contacts`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts
   */
  async postExternalcontactsBulkContacts(params: ExternalContacts_postExternalcontactsBulkContactsParams, options?: RequestOptions): Promise<Schemas.BulkFetchContactsResponse> {
    return this.http.request<Schemas.BulkFetchContactsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts",
      body: params.body,
    });
  }

  /**
   * Bulk add contacts
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/add`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-add
   */
  async postExternalcontactsBulkContactsAdd(params: ExternalContacts_postExternalcontactsBulkContactsAddParams, options?: RequestOptions): Promise<Schemas.BulkContactsResponse> {
    return this.http.request<Schemas.BulkContactsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/add",
      body: params.body,
    });
  }

  /**
   * Bulk fetch contacts across divisions
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/divisionviews`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-divisionviews
   */
  async postExternalcontactsBulkContactsDivisionviews(params: ExternalContacts_postExternalcontactsBulkContactsDivisionviewsParams, options?: RequestOptions): Promise<Schemas.BulkFetchContactsResponse> {
    return this.http.request<Schemas.BulkFetchContactsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/divisionviews",
      body: params.body,
    });
  }

  /**
   * Bulk Enrich Contacts - Run up to 10 Enrich operations per request
   *
   * See the API endpoint /externalcontacts/contacts/enrich for docs on individual Enrich operations.
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/enrich`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:enrich
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-enrich
   */
  async postExternalcontactsBulkContactsEnrich(params: ExternalContacts_postExternalcontactsBulkContactsEnrichParams, options?: RequestOptions): Promise<Schemas.BulkContactsEnrichResponse> {
    return this.http.request<Schemas.BulkContactsEnrichResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/enrich",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Bulk remove contacts
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/remove`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-remove
   */
  async postExternalcontactsBulkContactsRemove(params: ExternalContacts_postExternalcontactsBulkContactsRemoveParams, options?: RequestOptions): Promise<Schemas.BulkDeleteResponse> {
    return this.http.request<Schemas.BulkDeleteResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/remove",
      body: params.body,
    });
  }

  /**
   * Bulk fetch unresolved ancestor contacts
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/unresolved`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-unresolved
   */
  async postExternalcontactsBulkContactsUnresolved(params: ExternalContacts_postExternalcontactsBulkContactsUnresolvedParams, options?: RequestOptions): Promise<Schemas.BulkFetchContactsResponse> {
    return this.http.request<Schemas.BulkFetchContactsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/unresolved",
      body: params.body,
    });
  }

  /**
   * Bulk update contacts
   *
   * `POST /api/v2/externalcontacts/bulk/contacts/update`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-update
   */
  async postExternalcontactsBulkContactsUpdate(params: ExternalContacts_postExternalcontactsBulkContactsUpdateParams, options?: RequestOptions): Promise<Schemas.BulkContactsResponse> {
    return this.http.request<Schemas.BulkContactsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/contacts/update",
      body: params.body,
    });
  }

  /**
   * Bulk fetch notes
   *
   * `POST /api/v2/externalcontacts/bulk/notes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes
   */
  async postExternalcontactsBulkNotes(params: ExternalContacts_postExternalcontactsBulkNotesParams, options?: RequestOptions): Promise<Schemas.BulkFetchNotesResponse> {
    return this.http.request<Schemas.BulkFetchNotesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/notes",
      body: params.body,
    });
  }

  /**
   * Bulk add notes
   *
   * `POST /api/v2/externalcontacts/bulk/notes/add`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-add
   */
  async postExternalcontactsBulkNotesAdd(params: ExternalContacts_postExternalcontactsBulkNotesAddParams, options?: RequestOptions): Promise<Schemas.BulkNotesResponse> {
    return this.http.request<Schemas.BulkNotesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/notes/add",
      body: params.body,
    });
  }

  /**
   * Bulk remove notes
   *
   * `POST /api/v2/externalcontacts/bulk/notes/remove`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-remove
   */
  async postExternalcontactsBulkNotesRemove(params: ExternalContacts_postExternalcontactsBulkNotesRemoveParams, options?: RequestOptions): Promise<Schemas.BulkDeleteResponse> {
    return this.http.request<Schemas.BulkDeleteResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/notes/remove",
      body: params.body,
    });
  }

  /**
   * Bulk update notes
   *
   * `POST /api/v2/externalcontacts/bulk/notes/update`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-update
   */
  async postExternalcontactsBulkNotesUpdate(params: ExternalContacts_postExternalcontactsBulkNotesUpdateParams, options?: RequestOptions): Promise<Schemas.BulkNotesResponse> {
    return this.http.request<Schemas.BulkNotesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/notes/update",
      body: params.body,
    });
  }

  /**
   * Bulk fetch organizations
   *
   * `POST /api/v2/externalcontacts/bulk/organizations`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations
   */
  async postExternalcontactsBulkOrganizations(params: ExternalContacts_postExternalcontactsBulkOrganizationsParams, options?: RequestOptions): Promise<Schemas.BulkFetchOrganizationsResponse> {
    return this.http.request<Schemas.BulkFetchOrganizationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations",
      body: params.body,
    });
  }

  /**
   * Bulk add organizations
   *
   * `POST /api/v2/externalcontacts/bulk/organizations/add`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-add
   */
  async postExternalcontactsBulkOrganizationsAdd(params: ExternalContacts_postExternalcontactsBulkOrganizationsAddParams, options?: RequestOptions): Promise<Schemas.BulkOrganizationsResponse> {
    return this.http.request<Schemas.BulkOrganizationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations/add",
      body: params.body,
    });
  }

  /**
   * Bulk fetch organizations across divisions
   *
   * `POST /api/v2/externalcontacts/bulk/organizations/divisionviews`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-divisionviews
   */
  async postExternalcontactsBulkOrganizationsDivisionviews(params: ExternalContacts_postExternalcontactsBulkOrganizationsDivisionviewsParams, options?: RequestOptions): Promise<Schemas.BulkFetchOrganizationsResponse> {
    return this.http.request<Schemas.BulkFetchOrganizationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations/divisionviews",
      body: params.body,
    });
  }

  /**
   * Bulk enrich external organizations - Run up to 10 Enrich operations per request
   *
   * See the API endpoint /externalcontacts/organizations/enrich for docs on individual Enrich operations.
   *
   * `POST /api/v2/externalcontacts/bulk/organizations/enrich`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:enrich
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-enrich
   */
  async postExternalcontactsBulkOrganizationsEnrich(params: ExternalContacts_postExternalcontactsBulkOrganizationsEnrichParams, options?: RequestOptions): Promise<Schemas.BulkOrganizationsEnrichResponse> {
    return this.http.request<Schemas.BulkOrganizationsEnrichResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations/enrich",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Bulk remove organizations
   *
   * `POST /api/v2/externalcontacts/bulk/organizations/remove`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-remove
   */
  async postExternalcontactsBulkOrganizationsRemove(params: ExternalContacts_postExternalcontactsBulkOrganizationsRemoveParams, options?: RequestOptions): Promise<Schemas.BulkDeleteResponse> {
    return this.http.request<Schemas.BulkDeleteResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations/remove",
      body: params.body,
    });
  }

  /**
   * Bulk update organizations
   *
   * `POST /api/v2/externalcontacts/bulk/organizations/update`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-update
   */
  async postExternalcontactsBulkOrganizationsUpdate(params: ExternalContacts_postExternalcontactsBulkOrganizationsUpdateParams, options?: RequestOptions): Promise<Schemas.BulkOrganizationsResponse> {
    return this.http.request<Schemas.BulkOrganizationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/organizations/update",
      body: params.body,
    });
  }

  /**
   * Bulk fetch relationships
   *
   * `POST /api/v2/externalcontacts/bulk/relationships`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships
   */
  async postExternalcontactsBulkRelationships(params: ExternalContacts_postExternalcontactsBulkRelationshipsParams, options?: RequestOptions): Promise<Schemas.BulkFetchRelationshipsResponse> {
    return this.http.request<Schemas.BulkFetchRelationshipsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/relationships",
      body: params.body,
    });
  }

  /**
   * Bulk add relationships
   *
   * `POST /api/v2/externalcontacts/bulk/relationships/add`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-add
   */
  async postExternalcontactsBulkRelationshipsAdd(params: ExternalContacts_postExternalcontactsBulkRelationshipsAddParams, options?: RequestOptions): Promise<Schemas.BulkRelationshipsResponse> {
    return this.http.request<Schemas.BulkRelationshipsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/relationships/add",
      body: params.body,
    });
  }

  /**
   * Bulk remove relationships
   *
   * `POST /api/v2/externalcontacts/bulk/relationships/remove`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-remove
   */
  async postExternalcontactsBulkRelationshipsRemove(params: ExternalContacts_postExternalcontactsBulkRelationshipsRemoveParams, options?: RequestOptions): Promise<Schemas.BulkDeleteResponse> {
    return this.http.request<Schemas.BulkDeleteResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/relationships/remove",
      body: params.body,
    });
  }

  /**
   * Bulk update relationships
   *
   * `POST /api/v2/externalcontacts/bulk/relationships/update`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-update
   */
  async postExternalcontactsBulkRelationshipsUpdate(params: ExternalContacts_postExternalcontactsBulkRelationshipsUpdateParams, options?: RequestOptions): Promise<Schemas.BulkRelationshipsResponse> {
    return this.http.request<Schemas.BulkRelationshipsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/bulk/relationships/update",
      body: params.body,
    });
  }

  /**
   * Search for external contacts
   *
   * `GET /api/v2/externalcontacts/contacts`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts
   */
  async getExternalcontactsContacts(params: ExternalContacts_getExternalcontactsContactsParams = {}, options?: RequestOptions): Promise<Schemas.ContactListing> {
    return this.http.request<Schemas.ContactListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an external contact
   *
   * `POST /api/v2/externalcontacts/contacts`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:add, relate:contact:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts
   */
  async postExternalcontactsContacts(params: ExternalContacts_postExternalcontactsContactsParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts",
      body: params.body,
    });
  }

  /**
   * Modify or create an External Contact, with powerful behaviors for finding and combining data with pre-existing Contacts.
   *
   * You may also submit multiple Enrich operations in one request via the Bulk Enrich API at /externalcontacts/bulk/contacts. A 201 response status indicates that a new Contact was created, whereas a 200 status indicates that a Contact was updated or a merge occurred.
   *
   * `POST /api/v2/externalcontacts/contacts/enrich`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:enrich
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-enrich
   */
  async postExternalcontactsContactsEnrich(params: ExternalContacts_postExternalcontactsContactsEnrichParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/enrich",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * List contact exports for organization
   *
   * `GET /api/v2/externalcontacts/contacts/exports`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports
   */
  async getExternalcontactsContactsExports(params: ExternalContacts_getExternalcontactsContactsExportsParams = {}, options?: RequestOptions): Promise<Schemas.ContactsExportListing> {
    return this.http.request<Schemas.ContactsExportListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/exports",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create bulk export
   *
   * `POST /api/v2/externalcontacts/contacts/exports`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-exports
   */
  async postExternalcontactsContactsExports(params: ExternalContacts_postExternalcontactsContactsExportsParams, options?: RequestOptions): Promise<Schemas.ContactsExport> {
    return this.http.request<Schemas.ContactsExport>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/exports",
      body: params.body,
    });
  }

  /**
   * Get export for exportId
   *
   * `GET /api/v2/externalcontacts/contacts/exports/{exportId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports--exportId-
   */
  async getExternalcontactsContactsExport(params: ExternalContacts_getExternalcontactsContactsExportParams, options?: RequestOptions): Promise<Schemas.ContactsExport> {
    return this.http.request<Schemas.ContactsExport>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/exports/{exportId}",
      pathParams: { exportId: params.exportId },
    });
  }

  /**
   * Merge up to 25 contacts into a new contact record
   *
   * Merge operation may fail if the resulting mergeset exceeds our default limit of 52. The valueOverride field lets you override any of the Contact fields post-merge. If any Contact field is left null in `valueOverride`, it will be taken from the most recently-modified contact in the merge set. Exception for *phone/*email fields: Conflicting data will be moved to any other available phone/email fields in the merged contact.
   *
   * `POST /api/v2/externalcontacts/contacts/merge`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:identity:merge
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-merge
   */
  async postExternalcontactsContactsMerge(params: ExternalContacts_postExternalcontactsContactsMergeParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/merge",
      body: params.body,
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/externalcontacts/contacts/schemas`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas
   */
  async getExternalcontactsContactsSchemas(options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/externalcontacts/contacts/schemas`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customFields:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-schemas
   */
  async postExternalcontactsContactsSchemas(params: ExternalContacts_postExternalcontactsContactsSchemasParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/schemas",
      body: params.body,
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/coretypes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes
   */
  async getExternalcontactsContactsSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/coretypes",
    });
  }

  /**
   * Get a specific named core type.
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes--coreTypeName-
   */
  async getExternalcontactsContactsSchemasCoretype(params: ExternalContacts_getExternalcontactsContactsSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/limits`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-limits
   */
  async getExternalcontactsContactsSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/{schemaId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId-
   */
  async getExternalcontactsContactsSchema(params: ExternalContacts_getExternalcontactsContactsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/externalcontacts/contacts/schemas/{schemaId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customFields:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts-schemas--schemaId-
   */
  async putExternalcontactsContactsSchema(params: ExternalContacts_putExternalcontactsContactsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/contacts/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Delete a schema
   *
   * `DELETE /api/v2/externalcontacts/contacts/schemas/{schemaId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customFields:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts-schemas--schemaId-
   */
  async deleteExternalcontactsContactsSchema(params: ExternalContacts_deleteExternalcontactsContactsSchemaParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/contacts/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get all versions of an external contact's schema
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions
   */
  async getExternalcontactsContactsSchemaVersions(params: ExternalContacts_getExternalcontactsContactsSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions--versionId-
   */
  async getExternalcontactsContactsSchemaVersion(params: ExternalContacts_getExternalcontactsContactsSchemaVersionParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Search for external contacts
   *
   * `POST /api/v2/externalcontacts/contacts/search`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-search
   */
  async postExternalcontactsContactsSearch(params: ExternalContacts_postExternalcontactsContactsSearchParams, options?: RequestOptions): Promise<Schemas.ContactListing> {
    return this.http.request<Schemas.ContactListing>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/search",
      body: params.body,
    });
  }

  /**
   * Fetch an external contact
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId-
   */
  async getExternalcontactsContact(params: ExternalContacts_getExternalcontactsContactParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an external contact
   *
   * `PUT /api/v2/externalcontacts/contacts/{contactId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId-
   */
  async putExternalcontactsContact(params: ExternalContacts_putExternalcontactsContactParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/contacts/{contactId}",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Update specific fields of an external contact
   *
   * `PATCH /api/v2/externalcontacts/contacts/{contactId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId-
   */
  async patchExternalcontactsContact(params: ExternalContacts_patchExternalcontactsContactParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/contacts/{contactId}",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Delete an external contact
   *
   * `DELETE /api/v2/externalcontacts/contacts/{contactId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:delete, relate:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId-
   */
  async deleteExternalcontactsContact(params: ExternalContacts_deleteExternalcontactsContactParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/contacts/{contactId}",
      pathParams: { contactId: params.contactId },
    });
  }

  /**
   * List the identifiers for a contact
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/identifiers`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--identifiers
   */
  async getExternalcontactsContactIdentifiers(params: ExternalContacts_getExternalcontactsContactIdentifiersParams, options?: RequestOptions): Promise<Schemas.ContactIdentifierListing> {
    return this.http.request<Schemas.ContactIdentifierListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/identifiers",
      pathParams: { contactId: params.contactId },
    });
  }

  /**
   * Claim or release identifiers for a contact
   *
   * `PATCH /api/v2/externalcontacts/contacts/{contactId}/identifiers`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--identifiers
   */
  async patchExternalcontactsContactIdentifiers(params: ExternalContacts_patchExternalcontactsContactIdentifiersParams, options?: RequestOptions): Promise<Schemas.ContactIdentifier> {
    return this.http.request<Schemas.ContactIdentifier>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/contacts/{contactId}/identifiers",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Retrieve segment assignments by external contact ID.
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/journey/segments`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:segmentAssignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-segments
   */
  async getExternalcontactsContactJourneySegments(params: ExternalContacts_getExternalcontactsContactJourneySegmentsParams, options?: RequestOptions): Promise<Schemas.SegmentAssignmentListing> {
    return this.http.request<Schemas.SegmentAssignmentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/segments",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", segmentIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Assign/Unassign up to 10 segments to/from an external contact or, if a segment is already assigned, update the expiry date of the segment assignment. Any unprocessed segment assignments are returned in the body for the client to retry, in the event of a partial success.
   *
   * `POST /api/v2/externalcontacts/contacts/{contactId}/journey/segments`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:segmentAssignment:add, externalContacts:segmentAssignment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--journey-segments
   */
  async postExternalcontactsContactJourneySegments(params: ExternalContacts_postExternalcontactsContactJourneySegmentsParams, options?: RequestOptions): Promise<Schemas.UpdateSegmentAssignmentResponse> {
    return this.http.request<Schemas.UpdateSegmentAssignmentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/segments",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Retrieve all sessions for a given external contact.
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/journey/sessions`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:session:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-sessions
   */
  async getExternalcontactsContactJourneySessions(params: ExternalContacts_getExternalcontactsContactJourneySessionsParams, options?: RequestOptions): Promise<Schemas.SessionListing> {
    return this.http.request<Schemas.SessionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/sessions",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * List notes for an external contact
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/notes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes
   */
  async getExternalcontactsContactNotes(params: ExternalContacts_getExternalcontactsContactNotesParams, options?: RequestOptions): Promise<Schemas.NoteListing> {
    return this.http.request<Schemas.NoteListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a note for an external contact
   *
   * `POST /api/v2/externalcontacts/contacts/{contactId}/notes`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--notes
   */
  async postExternalcontactsContactNotes(params: ExternalContacts_postExternalcontactsContactNotesParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Fetch a note for an external contact
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes--noteId-
   */
  async getExternalcontactsContactNote(params: ExternalContacts_getExternalcontactsContactNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}",
      pathParams: { contactId: params.contactId, noteId: params.noteId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a note for an external contact
   *
   * `PUT /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId--notes--noteId-
   */
  async putExternalcontactsContactNote(params: ExternalContacts_putExternalcontactsContactNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}",
      pathParams: { contactId: params.contactId, noteId: params.noteId },
      body: params.body,
    });
  }

  /**
   * Update a Contact Note
   *
   * `PATCH /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--notes--noteId-
   */
  async patchExternalcontactsContactNote(params: ExternalContacts_patchExternalcontactsContactNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}",
      pathParams: { contactId: params.contactId, noteId: params.noteId },
      body: params.body,
    });
  }

  /**
   * Delete a note for an external contact
   *
   * `DELETE /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId--notes--noteId-
   */
  async deleteExternalcontactsContactNote(params: ExternalContacts_deleteExternalcontactsContactNoteParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}",
      pathParams: { contactId: params.contactId, noteId: params.noteId },
    });
  }

  /**
   * Promote an observed contact (ephemeral or identified) to a curated contact
   *
   * `POST /api/v2/externalcontacts/contacts/{contactId}/promotion`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:identity:promote
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--promotion
   */
  async postExternalcontactsContactPromotion(params: ExternalContacts_postExternalcontactsContactPromotionParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/{contactId}/promotion",
      pathParams: { contactId: params.contactId },
    });
  }

  /**
   * Fetch an unresolved external contact
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/unresolved`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--unresolved
   */
  async getExternalcontactsContactUnresolved(params: ExternalContacts_getExternalcontactsContactUnresolvedParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/unresolved",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Associate/disassociate an external contact with a conversation
   *
   * To associate, supply a value for the externalContactId.  To disassociate, do not include the property at all.
   *
   * `PUT /api/v2/externalcontacts/conversations/{conversationId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:conversation:associate, relate:conversation:associate
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-conversations--conversationId-
   */
  async putExternalcontactsConversation(params: ExternalContacts_putExternalcontactsConversationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Fetch a list of External Sources
   *
   * `GET /api/v2/externalcontacts/externalsources`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources
   */
  async getExternalcontactsExternalsources(params: ExternalContacts_getExternalcontactsExternalsourcesParams = {}, options?: RequestOptions): Promise<Schemas.CursorExternalSourceListing> {
    return this.http.request<Schemas.CursorExternalSourceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/externalsources",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an External Source
   *
   * `POST /api/v2/externalcontacts/externalsources`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalSource:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-externalsources
   */
  async postExternalcontactsExternalsources(params: ExternalContacts_postExternalcontactsExternalsourcesParams, options?: RequestOptions): Promise<Schemas.ExternalSource> {
    return this.http.request<Schemas.ExternalSource>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/externalsources",
      body: params.body,
    });
  }

  /**
   * Fetch an External Source
   *
   * `GET /api/v2/externalcontacts/externalsources/{externalSourceId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources--externalSourceId-
   */
  async getExternalcontactsExternalsource(params: ExternalContacts_getExternalcontactsExternalsourceParams, options?: RequestOptions): Promise<Schemas.ExternalSource> {
    return this.http.request<Schemas.ExternalSource>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/externalsources/{externalSourceId}",
      pathParams: { externalSourceId: params.externalSourceId },
    });
  }

  /**
   * Update an External Source
   *
   * `PUT /api/v2/externalcontacts/externalsources/{externalSourceId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalSource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-externalsources--externalSourceId-
   */
  async putExternalcontactsExternalsource(params: ExternalContacts_putExternalcontactsExternalsourceParams, options?: RequestOptions): Promise<Schemas.ExternalSource> {
    return this.http.request<Schemas.ExternalSource>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/externalsources/{externalSourceId}",
      pathParams: { externalSourceId: params.externalSourceId },
      body: params.body,
    });
  }

  /**
   * Delete an External Source. WARNING: Any records that reference this External Source will not be automatically cleaned up. Those records will still be editable, but their External IDs may not be fully viewable.
   *
   * `DELETE /api/v2/externalcontacts/externalsources/{externalSourceId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalSource:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-externalsources--externalSourceId-
   */
  async deleteExternalcontactsExternalsource(params: ExternalContacts_deleteExternalcontactsExternalsourceParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/externalsources/{externalSourceId}",
      pathParams: { externalSourceId: params.externalSourceId },
    });
  }

  /**
   * Returns a list of cluster scans
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphClusterScan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans
   */
  async getExternalcontactsGraphsClusterscans(params: ExternalContacts_getExternalcontactsGraphsClusterscansParams = {}, options?: RequestOptions): Promise<Schemas.ClusterScanList> {
    return this.http.request<Schemas.ClusterScanList>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns the latest cluster scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/latest`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest
   */
  async getExternalcontactsGraphsClusterscansLatest(params: ExternalContacts_getExternalcontactsGraphsClusterscansLatestParams = {}, options?: RequestOptions): Promise<Schemas.LatestClusterScan> {
    return this.http.request<Schemas.LatestClusterScan>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/latest",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns the statistics about the latest cluster scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/latest/statistics`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest-statistics
   */
  async getExternalcontactsGraphsClusterscansLatestStatistics(options?: RequestOptions): Promise<Schemas.ClusterScanStatistics> {
    return this.http.request<Schemas.ClusterScanStatistics>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/latest/statistics",
    });
  }

  /**
   * Returns a single cluster scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphClusterScan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId-
   */
  async getExternalcontactsGraphsClusterscan(params: ExternalContacts_getExternalcontactsGraphsClusterscanParams, options?: RequestOptions): Promise<Schemas.ClusterScan> {
    return this.http.request<Schemas.ClusterScan>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/{scanId}",
      pathParams: { scanId: params.scanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns a list of clusters found by a scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphCluster:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters
   */
  async getExternalcontactsGraphsClusterscanClusters(params: ExternalContacts_getExternalcontactsGraphsClusterscanClustersParams, options?: RequestOptions): Promise<Schemas.ClusterList> {
    return this.http.request<Schemas.ClusterList>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters",
      pathParams: { scanId: params.scanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns a single cluster found by a scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphCluster:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId-
   */
  async getExternalcontactsGraphsClusterscanCluster(params: ExternalContacts_getExternalcontactsGraphsClusterscanClusterParams, options?: RequestOptions): Promise<Schemas.Cluster> {
    return this.http.request<Schemas.Cluster>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}",
      pathParams: { scanId: params.scanId, clusterId: params.clusterId },
    });
  }

  /**
   * Merge a single cluster found by a scan
   *
   * `PUT /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:graphCluster:merge
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId--merge
   */
  async putExternalcontactsGraphsClusterscanClusterMerge(params: ExternalContacts_putExternalcontactsGraphsClusterscanClusterMergeParams, options?: RequestOptions): Promise<Schemas.Cluster> {
    return this.http.request<Schemas.Cluster>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge",
      pathParams: { scanId: params.scanId, clusterId: params.clusterId },
    });
  }

  /**
   * Returns the statistics about a single cluster scan
   *
   * `GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphClusterScan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--statistics
   */
  async getExternalcontactsGraphsClusterscanStatistics(params: ExternalContacts_getExternalcontactsGraphsClusterscanStatisticsParams, options?: RequestOptions): Promise<Schemas.ClusterScanStatistics> {
    return this.http.request<Schemas.ClusterScanStatistics>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics",
      pathParams: { scanId: params.scanId },
    });
  }

  /**
   * Returns the org-wide settings for ExternalContact graph operations
   *
   * `GET /api/v2/externalcontacts/graphs/settings`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:graphSettingsGlobal:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-settings
   */
  async getExternalcontactsGraphsSettings(options?: RequestOptions): Promise<Schemas.GraphSettings> {
    return this.http.request<Schemas.GraphSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/graphs/settings",
    });
  }

  /**
   * Updates the org-wide settings for ExternalContact graph operations
   *
   * `PUT /api/v2/externalcontacts/graphs/settings`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:graphSettingsGlobal:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-settings
   */
  async putExternalcontactsGraphsSettings(params: ExternalContacts_putExternalcontactsGraphsSettingsParams, options?: RequestOptions): Promise<Schemas.GraphSettings> {
    return this.http.request<Schemas.GraphSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/graphs/settings",
      body: params.body,
    });
  }

  /**
   * Fetch a contact using an identifier type and value.
   *
   * NOTE: Deprecated. Please use /api/v2/externalcontacts/identifierlookup/contacts as an alternative endpoint instead. Phone number identifier values must be provided with the country code and a leading '+' symbol. Example: "+1 704 298 4733"
   *
   * `POST /api/v2/externalcontacts/identifierlookup`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup
   */
  async postExternalcontactsIdentifierlookup(params: ExternalContacts_postExternalcontactsIdentifierlookupParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/identifierlookup",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Fetch a contact using an identifier type and value.
   *
   * Phone number identifier values must be provided with the country code and a leading '+' symbol. Example: "+1 704 298 4733"
   *
   * `POST /api/v2/externalcontacts/identifierlookup/contacts`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-contacts
   */
  async postExternalcontactsIdentifierlookupContacts(params: ExternalContacts_postExternalcontactsIdentifierlookupContactsParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/identifierlookup/contacts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Fetch an external organization using an identifier type and value.
   *
   * This endpoint will only accept ExternalId type identifiers.
   *
   * `POST /api/v2/externalcontacts/identifierlookup/organizations`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-organizations
   */
  async postExternalcontactsIdentifierlookupOrganizations(params: ExternalContacts_postExternalcontactsIdentifierlookupOrganizationsParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/identifierlookup/organizations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Create CSV import job
   *
   * `POST /api/v2/externalcontacts/import/csv/jobs`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importCsvJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-jobs
   */
  async postExternalcontactsImportCsvJobs(params: ExternalContacts_postExternalcontactsImportCsvJobsParams, options?: RequestOptions): Promise<Schemas.CsvJobResponse> {
    return this.http.request<Schemas.CsvJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/import/csv/jobs",
      body: params.body,
    });
  }

  /**
   * Retrieve all settings for organization filtered by externalSettingsId if provided
   *
   * `GET /api/v2/externalcontacts/import/csv/settings`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importCsvSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings
   */
  async getExternalcontactsImportCsvSettings(params: ExternalContacts_getExternalcontactsImportCsvSettingsParams = {}, options?: RequestOptions): Promise<Schemas.Listing> {
    return this.http.request<Schemas.Listing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/csv/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create settings for CSV import
   *
   * `POST /api/v2/externalcontacts/import/csv/settings`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importCsvSettings:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-settings
   */
  async postExternalcontactsImportCsvSettings(params: ExternalContacts_postExternalcontactsImportCsvSettingsParams, options?: RequestOptions): Promise<Schemas.CsvSettings> {
    return this.http.request<Schemas.CsvSettings>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/import/csv/settings",
      body: params.body,
    });
  }

  /**
   * Get settings for CSV import
   *
   * `GET /api/v2/externalcontacts/import/csv/settings/{settingsId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importCsvSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings--settingsId-
   */
  async getExternalcontactsImportCsvSetting(params: ExternalContacts_getExternalcontactsImportCsvSettingParams, options?: RequestOptions): Promise<Schemas.CsvSettings> {
    return this.http.request<Schemas.CsvSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/csv/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
    });
  }

  /**
   * Update settings for CSV import
   *
   * `PUT /api/v2/externalcontacts/import/csv/settings/{settingsId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importCsvSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-csv-settings--settingsId-
   */
  async putExternalcontactsImportCsvSetting(params: ExternalContacts_putExternalcontactsImportCsvSettingParams, options?: RequestOptions): Promise<Schemas.CsvSettings> {
    return this.http.request<Schemas.CsvSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/import/csv/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
      body: params.body,
    });
  }

  /**
   * Delete settings for CSV import
   *
   * `DELETE /api/v2/externalcontacts/import/csv/settings/{settingsId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importCsvSettings:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-csv-settings--settingsId-
   */
  async deleteExternalcontactsImportCsvSetting(params: ExternalContacts_deleteExternalcontactsImportCsvSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/import/csv/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
    });
  }

  /**
   * Get url for CSV upload
   *
   * `POST /api/v2/externalcontacts/import/csv/uploads`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importCsvUpload:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-uploads
   */
  async postExternalcontactsImportCsvUploads(params: ExternalContacts_postExternalcontactsImportCsvUploadsParams, options?: RequestOptions): Promise<Schemas.CsvUploadResponse> {
    return this.http.request<Schemas.CsvUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/import/csv/uploads",
      body: params.body,
    });
  }

  /**
   * Get details for CSV upload
   *
   * `GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/details`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importCsvUpload:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--details
   */
  async getExternalcontactsImportCsvUploadDetails(params: ExternalContacts_getExternalcontactsImportCsvUploadDetailsParams, options?: RequestOptions): Promise<Schemas.CsvUploadDetailsResponse> {
    return this.http.request<Schemas.CsvUploadDetailsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/csv/uploads/{uploadId}/details",
      pathParams: { uploadId: params.uploadId },
    });
  }

  /**
   * Get preview for CSV upload
   *
   * `GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importCsvUpload:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--preview
   */
  async getExternalcontactsImportCsvUploadPreview(params: ExternalContacts_getExternalcontactsImportCsvUploadPreviewParams, options?: RequestOptions): Promise<Schemas.CsvUploadPreviewResponse> {
    return this.http.request<Schemas.CsvUploadPreviewResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview",
      pathParams: { uploadId: params.uploadId },
    });
  }

  /**
   * List jobs for organization
   *
   * `GET /api/v2/externalcontacts/import/jobs`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importJob:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs
   */
  async getExternalcontactsImportJobs(params: ExternalContacts_getExternalcontactsImportJobsParams = {}, options?: RequestOptions): Promise<Schemas.ContactImportJobEntityListing> {
    return this.http.request<Schemas.ContactImportJobEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new job
   *
   * `POST /api/v2/externalcontacts/import/jobs`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-jobs
   */
  async postExternalcontactsImportJobs(params: ExternalContacts_postExternalcontactsImportJobsParams, options?: RequestOptions): Promise<Schemas.ContactImportJobResponse> {
    return this.http.request<Schemas.ContactImportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/import/jobs",
      body: params.body,
    });
  }

  /**
   * Get job based on id
   *
   * `GET /api/v2/externalcontacts/import/jobs/{jobId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs--jobId-
   */
  async getExternalcontactsImportJob(params: ExternalContacts_getExternalcontactsImportJobParams, options?: RequestOptions): Promise<Schemas.ContactImportJobResponse> {
    return this.http.request<Schemas.ContactImportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update Job's workflow status
   *
   * `PUT /api/v2/externalcontacts/import/jobs/{jobId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-jobs--jobId-
   */
  async putExternalcontactsImportJob(params: ExternalContacts_putExternalcontactsImportJobParams, options?: RequestOptions): Promise<Schemas.ContactImportJobStatusUpdateResponse> {
    return this.http.request<Schemas.ContactImportJobStatusUpdateResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/import/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      body: params.body,
    });
  }

  /**
   * List settings for organization
   *
   * `GET /api/v2/externalcontacts/import/settings`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importSettings:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings
   */
  async getExternalcontactsImportSettings(params: ExternalContacts_getExternalcontactsImportSettingsParams = {}, options?: RequestOptions): Promise<Schemas.ContactImportSettingsEntityListing> {
    return this.http.request<Schemas.ContactImportSettingsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new settings
   *
   * `POST /api/v2/externalcontacts/import/settings`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importSettings:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-settings
   */
  async postExternalcontactsImportSettings(params: ExternalContacts_postExternalcontactsImportSettingsParams, options?: RequestOptions): Promise<Schemas.ContactImportSettings> {
    return this.http.request<Schemas.ContactImportSettings>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/import/settings",
      body: params.body,
    });
  }

  /**
   * Get setting based on id
   *
   * `GET /api/v2/externalcontacts/import/settings/{settingsId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:importSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings--settingsId-
   */
  async getExternalcontactsImportSetting(params: ExternalContacts_getExternalcontactsImportSettingParams, options?: RequestOptions): Promise<Schemas.ContactImportSettings> {
    return this.http.request<Schemas.ContactImportSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/import/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
    });
  }

  /**
   * Update settings
   *
   * `PUT /api/v2/externalcontacts/import/settings/{settingsId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-settings--settingsId-
   */
  async putExternalcontactsImportSetting(params: ExternalContacts_putExternalcontactsImportSettingParams, options?: RequestOptions): Promise<Schemas.ContactImportSettings> {
    return this.http.request<Schemas.ContactImportSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/import/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
      body: params.body,
    });
  }

  /**
   * Delete Settings
   *
   * `DELETE /api/v2/externalcontacts/import/settings/{settingsId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:importSettings:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-settings--settingsId-
   */
  async deleteExternalcontactsImportSetting(params: ExternalContacts_deleteExternalcontactsImportSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/import/settings/{settingsId}",
      pathParams: { settingsId: params.settingsId },
    });
  }

  /**
   * Merge two contacts into a new contact record
   *
   * Two curated contacts cannot be merged. Refer to the Contact Merging article on the Developer Center for details. Deprecated: This API has been superseded by a new merge API. You are encouraged to instead use /api/v2/externalcontacts/contacts/merge, which supports merging up to 25 Contacts of any type, and overriding specific fields in the resulting Contact.
   *
   * `POST /api/v2/externalcontacts/merge/contacts`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:identity:merge
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-merge-contacts
   */
  async postExternalcontactsMergeContacts(params: ExternalContacts_postExternalcontactsMergeContactsParams, options?: RequestOptions): Promise<Schemas.ExternalContact> {
    return this.http.request<Schemas.ExternalContact>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/merge/contacts",
      body: params.body,
    });
  }

  /**
   * List note exports for organization
   *
   * `GET /api/v2/externalcontacts/notes/exports`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports
   */
  async getExternalcontactsNotesExports(params: ExternalContacts_getExternalcontactsNotesExportsParams = {}, options?: RequestOptions): Promise<Schemas.NotesExportListing> {
    return this.http.request<Schemas.NotesExportListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/notes/exports",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create notes export
   *
   * `POST /api/v2/externalcontacts/notes/exports`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:add, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-notes-exports
   */
  async postExternalcontactsNotesExports(params: ExternalContacts_postExternalcontactsNotesExportsParams, options?: RequestOptions): Promise<Schemas.NotesExport> {
    return this.http.request<Schemas.NotesExport>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/notes/exports",
      body: params.body,
    });
  }

  /**
   * Get notes export for exportId
   *
   * `GET /api/v2/externalcontacts/notes/exports/{exportId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports--exportId-
   */
  async getExternalcontactsNotesExport(params: ExternalContacts_getExternalcontactsNotesExportParams, options?: RequestOptions): Promise<Schemas.NotesExport> {
    return this.http.request<Schemas.NotesExport>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/notes/exports/{exportId}",
      pathParams: { exportId: params.exportId },
    });
  }

  /**
   * Search for external organizations
   *
   * `GET /api/v2/externalcontacts/organizations`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations
   */
  async getExternalcontactsOrganizations(params: ExternalContacts_getExternalcontactsOrganizationsParams = {}, options?: RequestOptions): Promise<Schemas.ExternalOrganizationListing> {
    return this.http.request<Schemas.ExternalOrganizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { trustorId: "multi", expand: "multi", divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an external organization
   *
   * `POST /api/v2/externalcontacts/organizations`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:add, relate:externalOrganization:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations
   */
  async postExternalcontactsOrganizations(params: ExternalContacts_postExternalcontactsOrganizationsParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/organizations",
      body: params.body,
    });
  }

  /**
   * Modify or create an External Org, with powerful behaviors for finding and combining data with pre-existing External Orgs.
   *
   * You may also submit multiple Enrich operations in one request via the Bulk Enrich API at /externalcontacts/bulk/organizations. A 201 response status indicates that a new External Organization was created, whereas a 200 status indicates that an External Organization was updated
   *
   * `POST /api/v2/externalcontacts/organizations/enrich`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:enrich
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-enrich
   */
  async postExternalcontactsOrganizationsEnrich(params: ExternalContacts_postExternalcontactsOrganizationsEnrichParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/organizations/enrich",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * List organization exports for organization
   *
   * `GET /api/v2/externalcontacts/organizations/exports`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports
   */
  async getExternalcontactsOrganizationsExports(params: ExternalContacts_getExternalcontactsOrganizationsExportsParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationsExportListing> {
    return this.http.request<Schemas.OrganizationsExportListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/exports",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create organizations export
   *
   * `POST /api/v2/externalcontacts/organizations/exports`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-exports
   */
  async postExternalcontactsOrganizationsExports(params: ExternalContacts_postExternalcontactsOrganizationsExportsParams, options?: RequestOptions): Promise<Schemas.OrganizationsExport> {
    return this.http.request<Schemas.OrganizationsExport>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/organizations/exports",
      body: params.body,
    });
  }

  /**
   * Get organizations export for exportId
   *
   * `GET /api/v2/externalcontacts/organizations/exports/{exportId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports--exportId-
   */
  async getExternalcontactsOrganizationsExport(params: ExternalContacts_getExternalcontactsOrganizationsExportParams, options?: RequestOptions): Promise<Schemas.OrganizationsExport> {
    return this.http.request<Schemas.OrganizationsExport>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/exports/{exportId}",
      pathParams: { exportId: params.exportId },
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/externalcontacts/organizations/schemas`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas
   */
  async getExternalcontactsOrganizationsSchemas(options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/externalcontacts/organizations/schemas`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customFields:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-schemas
   */
  async postExternalcontactsOrganizationsSchemas(params: ExternalContacts_postExternalcontactsOrganizationsSchemasParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/organizations/schemas",
      body: params.body,
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/coretypes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes
   */
  async getExternalcontactsOrganizationsSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/coretypes",
    });
  }

  /**
   * Get a specific named core type.
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes--coreTypeName-
   */
  async getExternalcontactsOrganizationsSchemasCoretype(params: ExternalContacts_getExternalcontactsOrganizationsSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/limits`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-limits
   */
  async getExternalcontactsOrganizationsSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/{schemaId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId-
   */
  async getExternalcontactsOrganizationsSchema(params: ExternalContacts_getExternalcontactsOrganizationsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/externalcontacts/organizations/schemas/{schemaId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customFields:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations-schemas--schemaId-
   */
  async putExternalcontactsOrganizationsSchema(params: ExternalContacts_putExternalcontactsOrganizationsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/organizations/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Get all versions of an external organization's schema
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions
   */
  async getExternalcontactsOrganizationsSchemaVersions(params: ExternalContacts_getExternalcontactsOrganizationsSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions--versionId-
   */
  async getExternalcontactsOrganizationsSchemaVersion(params: ExternalContacts_getExternalcontactsOrganizationsSchemaVersionParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Fetch an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId-
   */
  async getExternalcontactsOrganization(params: ExternalContacts_getExternalcontactsOrganizationParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an external organization
   *
   * `PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId-
   */
  async putExternalcontactsOrganization(params: ExternalContacts_putExternalcontactsOrganizationParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      body: params.body,
    });
  }

  /**
   * Update specific fields of an external organization
   *
   * `PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId-
   */
  async patchExternalcontactsOrganization(params: ExternalContacts_patchExternalcontactsOrganizationParams, options?: RequestOptions): Promise<Schemas.ExternalOrganization> {
    return this.http.request<Schemas.ExternalOrganization>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      body: params.body,
    });
  }

  /**
   * Delete an external organization
   *
   * `DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:delete, relate:externalOrganization:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId-
   */
  async deleteExternalcontactsOrganization(params: ExternalContacts_deleteExternalcontactsOrganizationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
    });
  }

  /**
   * Search for external contacts in an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--contacts
   */
  async getExternalcontactsOrganizationContacts(params: ExternalContacts_getExternalcontactsOrganizationContactsParams, options?: RequestOptions): Promise<Schemas.ContactListing> {
    return this.http.request<Schemas.ContactListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * List the identifiers for an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
   */
  async getExternalcontactsOrganizationIdentifiers(params: ExternalContacts_getExternalcontactsOrganizationIdentifiersParams, options?: RequestOptions): Promise<Schemas.ExternalOrganizationIdentifierListing> {
    return this.http.request<Schemas.ExternalOrganizationIdentifierListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
    });
  }

  /**
   * Claim or release identifiers for an external organization
   *
   * `PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
   */
  async patchExternalcontactsOrganizationIdentifiers(params: ExternalContacts_patchExternalcontactsOrganizationIdentifiersParams, options?: RequestOptions): Promise<Schemas.ExternalOrganizationIdentifier> {
    return this.http.request<Schemas.ExternalOrganizationIdentifier>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      body: params.body,
    });
  }

  /**
   * List notes for an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes
   */
  async getExternalcontactsOrganizationNotes(params: ExternalContacts_getExternalcontactsOrganizationNotesParams, options?: RequestOptions): Promise<Schemas.NoteListing> {
    return this.http.request<Schemas.NoteListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a note for an external organization
   *
   * `POST /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations--externalOrganizationId--notes
   */
  async postExternalcontactsOrganizationNotes(params: ExternalContacts_postExternalcontactsOrganizationNotesParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      body: params.body,
    });
  }

  /**
   * Fetch a note for an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
   */
  async getExternalcontactsOrganizationNote(params: ExternalContacts_getExternalcontactsOrganizationNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId, noteId: params.noteId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a note for an external organization
   *
   * `PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
   */
  async putExternalcontactsOrganizationNote(params: ExternalContacts_putExternalcontactsOrganizationNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId, noteId: params.noteId },
      body: params.body,
    });
  }

  /**
   * Update an External Organization Note
   *
   * `PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
   */
  async patchExternalcontactsOrganizationNote(params: ExternalContacts_patchExternalcontactsOrganizationNoteParams, options?: RequestOptions): Promise<Schemas.Note> {
    return this.http.request<Schemas.Note>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId, noteId: params.noteId },
      body: params.body,
    });
  }

  /**
   * Delete a note for an external organization
   *
   * `DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
   */
  async deleteExternalcontactsOrganizationNote(params: ExternalContacts_deleteExternalcontactsOrganizationNoteParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId, noteId: params.noteId },
    });
  }

  /**
   * Fetch a relationship for an external organization
   *
   * `GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--relationships
   */
  async getExternalcontactsOrganizationRelationships(params: ExternalContacts_getExternalcontactsOrganizationRelationshipsParams, options?: RequestOptions): Promise<Schemas.RelationshipListing> {
    return this.http.request<Schemas.RelationshipListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Unlink the Trustor for this External Organization
   *
   * `DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--trustor
   */
  async deleteExternalcontactsOrganizationTrustor(params: ExternalContacts_deleteExternalcontactsOrganizationTrustorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor",
      pathParams: { externalOrganizationId: params.externalOrganizationId },
    });
  }

  /**
   * Links a Trustor with an External Organization
   *
   * `PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--trustor--trustorId-
   */
  async putExternalcontactsOrganizationTrustorTrustorId(params: ExternalContacts_putExternalcontactsOrganizationTrustorTrustorIdParams, options?: RequestOptions): Promise<Schemas.ExternalOrganizationTrustorLink> {
    return this.http.request<Schemas.ExternalOrganizationTrustorLink>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}",
      pathParams: { externalOrganizationId: params.externalOrganizationId, trustorId: params.trustorId },
    });
  }

  /**
   * Create a relationship
   *
   * `POST /api/v2/externalcontacts/relationships`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships
   */
  async postExternalcontactsRelationships(params: ExternalContacts_postExternalcontactsRelationshipsParams, options?: RequestOptions): Promise<Schemas.Relationship> {
    return this.http.request<Schemas.Relationship>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/relationships",
      body: params.body,
    });
  }

  /**
   * List relationship exports for organization
   *
   * `GET /api/v2/externalcontacts/relationships/exports`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports
   */
  async getExternalcontactsRelationshipsExports(params: ExternalContacts_getExternalcontactsRelationshipsExportsParams = {}, options?: RequestOptions): Promise<Schemas.RelationshipsExportListing> {
    return this.http.request<Schemas.RelationshipsExportListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/relationships/exports",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create relationships export
   *
   * `POST /api/v2/externalcontacts/relationships/exports`
   * OAuth Scopes: external-contacts
   * Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships-exports
   */
  async postExternalcontactsRelationshipsExports(params: ExternalContacts_postExternalcontactsRelationshipsExportsParams, options?: RequestOptions): Promise<Schemas.RelationshipsExport> {
    return this.http.request<Schemas.RelationshipsExport>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/relationships/exports",
      body: params.body,
    });
  }

  /**
   * Get relationships export for exportId
   *
   * `GET /api/v2/externalcontacts/relationships/exports/{exportId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports--exportId-
   */
  async getExternalcontactsRelationshipsExport(params: ExternalContacts_getExternalcontactsRelationshipsExportParams, options?: RequestOptions): Promise<Schemas.RelationshipsExport> {
    return this.http.request<Schemas.RelationshipsExport>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/relationships/exports/{exportId}",
      pathParams: { exportId: params.exportId },
    });
  }

  /**
   * Fetch a relationship
   *
   * `GET /api/v2/externalcontacts/relationships/{relationshipId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships--relationshipId-
   */
  async getExternalcontactsRelationship(params: ExternalContacts_getExternalcontactsRelationshipParams, options?: RequestOptions): Promise<Schemas.Relationship> {
    return this.http.request<Schemas.Relationship>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/relationships/{relationshipId}",
      pathParams: { relationshipId: params.relationshipId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a relationship
   *
   * `PUT /api/v2/externalcontacts/relationships/{relationshipId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-relationships--relationshipId-
   */
  async putExternalcontactsRelationship(params: ExternalContacts_putExternalcontactsRelationshipParams, options?: RequestOptions): Promise<Schemas.Relationship> {
    return this.http.request<Schemas.Relationship>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/relationships/{relationshipId}",
      pathParams: { relationshipId: params.relationshipId },
      body: params.body,
    });
  }

  /**
   * Update specific fields of a relationship
   *
   * `PATCH /api/v2/externalcontacts/relationships/{relationshipId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-relationships--relationshipId-
   */
  async patchExternalcontactsRelationship(params: ExternalContacts_patchExternalcontactsRelationshipParams, options?: RequestOptions): Promise<Schemas.Relationship> {
    return this.http.request<Schemas.Relationship>({
      ...options,
      method: "PATCH",
      path: "/api/v2/externalcontacts/relationships/{relationshipId}",
      pathParams: { relationshipId: params.relationshipId },
      body: params.body,
    });
  }

  /**
   * Delete a relationship
   *
   * `DELETE /api/v2/externalcontacts/relationships/{relationshipId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-relationships--relationshipId-
   */
  async deleteExternalcontactsRelationship(params: ExternalContacts_deleteExternalcontactsRelationshipParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/relationships/{relationshipId}",
      pathParams: { relationshipId: params.relationshipId },
    });
  }

  /**
   * Look up contacts based on an attribute. Maximum of 25 values returned.
   *
   * `GET /api/v2/externalcontacts/reversewhitepageslookup`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-reversewhitepageslookup
   */
  async getExternalcontactsReversewhitepageslookup(params: ExternalContacts_getExternalcontactsReversewhitepageslookupParams, options?: RequestOptions): Promise<Schemas.ReverseWhitepagesLookupResult> {
    return this.http.request<Schemas.ReverseWhitepagesLookupResult>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/reversewhitepageslookup",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Scan for external contacts using paging
   *
   * `GET /api/v2/externalcontacts/scan/contacts`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts
   */
  async getExternalcontactsScanContacts(params: ExternalContacts_getExternalcontactsScanContactsParams = {}, options?: RequestOptions): Promise<Schemas.CursorContactListing> {
    return this.http.request<Schemas.CursorContactListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/contacts",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for external contacts using paging
   *
   * `GET /api/v2/externalcontacts/scan/contacts/divisionviews/all`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts-divisionviews-all
   */
  async getExternalcontactsScanContactsDivisionviewsAll(params: ExternalContacts_getExternalcontactsScanContactsDivisionviewsAllParams = {}, options?: RequestOptions): Promise<Schemas.CursorContactListing> {
    return this.http.request<Schemas.CursorContactListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/contacts/divisionviews/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for notes using paging
   *
   * `GET /api/v2/externalcontacts/scan/notes`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes
   */
  async getExternalcontactsScanNotes(params: ExternalContacts_getExternalcontactsScanNotesParams = {}, options?: RequestOptions): Promise<Schemas.CursorNoteListing> {
    return this.http.request<Schemas.CursorNoteListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/notes",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for notes using paging
   *
   * `GET /api/v2/externalcontacts/scan/notes/divisionviews/all`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes-divisionviews-all
   */
  async getExternalcontactsScanNotesDivisionviewsAll(params: ExternalContacts_getExternalcontactsScanNotesDivisionviewsAllParams = {}, options?: RequestOptions): Promise<Schemas.CursorNoteListing> {
    return this.http.request<Schemas.CursorNoteListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/notes/divisionviews/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for external organizations using paging
   *
   * `GET /api/v2/externalcontacts/scan/organizations`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations
   */
  async getExternalcontactsScanOrganizations(params: ExternalContacts_getExternalcontactsScanOrganizationsParams = {}, options?: RequestOptions): Promise<Schemas.CursorOrganizationListing> {
    return this.http.request<Schemas.CursorOrganizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/organizations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for external organizations using paging
   *
   * `GET /api/v2/externalcontacts/scan/organizations/divisionviews/all`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:externalOrganization:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations-divisionviews-all
   */
  async getExternalcontactsScanOrganizationsDivisionviewsAll(params: ExternalContacts_getExternalcontactsScanOrganizationsDivisionviewsAllParams = {}, options?: RequestOptions): Promise<Schemas.CursorOrganizationListing> {
    return this.http.request<Schemas.CursorOrganizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/organizations/divisionviews/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for relationships
   *
   * `GET /api/v2/externalcontacts/scan/relationships`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:contact:view, relate:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships
   */
  async getExternalcontactsScanRelationships(params: ExternalContacts_getExternalcontactsScanRelationshipsParams = {}, options?: RequestOptions): Promise<Schemas.CursorRelationshipListing> {
    return this.http.request<Schemas.CursorRelationshipListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/relationships",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Scan for relationships
   *
   * `GET /api/v2/externalcontacts/scan/relationships/divisionviews/all`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ALL): externalContacts:contact:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships-divisionviews-all
   */
  async getExternalcontactsScanRelationshipsDivisionviewsAll(params: ExternalContacts_getExternalcontactsScanRelationshipsDivisionviewsAllParams = {}, options?: RequestOptions): Promise<Schemas.CursorRelationshipListing> {
    return this.http.request<Schemas.CursorRelationshipListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/scan/relationships/divisionviews/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
