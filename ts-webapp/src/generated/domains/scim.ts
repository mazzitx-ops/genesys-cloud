/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: SCIM (scim)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Scim_getScimGroupsParams {
  query?: {
    /** The 1-based index of the first query result. */
    startIndex?: number;
    /** The requested number of items per page. A value of 0 returns "totalResults". A page size over 25 may exceed internal resource limits and return a 429 error. For a page size over 25, use the "excludedAttributes" or "attributes" query parameters to exclude or only include secondary lookup values such as "externalId",  "roles", "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages", or "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills". */
    count?: number;
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Filters results. If nothing is specified, returns all groups. Examples of valid values: "id eq 5f4bc742-a019-4e38-8e2a-d39d5bc0b0f3", "displayname eq Sales". */
    filter?: string;
  };
}

export interface Scim_getScimGroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/groups. */
  groupId: string;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_putScimGroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/groups. */
  groupId: string;
  /** The information used to replace a group. */
  body: Schemas.ScimV2Group;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_patchScimGroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/groups. */
  groupId: string;
  /** The information used to modify a group. */
  body: Schemas.ScimV2PatchRequest;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_getScimResourcetypeParams {
  /** The type of resource. Returned with GET /api/v2/scim/resourcetypes. */
  resourceType: "User" | "Group" | "ServiceProviderConfig" | "ResourceType" | "Schema";
}

export interface Scim_getScimSchemasParams {
  query?: {
    /** Filtered results are invalid and return 403 Unauthorized. */
    filter?: string;
  };
}

export interface Scim_getScimSchemaParams {
  /** The ID of a schema. Returned with GET /api/v2/scim/schemas. */
  schemaId: "urn:ietf:params:scim:schemas:core:2.0:User" | "urn:ietf:params:scim:schemas:core:2.0:Group" | "urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig" | "urn:ietf:params:scim:schemas:core:2.0:ResourceType" | "urn:ietf:params:scim:schemas:core:2.0:Schema" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User";
}

export interface Scim_getScimServiceproviderconfigParams {
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/serviceproviderconfig. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_getScimUsersParams {
  query?: {
    /** The 1-based index of the first query result. */
    startIndex?: number;
    /** The requested number of items per page. A value of 0 returns "totalResults". A page size over 25 may exceed internal resource limits and return a 429 error. For a page size over 25, use the "excludedAttributes" or "attributes" query parameters to exclude or only include secondary lookup values such as "externalId",  "roles", "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages", or "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills". */
    count?: number;
    /** Indicates which attributes to include. Returns these attributes and the "id", "userName", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns the "id", "userName", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Filters results. If nothing is specified, returns all active users. Examples of valid values: "id eq 857449b0-d9e7-4cd0-acbf-a6adfb9ef1e9", "userName eq search@sample.org", "manager eq 16e10e2f-1136-43fe-bb84-eac073168a49", "email eq search@sample.org", "division eq divisionName", "externalId eq 167844", "active eq false", "employeeNumber eq 9876543210". */
    filter?: string;
  };
}

export interface Scim_postScimUsersParams {
  /** The information used to create a user. */
  body: Schemas.ScimV2CreateUser;
}

export interface Scim_getScimUserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/users. */
  userId: string;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "userName", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns the "id", "userName", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_putScimUserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/users. */
  userId: string;
  /** The information used to replace a user. */
  body: Schemas.ScimV2User;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_patchScimUserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/users. */
  userId: string;
  /** The information used to modify a user. */
  body: Schemas.ScimV2PatchRequest;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_deleteScimUserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/users. */
  userId: string;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_getScimV2GroupsParams {
  query: {
    /** The 1-based index of the first query result. */
    startIndex?: number;
    /** The requested number of items per page. A value of 0 returns "totalResults". A page size over 25 may exceed internal resource limits and return a 429 error. For a page size over 25, use the "excludedAttributes" or "attributes" query parameters to exclude or only include secondary lookup values such as "externalId",  "roles", "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages", or "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills". */
    count?: number;
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Filters results. If nothing is specified, returns all groups. Examples of valid values: "id eq 5f4bc742-a019-4e38-8e2a-d39d5bc0b0f3", "displayname eq Sales". */
    filter: string;
  };
}

export interface Scim_getScimV2GroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/v2/groups. */
  groupId: string;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_putScimV2GroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/v2/groups. */
  groupId: string;
  /** The information used to replace a group. */
  body: Schemas.ScimV2Group;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_patchScimV2GroupParams {
  /** The ID of a group. Returned with GET /api/v2/scim/v2/groups. */
  groupId: string;
  /** The information used to modify a group. */
  body: Schemas.ScimV2PatchRequest;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns "id", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "displayName" | "members" | "externalId" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:id" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:Group:meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:Group:displayName" | "urn:ietf:params:scim:schemas:core:2.0:Group:members" | "urn:ietf:params:scim:schemas:core:2.0:Group:externalId")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/groups/{groupId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_getScimV2ResourcetypeParams {
  /** The type of resource. Returned with GET /api/v2/scim/v2/resourcetypes. */
  resourceType: "User" | "Group" | "ServiceProviderConfig" | "ResourceType" | "Schema";
}

export interface Scim_getScimV2SchemasParams {
  query?: {
    /** Filtered results are invalid and return 403 Unauthorized. */
    filter?: string;
  };
}

export interface Scim_getScimV2SchemaParams {
  /** The ID of a schema. Returned with GET /api/v2/scim/v2/schemas. */
  schemaId: "urn:ietf:params:scim:schemas:core:2.0:User" | "urn:ietf:params:scim:schemas:core:2.0:Group" | "urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig" | "urn:ietf:params:scim:schemas:core:2.0:ResourceType" | "urn:ietf:params:scim:schemas:core:2.0:Schema" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User";
}

export interface Scim_getScimV2ServiceproviderconfigParams {
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/serviceproviderconfig. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_getScimV2UsersParams {
  query?: {
    /** The 1-based index of the first query result. */
    startIndex?: number;
    /** The requested number of items per page. A value of 0 returns "totalResults". A page size over 25 may exceed internal resource limits and return a 429 error. For a page size over 25, use the "excludedAttributes" or "attributes" query parameters to exclude or only include secondary lookup values such as "externalId",  "roles", "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages", or "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills". */
    count?: number;
    /** Indicates which attributes to include. Returns these attributes and the "id", "userName", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns the "id", "userName", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Filters results. If nothing is specified, returns all active users. Examples of valid values: "id eq 857449b0-d9e7-4cd0-acbf-a6adfb9ef1e9", "userName eq search@sample.org", "manager eq 16e10e2f-1136-43fe-bb84-eac073168a49", "email eq search@sample.org", "division eq divisionName", "externalId eq 167844", "active eq false", "employeeNumber eq 9876543210". */
    filter?: string;
  };
}

export interface Scim_postScimV2UsersParams {
  /** The information used to create a user. */
  body: Schemas.ScimV2CreateUser;
}

export interface Scim_getScimV2UserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/v2/users. */
  userId: string;
  query?: {
    /** Indicates which attributes to include. Returns these attributes and the "id", "userName", "active", and "meta" attributes. Use "attributes" to avoid expensive secondary calls for the default attributes. */
    attributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
    /** Indicates which attributes to exclude. Returns the default attributes minus "excludedAttributes". Always returns the "id", "userName", "active", and "meta" attributes. Use "excludedAttributes" to avoid expensive secondary calls for the default attributes. */
    excludedAttributes?: ("id" | "userName" | "displayName" | "title" | "active" | "externalId" | "phoneNumbers" | "emails" | "groups" | "roles" | "meta" | "meta.version" | "meta.lastModified" | "urn:ietf:params:scim:schemas:core:2.0:User:id" | "urn:ietf:params:scim:schemas:core:2.0:User:userName" | "urn:ietf:params:scim:schemas:core:2.0:User:displayName" | "urn:ietf:params:scim:schemas:core:2.0:User:title" | "urn:ietf:params:scim:schemas:core:2.0:User:active" | "urn:ietf:params:scim:schemas:core:2.0:User:externalId" | "urn:ietf:params:scim:schemas:core:2.0:User:phoneNumbers" | "urn:ietf:params:scim:schemas:core:2.0:User:emails" | "urn:ietf:params:scim:schemas:core:2.0:User:groups" | "urn:ietf:params:scim:schemas:core:2.0:User:roles" | "urn:ietf:params:scim:schemas:core:2.0:User:meta" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.version" | "urn:ietf:params:scim:schemas:core:2.0:User:meta.lastModified" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:department" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:manager.value" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber" | "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:dateHire" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingSkills" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:routingLanguages" | "urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User:externalIds")[];
  };
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns the current configuration of the resource. If the ETag is current, returns 304 Not Modified. */
    "If-None-Match"?: string;
  };
}

export interface Scim_putScimV2UserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/v2/users. */
  userId: string;
  /** The information used to replace a user. */
  body: Schemas.ScimV2User;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_patchScimV2UserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/v2/users. */
  userId: string;
  /** The information used to modify a user. */
  body: Schemas.ScimV2PatchRequest;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

export interface Scim_deleteScimV2UserParams {
  /** The ID of a user. Returned with GET /api/v2/scim/v2/users. */
  userId: string;
  headers?: {
    /** The ETag of a resource in double quotes. Returned as header and meta.version with initial call to GET /api/v2/scim/v2/users/{userId}. Example: "42". If the ETag is different from the version on the server, returns 400 with a "scimType" of "invalidVers". */
    "If-Match"?: string;
  };
}

/**
 * SCIM API (30 operations).
 * System for Cross-domain Identity Management
 * @see https://developer.genesys.cloud/useragentman/scim/scim-apis
 */
export class ScimApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of groups
   *
   * `GET /api/v2/scim/groups`
   * OAuth Scopes: scim, scim:readonly
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups
   */
  async getScimGroups(params: Scim_getScimGroupsParams = {}, options?: RequestOptions): Promise<Schemas.ScimGroupListResponse> {
    return this.http.request<Schemas.ScimGroupListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/groups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a group
   *
   * `GET /api/v2/scim/groups/{groupId}`
   * OAuth Scopes: scim, scim:readonly
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups--groupId-
   */
  async getScimGroup(params: Scim_getScimGroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Replace a group
   *
   * `PUT /api/v2/scim/groups/{groupId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-groups--groupId-
   */
  async putScimGroup(params: Scim_putScimGroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "PUT",
      path: "/api/v2/scim/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Modify a group
   *
   * `PATCH /api/v2/scim/groups/{groupId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-groups--groupId-
   */
  async patchScimGroup(params: Scim_patchScimGroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "PATCH",
      path: "/api/v2/scim/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a list of resource types
   *
   * `GET /api/v2/scim/resourcetypes`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes
   */
  async getScimResourcetypes(options?: RequestOptions): Promise<Schemas.ScimConfigResourceTypesListResponse> {
    return this.http.request<Schemas.ScimConfigResourceTypesListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/resourcetypes",
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a resource type
   *
   * `GET /api/v2/scim/resourcetypes/{resourceType}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes--resourceType-
   */
  async getScimResourcetype(params: Scim_getScimResourcetypeParams, options?: RequestOptions): Promise<Schemas.ScimConfigResourceType> {
    return this.http.request<Schemas.ScimConfigResourceType>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/resourcetypes/{resourceType}",
      pathParams: { resourceType: params.resourceType },
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a list of SCIM schemas
   *
   * `GET /api/v2/scim/schemas`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas
   */
  async getScimSchemas(params: Scim_getScimSchemasParams = {}, options?: RequestOptions): Promise<Schemas.ScimV2SchemaListResponse> {
    return this.http.request<Schemas.ScimV2SchemaListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/schemas",
      query: params.query as Record<string, QueryParamValue> | undefined,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a SCIM schema
   *
   * `GET /api/v2/scim/schemas/{schemaId}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas--schemaId-
   */
  async getScimSchema(params: Scim_getScimSchemaParams, options?: RequestOptions): Promise<Schemas.ScimV2SchemaDefinition> {
    return this.http.request<Schemas.ScimV2SchemaDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a service provider's configuration
   *
   * `GET /api/v2/scim/serviceproviderconfig`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-serviceproviderconfig
   */
  async getScimServiceproviderconfig(params: Scim_getScimServiceproviderconfigParams = {}, options?: RequestOptions): Promise<Schemas.ScimServiceProviderConfig> {
    return this.http.request<Schemas.ScimServiceProviderConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/serviceproviderconfig",
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a list of users
   *
   * To return all active users, do not use the filter parameter. To return inactive users, set the filter parameter to "active eq false". By default, returns SCIM attributes "externalId", "enterprise-user:manager", and "roles". To exclude these attributes, set the attributes parameter to "id,active" or the excludeAttributes parameter to "externalId,roles,urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division".
   *
   * `GET /api/v2/scim/users`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users
   */
  async getScimUsers(params: Scim_getScimUsersParams = {}, options?: RequestOptions): Promise<Schemas.ScimUserListResponse> {
    return this.http.request<Schemas.ScimUserListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Create a user
   *
   * `POST /api/v2/scim/users`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-users
   */
  async postScimUsers(params: Scim_postScimUsersParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "POST",
      path: "/api/v2/scim/users",
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a user
   *
   * `GET /api/v2/scim/users/{userId}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users--userId-
   */
  async getScimUser(params: Scim_getScimUserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/users/{userId}",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Replace a user
   *
   * `PUT /api/v2/scim/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-users--userId-
   */
  async putScimUser(params: Scim_putScimUserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "PUT",
      path: "/api/v2/scim/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Modify a user
   *
   * `PATCH /api/v2/scim/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-users--userId-
   */
  async patchScimUser(params: Scim_patchScimUserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "PATCH",
      path: "/api/v2/scim/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Delete a user
   *
   * `DELETE /api/v2/scim/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:user:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-users--userId-
   */
  async deleteScimUser(params: Scim_deleteScimUserParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/scim/users/{userId}",
      pathParams: { userId: params.userId },
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a list of groups
   *
   * `GET /api/v2/scim/v2/groups`
   * OAuth Scopes: scim, scim:readonly
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups
   */
  async getScimV2Groups(params: Scim_getScimV2GroupsParams, options?: RequestOptions): Promise<Schemas.ScimGroupListResponse> {
    return this.http.request<Schemas.ScimGroupListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/groups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a group
   *
   * `GET /api/v2/scim/v2/groups/{groupId}`
   * OAuth Scopes: scim, scim:readonly
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups--groupId-
   */
  async getScimV2Group(params: Scim_getScimV2GroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Replace a group
   *
   * `PUT /api/v2/scim/v2/groups/{groupId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-groups--groupId-
   */
  async putScimV2Group(params: Scim_putScimV2GroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "PUT",
      path: "/api/v2/scim/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Modify a group
   *
   * `PATCH /api/v2/scim/v2/groups/{groupId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-groups--groupId-
   */
  async patchScimV2Group(params: Scim_patchScimV2GroupParams, options?: RequestOptions): Promise<Schemas.ScimV2Group> {
    return this.http.request<Schemas.ScimV2Group>({
      ...options,
      method: "PATCH",
      path: "/api/v2/scim/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a list of resource types
   *
   * `GET /api/v2/scim/v2/resourcetypes`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes
   */
  async getScimV2Resourcetypes(options?: RequestOptions): Promise<Schemas.ScimConfigResourceTypesListResponse> {
    return this.http.request<Schemas.ScimConfigResourceTypesListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/resourcetypes",
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a resource type
   *
   * `GET /api/v2/scim/v2/resourcetypes/{resourceType}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes--resourceType-
   */
  async getScimV2Resourcetype(params: Scim_getScimV2ResourcetypeParams, options?: RequestOptions): Promise<Schemas.ScimConfigResourceType> {
    return this.http.request<Schemas.ScimConfigResourceType>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/resourcetypes/{resourceType}",
      pathParams: { resourceType: params.resourceType },
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a list of SCIM schemas
   *
   * `GET /api/v2/scim/v2/schemas`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas
   */
  async getScimV2Schemas(params: Scim_getScimV2SchemasParams = {}, options?: RequestOptions): Promise<Schemas.ScimV2SchemaListResponse> {
    return this.http.request<Schemas.ScimV2SchemaListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/schemas",
      query: params.query as Record<string, QueryParamValue> | undefined,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a SCIM schema
   *
   * `GET /api/v2/scim/v2/schemas/{schemaId}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas--schemaId-
   */
  async getScimV2Schema(params: Scim_getScimV2SchemaParams, options?: RequestOptions): Promise<Schemas.ScimV2SchemaDefinition> {
    return this.http.request<Schemas.ScimV2SchemaDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a service provider's configuration
   *
   * `GET /api/v2/scim/v2/serviceproviderconfig`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-serviceproviderconfig
   */
  async getScimV2Serviceproviderconfig(params: Scim_getScimV2ServiceproviderconfigParams = {}, options?: RequestOptions): Promise<Schemas.ScimServiceProviderConfig> {
    return this.http.request<Schemas.ScimServiceProviderConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/serviceproviderconfig",
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a list of users
   *
   * To return all active users, do not use the filter parameter. To return inactive users, set the filter parameter to "active eq false". By default, returns SCIM attributes "externalId", "enterprise-user:manager", and "roles". To exclude these attributes, set the attributes parameter to "id,active" or the excludeAttributes parameter to "externalId,roles,urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:division".
   *
   * `GET /api/v2/scim/v2/users`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users
   */
  async getScimV2Users(params: Scim_getScimV2UsersParams = {}, options?: RequestOptions): Promise<Schemas.ScimUserListResponse> {
    return this.http.request<Schemas.ScimUserListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Create a user
   *
   * `POST /api/v2/scim/v2/users`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-v2-users
   */
  async postScimV2Users(params: Scim_postScimV2UsersParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "POST",
      path: "/api/v2/scim/v2/users",
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
    });
  }

  /**
   * Get a user
   *
   * `GET /api/v2/scim/v2/users/{userId}`
   * OAuth Scopes: scim, scim:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users--userId-
   */
  async getScimV2User(params: Scim_getScimV2UserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "GET",
      path: "/api/v2/scim/v2/users/{userId}",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { attributes: "multi", excludedAttributes: "multi" } as Record<string, CollectionFormat>,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Replace a user
   *
   * `PUT /api/v2/scim/v2/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-users--userId-
   */
  async putScimV2User(params: Scim_putScimV2UserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "PUT",
      path: "/api/v2/scim/v2/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Modify a user
   *
   * `PATCH /api/v2/scim/v2/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-users--userId-
   */
  async patchScimV2User(params: Scim_patchScimV2UserParams, options?: RequestOptions): Promise<Schemas.ScimV2User> {
    return this.http.request<Schemas.ScimV2User>({
      ...options,
      method: "PATCH",
      path: "/api/v2/scim/v2/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Delete a user
   *
   * `DELETE /api/v2/scim/v2/users/{userId}`
   * OAuth Scopes: scim
   * Permissions (ANY): directory:user:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-v2-users--userId-
   */
  async deleteScimV2User(params: Scim_deleteScimV2UserParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/scim/v2/users/{userId}",
      pathParams: { userId: params.userId },
      contentType: "application/scim+json",
      accept: "application/scim+json",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

}
