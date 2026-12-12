/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Case Management (case-management)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface CaseManagement_getCasemanagementCaseplansParams {
  query?: {
    /** Cursor that points to the end of the previously returned set of Caseplans. */
    after?: string;
    /** Number of Caseplans to return. Maximum is 200. */
    pageSize?: number;
    /** Filter by customer intent. */
    customerIntentId?: string;
    /** Filter by divisions. */
    divisionIds?: string;
  };
}

export interface CaseManagement_postCasemanagementCaseplansParams {
  /** Caseplan create request. */
  body: Schemas.CaseplanCreate;
}

export interface CaseManagement_postCasemanagementCaseplansQueryParams {
  /** Caseplan query request. */
  body: Schemas.CaseplanQueryRequest;
}

export interface CaseManagement_getCasemanagementCaseplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
}

export interface CaseManagement_patchCasemanagementCaseplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan update. */
  body: Schemas.CaseplanUpdate;
}

export interface CaseManagement_deleteCasemanagementCaseplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
}

export interface CaseManagement_postCasemanagementCaseplanDataschemasParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Data schema reference. */
  body: Schemas.CaseplanDataSchemaRequest;
}

export interface CaseManagement_putCasemanagementCaseplanDataschemaParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Schema key (for example "default"). */
  schemaKeyName: string;
  /** Data schema reference. */
  body: Schemas.CaseplanDataSchemaRequest;
}

export interface CaseManagement_deleteCasemanagementCaseplanDataschemaParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Schema key (for example "default"). */
  schemaKeyName: string;
}

export interface CaseManagement_putCasemanagementCaseplanIntakesettingsParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Intake settings update. */
  body: Schemas.IntakeSettingsUpdate;
}

export interface CaseManagement_postCasemanagementCaseplanPublishParams {
  /** Caseplan identifier. */
  caseplanId: string;
}

export interface CaseManagement_postCasemanagementCaseplanStageplansParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Stageplan create request. */
  body: Schemas.StageplanCreate;
}

export interface CaseManagement_patchCasemanagementCaseplanStageplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  /** Stageplan update. */
  body: Schemas.StageplanUpdate;
}

export interface CaseManagement_deleteCasemanagementCaseplanStageplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Stageplan identifier. */
  stageplanId: string;
}

export interface CaseManagement_postCasemanagementCaseplanStageplanRepositionParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  /** Stageplan reposition request. */
  body: Schemas.StageplanReposition;
}

export interface CaseManagement_patchCasemanagementCaseplanStageplanStepplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  /** Stepplan identifier. */
  stepplanId: string;
  /** Stepplan update. */
  body: Schemas.StepplanUpdate;
}

export interface CaseManagement_postCasemanagementCaseplanVersionsParams {
  /** Caseplan identifier. */
  caseplanId: string;
}

export interface CaseManagement_getCasemanagementCaseplanVersionParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
}

export interface CaseManagement_getCasemanagementCaseplanVersionDataschemasParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
}

export interface CaseManagement_getCasemanagementCaseplanVersionIntakesettingsParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
}

export interface CaseManagement_getCasemanagementCaseplanVersionStageplansParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
  query?: {
    /** Cursor that points to the end of the previously returned page. */
    after?: string;
    /** Number of entities to return. Maximum is 200. */
    pageSize?: number;
    /** Fields to expand. */
    expands?: "caseplan"[];
  };
}

export interface CaseManagement_getCasemanagementCaseplanVersionStageplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  query?: {
    /** Fields to expand. */
    expands?: "caseplan"[];
  };
}

export interface CaseManagement_getCasemanagementCaseplanVersionStageplanStepplansParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  query?: {
    /** Cursor that points to the end of the previously returned page. */
    after?: string;
    /** Number of entities to return. Maximum is 200. */
    pageSize?: number;
    /** Fields to expand. */
    expands?: ("caseplan" | "stageplan" | "worktype")[];
  };
}

export interface CaseManagement_getCasemanagementCaseplanVersionStageplanStepplanParams {
  /** Caseplan identifier. */
  caseplanId: string;
  /** Caseplan version identifier. */
  versionId: string;
  /** Stageplan identifier. */
  stageplanId: string;
  /** Stepplan identifier. */
  stepplanId: string;
  query?: {
    /** Fields to expand. */
    expands?: ("stageplan" | "caseplan" | "worktype")[];
  };
}

export interface CaseManagement_postCasemanagementCasesParams {
  /** Case create request. */
  body: Schemas.CaseCreate;
}

export interface CaseManagement_postCasemanagementCasesAssociationsQueryParams {
  /** Case association query request. */
  body: Schemas.CaseAssociationQuery;
}

export interface CaseManagement_getCasemanagementCasesExternalcontactParams {
  /** External contact identifier. */
  externalContactId: string;
  query?: {
    /** Cursor pointing to the end of the previously returned page of Cases. */
    after?: string;
    /** Number of Cases to return (maximum 200). */
    pageSize?: number;
    /** Filter by divisions. */
    divisionIds?: string;
    /** Fields to expand. */
    expands?: "caseplan"[];
  };
}

export interface CaseManagement_postCasemanagementCasesQueryJobsParams {
  /** Case query job create request. */
  body: Schemas.CaseQueryJobCreate;
}

export interface CaseManagement_getCasemanagementCasesQueryJobParams {
  /** Job ID */
  jobId: string;
}

export interface CaseManagement_getCasemanagementCasesQueryJobResultsParams {
  /** Job ID */
  jobId: string;
}

export interface CaseManagement_getCasemanagementCasesReferenceParams {
  /** Case reference. */
  referenceId: string;
  query?: {
    /** Attributes to expand. Comma-separated if more than one. */
    expands?: ("caseplan" | "owner" | "modifiedBy" | "externalContact" | "customerIntent")[];
  };
}

export interface CaseManagement_getCasemanagementCaseParams {
  /** Case identifier. */
  caseId: string;
  query?: {
    /** Attributes to expand. Comma-separated if more than one. */
    expands?: ("caseplan" | "owner" | "modifiedBy" | "externalContact" | "customerIntent")[];
  };
}

export interface CaseManagement_deleteCasemanagementCaseParams {
  /** Case identifier. */
  caseId: string;
}

export interface CaseManagement_getCasemanagementCaseAssociationsParams {
  /** Case identifier. */
  caseId: string;
  query?: {
    /** Cursor that points to the end of the previously returned page. */
    after?: string;
    /** Number of entities to return. Maximum is 200. */
    pageSize?: number;
  };
}

export interface CaseManagement_postCasemanagementCaseAssociationsParams {
  /** Case identifier. */
  caseId: string;
  /** Case association create request. */
  body: Schemas.CaseAssociationCreate;
}

export interface CaseManagement_getCasemanagementCaseAssociationParams {
  /** Case identifier. */
  caseId: string;
  /** Case association identifier. */
  associationId: string;
}

export interface CaseManagement_getCasemanagementCaseCommentsParams {
  /** Case identifier. */
  caseId: string;
  query?: {
    /** Cursor pointing to the end of the previously returned page of comments. */
    after?: string;
    /** Number of comments to return. Maximum is 100. */
    pageSize?: number;
    /** Ascending or descending sort order. */
    sortOrder?: "asc" | "desc";
  };
}

export interface CaseManagement_postCasemanagementCaseCommentsParams {
  /** Case identifier. */
  caseId: string;
  /** Comment create request. */
  body: Schemas.CommentCreate;
}

export interface CaseManagement_deleteCasemanagementCaseCommentsMeCommentIdParams {
  /** Case identifier. */
  caseId: string;
  /** Comment identifier. */
  commentId: string;
}

export interface CaseManagement_getCasemanagementCaseCommentParams {
  /** Case identifier. */
  caseId: string;
  /** Comment identifier. */
  commentId: string;
}

export interface CaseManagement_patchCasemanagementCaseDatedueParams {
  /** Case identifier. */
  caseId: string;
  /** Due date update. */
  body: Schemas.CaseDateDueUpdate;
}

export interface CaseManagement_patchCasemanagementCaseOwnerParams {
  /** Case identifier. */
  caseId: string;
  /** OwnerId */
  body: Schemas.CaseOwnerUpdate;
}

export interface CaseManagement_patchCasemanagementCasePriorityParams {
  /** Case identifier. */
  caseId: string;
  /** Priority update. */
  body: Schemas.CasePriorityUpdate;
}

export interface CaseManagement_getCasemanagementCaseStagesParams {
  /** Case identifier. */
  caseId: string;
  query?: {
    /** Cursor that points to the end of the previously returned page. */
    after?: string;
    /** Number of entities to return. Maximum is 200. */
    pageSize?: number;
  };
}

export interface CaseManagement_getCasemanagementCaseStageParams {
  /** Case identifier. */
  caseId: string;
  /** Stage identifier. */
  stageId: string;
}

export interface CaseManagement_getCasemanagementCaseStageStepsParams {
  /** Case identifier. */
  caseId: string;
  /** Stage identifier. */
  stageId: string;
  query?: {
    /** Cursor that points to the end of the previously returned page. */
    after?: string;
    /** Number of entities to return. Maximum is 200. */
    pageSize?: number;
  };
}

export interface CaseManagement_getCasemanagementCaseStageStepParams {
  /** Case identifier. */
  caseId: string;
  /** Stage identifier. */
  stageId: string;
  /** Step identifier. */
  stepId: string;
}

export interface CaseManagement_patchCasemanagementCaseSummaryParams {
  /** Case identifier. */
  caseId: string;
  /** Summary update. */
  body: Schemas.CaseSummaryUpdate;
}

export interface CaseManagement_postCasemanagementCaseTerminateJobsParams {
  /** Case identifier. */
  caseId: string;
}

export interface CaseManagement_getCasemanagementCaseTerminateJobParams {
  /** Case identifier. */
  caseId: string;
  /** Terminate Job identifier. */
  jobId: string;
}

/**
 * Case Management API (50 operations).
 * Case Management
 */
export class CaseManagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of Caseplans.
   *
   * `GET /api/v2/casemanagement/caseplans`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans
   */
  async getCasemanagementCaseplans(params: CaseManagement_getCasemanagementCaseplansParams = {}, options?: RequestOptions): Promise<Schemas.CaseplanListing> {
    return this.http.request<Schemas.CaseplanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Caseplan.
   *
   * `POST /api/v2/casemanagement/caseplans`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseplan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans
   */
  async postCasemanagementCaseplans(params: CaseManagement_postCasemanagementCaseplansParams, options?: RequestOptions): Promise<Schemas.CaseplanCreateResponse> {
    return this.http.request<Schemas.CaseplanCreateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans",
      body: params.body,
    });
  }

  /**
   * Query for Caseplans.
   *
   * This endpoint supports two filtering modes. The recommended approach uses 'filters' (generic filter model) and 'attributes' (field projection). During the migration period, the legacy fields 'name', 'nameSearchType', and 'divisionIds' remain available as an alternative.
   *
   * `POST /api/v2/casemanagement/caseplans/query`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans-query
   */
  async postCasemanagementCaseplansQuery(params: CaseManagement_postCasemanagementCaseplansQueryParams, options?: RequestOptions): Promise<Schemas.CaseplanQueryEntityListing> {
    return this.http.request<Schemas.CaseplanQueryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/query",
      body: params.body,
    });
  }

  /**
   * Get a Caseplan.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId-
   */
  async getCasemanagementCaseplan(params: CaseManagement_getCasemanagementCaseplanParams, options?: RequestOptions): Promise<Schemas.Caseplan> {
    return this.http.request<Schemas.Caseplan>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}",
      pathParams: { caseplanId: params.caseplanId },
    });
  }

  /**
   * Update the attributes of a Caseplan.
   *
   * `PATCH /api/v2/casemanagement/caseplans/{caseplanId}`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId-
   */
  async patchCasemanagementCaseplan(params: CaseManagement_patchCasemanagementCaseplanParams, options?: RequestOptions): Promise<Schemas.Caseplan> {
    return this.http.request<Schemas.Caseplan>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}",
      pathParams: { caseplanId: params.caseplanId },
      body: params.body,
    });
  }

  /**
   * Delete a Caseplan.
   *
   * `DELETE /api/v2/casemanagement/caseplans/{caseplanId}`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId-
   */
  async deleteCasemanagementCaseplan(params: CaseManagement_deleteCasemanagementCaseplanParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}",
      pathParams: { caseplanId: params.caseplanId },
    });
  }

  /**
   * Add a data schema to a draft Caseplan.
   *
   * `POST /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplanDataSchemas:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--dataschemas
   */
  async postCasemanagementCaseplanDataschemas(params: CaseManagement_postCasemanagementCaseplanDataschemasParams, options?: RequestOptions): Promise<Schemas.CaseplanDataSchema> {
    return this.http.request<Schemas.CaseplanDataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas",
      pathParams: { caseplanId: params.caseplanId },
      body: params.body,
    });
  }

  /**
   * Update a data schema on a draft Caseplan.
   *
   * `PUT /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplanDataSchemas:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
   */
  async putCasemanagementCaseplanDataschema(params: CaseManagement_putCasemanagementCaseplanDataschemaParams, options?: RequestOptions): Promise<Schemas.CaseplanDataSchema> {
    return this.http.request<Schemas.CaseplanDataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}",
      pathParams: { caseplanId: params.caseplanId, schemaKeyName: params.schemaKeyName },
      body: params.body,
    });
  }

  /**
   * Remove a data schema from a draft Caseplan.
   *
   * `DELETE /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplanDataSchemas:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
   */
  async deleteCasemanagementCaseplanDataschema(params: CaseManagement_deleteCasemanagementCaseplanDataschemaParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}",
      pathParams: { caseplanId: params.caseplanId, schemaKeyName: params.schemaKeyName },
    });
  }

  /**
   * Update the intake settings for a Caseplan.
   *
   * `PUT /api/v2/casemanagement/caseplans/{caseplanId}/intakesettings`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseplanIntakeSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--intakesettings
   */
  async putCasemanagementCaseplanIntakesettings(params: CaseManagement_putCasemanagementCaseplanIntakesettingsParams, options?: RequestOptions): Promise<Schemas.IntakeSettingsListing> {
    return this.http.request<Schemas.IntakeSettingsListing>({
      ...options,
      method: "PUT",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/intakesettings",
      pathParams: { caseplanId: params.caseplanId },
      body: params.body,
    });
  }

  /**
   * Publish Caseplan.
   *
   * `POST /api/v2/casemanagement/caseplans/{caseplanId}/publish`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseplan:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--publish
   */
  async postCasemanagementCaseplanPublish(params: CaseManagement_postCasemanagementCaseplanPublishParams, options?: RequestOptions): Promise<Schemas.Caseplan> {
    return this.http.request<Schemas.Caseplan>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/publish",
      pathParams: { caseplanId: params.caseplanId },
    });
  }

  /**
   * Create a Stageplan on a draft Caseplan.
   *
   * `POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:stageplan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans
   */
  async postCasemanagementCaseplanStageplans(params: CaseManagement_postCasemanagementCaseplanStageplansParams, options?: RequestOptions): Promise<Schemas.Stageplan> {
    return this.http.request<Schemas.Stageplan>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/stageplans",
      pathParams: { caseplanId: params.caseplanId },
      body: params.body,
    });
  }

  /**
   * Update the attributes of a Stageplan.
   *
   * `PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:stageplan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
   */
  async patchCasemanagementCaseplanStageplan(params: CaseManagement_patchCasemanagementCaseplanStageplanParams, options?: RequestOptions): Promise<Schemas.Stageplan> {
    return this.http.request<Schemas.Stageplan>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}",
      pathParams: { caseplanId: params.caseplanId, stageplanId: params.stageplanId },
      body: params.body,
    });
  }

  /**
   * Delete a Stageplan from a draft Caseplan.
   *
   * `DELETE /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:stageplan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
   */
  async deleteCasemanagementCaseplanStageplan(params: CaseManagement_deleteCasemanagementCaseplanStageplanParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}",
      pathParams: { caseplanId: params.caseplanId, stageplanId: params.stageplanId },
    });
  }

  /**
   * Reposition a Stageplan within a draft Caseplan.
   *
   * `POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:stageplan:reposition
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--reposition
   */
  async postCasemanagementCaseplanStageplanReposition(params: CaseManagement_postCasemanagementCaseplanStageplanRepositionParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition",
      pathParams: { caseplanId: params.caseplanId, stageplanId: params.stageplanId },
      body: params.body,
    });
  }

  /**
   * Update the attributes of a Stepplan.
   *
   * `PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:stepplan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--stepplans--stepplanId-
   */
  async patchCasemanagementCaseplanStageplanStepplan(params: CaseManagement_patchCasemanagementCaseplanStageplanStepplanParams, options?: RequestOptions): Promise<Schemas.Stepplan> {
    return this.http.request<Schemas.Stepplan>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}",
      pathParams: { caseplanId: params.caseplanId, stageplanId: params.stageplanId, stepplanId: params.stepplanId },
      body: params.body,
    });
  }

  /**
   * Create Caseplan version.
   *
   * `POST /api/v2/casemanagement/caseplans/{caseplanId}/versions`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:caseplan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--versions
   */
  async postCasemanagementCaseplanVersions(params: CaseManagement_postCasemanagementCaseplanVersionsParams, options?: RequestOptions): Promise<Schemas.Caseplan> {
    return this.http.request<Schemas.Caseplan>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions",
      pathParams: { caseplanId: params.caseplanId },
    });
  }

  /**
   * Get a Caseplan version.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplan:version
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId-
   */
  async getCasemanagementCaseplanVersion(params: CaseManagement_getCasemanagementCaseplanVersionParams, options?: RequestOptions): Promise<Schemas.Caseplan> {
    return this.http.request<Schemas.Caseplan>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId },
    });
  }

  /**
   * Get the data schemas for a Caseplan version.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplanDataSchemas:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--dataschemas
   */
  async getCasemanagementCaseplanVersionDataschemas(params: CaseManagement_getCasemanagementCaseplanVersionDataschemasParams, options?: RequestOptions): Promise<Schemas.CaseplanDataSchemaListing> {
    return this.http.request<Schemas.CaseplanDataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId },
    });
  }

  /**
   * Get the intake settings for a Caseplan version.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseplanIntakeSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--intakesettings
   */
  async getCasemanagementCaseplanVersionIntakesettings(params: CaseManagement_getCasemanagementCaseplanVersionIntakesettingsParams, options?: RequestOptions): Promise<Schemas.IntakeSettingsListing> {
    return this.http.request<Schemas.IntakeSettingsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId },
    });
  }

  /**
   * Get a list of Stageplans.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stageplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans
   */
  async getCasemanagementCaseplanVersionStageplans(params: CaseManagement_getCasemanagementCaseplanVersionStageplansParams, options?: RequestOptions): Promise<Schemas.StageplanListing> {
    return this.http.request<Schemas.StageplanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Stageplan.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stageplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId-
   */
  async getCasemanagementCaseplanVersionStageplan(params: CaseManagement_getCasemanagementCaseplanVersionStageplanParams, options?: RequestOptions): Promise<Schemas.Stageplan> {
    return this.http.request<Schemas.Stageplan>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId, stageplanId: params.stageplanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a list of Stepplans.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stepplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans
   */
  async getCasemanagementCaseplanVersionStageplanStepplans(params: CaseManagement_getCasemanagementCaseplanVersionStageplanStepplansParams, options?: RequestOptions): Promise<Schemas.StepplanListing> {
    return this.http.request<Schemas.StepplanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId, stageplanId: params.stageplanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Stepplan.
   *
   * `GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stepplan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans--stepplanId-
   */
  async getCasemanagementCaseplanVersionStageplanStepplan(params: CaseManagement_getCasemanagementCaseplanVersionStageplanStepplanParams, options?: RequestOptions): Promise<Schemas.Stepplan> {
    return this.http.request<Schemas.Stepplan>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}",
      pathParams: { caseplanId: params.caseplanId, versionId: params.versionId, stageplanId: params.stageplanId, stepplanId: params.stepplanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Case.
   *
   * `POST /api/v2/casemanagement/cases`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:case:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases
   */
  async postCasemanagementCases(params: CaseManagement_postCasemanagementCasesParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases",
      body: params.body,
    });
  }

  /**
   * Query for Case associations by interaction.
   *
   * `POST /api/v2/casemanagement/cases/associations/query`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseAssociation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-associations-query
   */
  async postCasemanagementCasesAssociationsQuery(params: CaseManagement_postCasemanagementCasesAssociationsQueryParams, options?: RequestOptions): Promise<Schemas.CaseAssociationQueryEntityListing> {
    return this.http.request<Schemas.CaseAssociationQueryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases/associations/query",
      body: params.body,
    });
  }

  /**
   * Get a list of Cases for an External Contact.
   *
   * `GET /api/v2/casemanagement/cases/externalcontacts/{externalContactId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseExternalContact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-externalcontacts--externalContactId-
   */
  async getCasemanagementCasesExternalcontact(params: CaseManagement_getCasemanagementCasesExternalcontactParams, options?: RequestOptions): Promise<Schemas.CaseListing> {
    return this.http.request<Schemas.CaseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/externalcontacts/{externalContactId}",
      pathParams: { externalContactId: params.externalContactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Case query job.
   *
   * `POST /api/v2/casemanagement/cases/query/jobs`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:queryJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-query-jobs
   */
  async postCasemanagementCasesQueryJobs(params: CaseManagement_postCasemanagementCasesQueryJobsParams, options?: RequestOptions): Promise<Schemas.CaseQueryJobResponse> {
    return this.http.request<Schemas.CaseQueryJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases/query/jobs",
      body: params.body,
    });
  }

  /**
   * Get a case query job by id
   *
   * `GET /api/v2/casemanagement/cases/query/jobs/{jobId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ALL): caseManagement:queryJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId-
   */
  async getCasemanagementCasesQueryJob(params: CaseManagement_getCasemanagementCasesQueryJobParams, options?: RequestOptions): Promise<Schemas.CaseQueryJobResponse> {
    return this.http.request<Schemas.CaseQueryJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/query/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get results for a case query job
   *
   * `GET /api/v2/casemanagement/cases/query/jobs/{jobId}/results`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ALL): caseManagement:queryJobResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId--results
   */
  async getCasemanagementCasesQueryJobResults(params: CaseManagement_getCasemanagementCasesQueryJobResultsParams, options?: RequestOptions): Promise<Schemas.CaseQueryJobResultsResponse> {
    return this.http.request<Schemas.CaseQueryJobResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/query/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a Case by reference.
   *
   * `GET /api/v2/casemanagement/cases/references/{referenceId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseReference:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-references--referenceId-
   */
  async getCasemanagementCasesReference(params: CaseManagement_getCasemanagementCasesReferenceParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/references/{referenceId}",
      pathParams: { referenceId: params.referenceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Case.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:case:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId-
   */
  async getCasemanagementCase(params: CaseManagement_getCasemanagementCaseParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}",
      pathParams: { caseId: params.caseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Delete a Case.
   *
   * `DELETE /api/v2/casemanagement/cases/{caseId}`
   * OAuth Scopes: case-management
   * Permissions (ALL): caseManagement:case:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId-
   */
  async deleteCasemanagementCase(params: CaseManagement_deleteCasemanagementCaseParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/casemanagement/cases/{caseId}",
      pathParams: { caseId: params.caseId },
    });
  }

  /**
   * Get a list of Case associations for the Case.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/associations`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseAssociation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations
   */
  async getCasemanagementCaseAssociations(params: CaseManagement_getCasemanagementCaseAssociationsParams, options?: RequestOptions): Promise<Schemas.CaseAssociationListing> {
    return this.http.request<Schemas.CaseAssociationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/associations",
      pathParams: { caseId: params.caseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Case association.
   *
   * `POST /api/v2/casemanagement/cases/{caseId}/associations`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseAssociation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--associations
   */
  async postCasemanagementCaseAssociations(params: CaseManagement_postCasemanagementCaseAssociationsParams, options?: RequestOptions): Promise<Schemas.CaseAssociation> {
    return this.http.request<Schemas.CaseAssociation>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases/{caseId}/associations",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Get a Case Association.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/associations/{associationId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:caseAssociation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations--associationId-
   */
  async getCasemanagementCaseAssociation(params: CaseManagement_getCasemanagementCaseAssociationParams, options?: RequestOptions): Promise<Schemas.CaseAssociation> {
    return this.http.request<Schemas.CaseAssociation>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/associations/{associationId}",
      pathParams: { caseId: params.caseId, associationId: params.associationId },
    });
  }

  /**
   * Get comments for a Case.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/comments`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:comment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments
   */
  async getCasemanagementCaseComments(params: CaseManagement_getCasemanagementCaseCommentsParams, options?: RequestOptions): Promise<Schemas.CommentListing> {
    return this.http.request<Schemas.CommentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/comments",
      pathParams: { caseId: params.caseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a comment to a Case.
   *
   * `POST /api/v2/casemanagement/cases/{caseId}/comments`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:comment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--comments
   */
  async postCasemanagementCaseComments(params: CaseManagement_postCasemanagementCaseCommentsParams, options?: RequestOptions): Promise<Schemas.Comment> {
    return this.http.request<Schemas.Comment>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases/{caseId}/comments",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Delete my Comment.
   *
   * `DELETE /api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:commentSelf:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId--comments-me--commentId-
   */
  async deleteCasemanagementCaseCommentsMeCommentId(params: CaseManagement_deleteCasemanagementCaseCommentsMeCommentIdParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}",
      pathParams: { caseId: params.caseId, commentId: params.commentId },
    });
  }

  /**
   * Get a Comment.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/comments/{commentId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:comment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments--commentId-
   */
  async getCasemanagementCaseComment(params: CaseManagement_getCasemanagementCaseCommentParams, options?: RequestOptions): Promise<Schemas.Comment> {
    return this.http.request<Schemas.Comment>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/comments/{commentId}",
      pathParams: { caseId: params.caseId, commentId: params.commentId },
    });
  }

  /**
   * Update the due date of a Case.
   *
   * `PATCH /api/v2/casemanagement/cases/{caseId}/datedue`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseDateDue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--datedue
   */
  async patchCasemanagementCaseDatedue(params: CaseManagement_patchCasemanagementCaseDatedueParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/cases/{caseId}/datedue",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Update the ownerId of a Case
   *
   * `PATCH /api/v2/casemanagement/cases/{caseId}/owner`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseOwner:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--owner
   */
  async patchCasemanagementCaseOwner(params: CaseManagement_patchCasemanagementCaseOwnerParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/cases/{caseId}/owner",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Update priority of a Case.
   *
   * `PATCH /api/v2/casemanagement/cases/{caseId}/priority`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:casePriority:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--priority
   */
  async patchCasemanagementCasePriority(params: CaseManagement_patchCasemanagementCasePriorityParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/cases/{caseId}/priority",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Get a list of Stages.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/stages`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stage:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages
   */
  async getCasemanagementCaseStages(params: CaseManagement_getCasemanagementCaseStagesParams, options?: RequestOptions): Promise<Schemas.StageListing> {
    return this.http.request<Schemas.StageListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/stages",
      pathParams: { caseId: params.caseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Stage.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:stage:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId-
   */
  async getCasemanagementCaseStage(params: CaseManagement_getCasemanagementCaseStageParams, options?: RequestOptions): Promise<Schemas.Stage> {
    return this.http.request<Schemas.Stage>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/stages/{stageId}",
      pathParams: { caseId: params.caseId, stageId: params.stageId },
    });
  }

  /**
   * Get a list of Steps.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:step:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps
   */
  async getCasemanagementCaseStageSteps(params: CaseManagement_getCasemanagementCaseStageStepsParams, options?: RequestOptions): Promise<Schemas.StepListing> {
    return this.http.request<Schemas.StepListing>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps",
      pathParams: { caseId: params.caseId, stageId: params.stageId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Step.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:step:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps--stepId-
   */
  async getCasemanagementCaseStageStep(params: CaseManagement_getCasemanagementCaseStageStepParams, options?: RequestOptions): Promise<Schemas.Step> {
    return this.http.request<Schemas.Step>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}",
      pathParams: { caseId: params.caseId, stageId: params.stageId, stepId: params.stepId },
    });
  }

  /**
   * Update summary of a Case.
   *
   * `PATCH /api/v2/casemanagement/cases/{caseId}/summary`
   * OAuth Scopes: case-management
   * Permissions (ANY): caseManagement:caseSummary:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--summary
   */
  async patchCasemanagementCaseSummary(params: CaseManagement_patchCasemanagementCaseSummaryParams, options?: RequestOptions): Promise<Schemas.Case> {
    return this.http.request<Schemas.Case>({
      ...options,
      method: "PATCH",
      path: "/api/v2/casemanagement/cases/{caseId}/summary",
      pathParams: { caseId: params.caseId },
      body: params.body,
    });
  }

  /**
   * Create a Terminate Job for a Case.
   *
   * `POST /api/v2/casemanagement/cases/{caseId}/terminate/jobs`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:terminateJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--terminate-jobs
   */
  async postCasemanagementCaseTerminateJobs(params: CaseManagement_postCasemanagementCaseTerminateJobsParams, options?: RequestOptions): Promise<Schemas.TerminateJob> {
    return this.http.request<Schemas.TerminateJob>({
      ...options,
      method: "POST",
      path: "/api/v2/casemanagement/cases/{caseId}/terminate/jobs",
      pathParams: { caseId: params.caseId },
    });
  }

  /**
   * Get a Terminate Job for a Case.
   *
   * `GET /api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}`
   * OAuth Scopes: case-management, case-management:readonly
   * Permissions (ANY): caseManagement:terminateJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--terminate-jobs--jobId-
   */
  async getCasemanagementCaseTerminateJob(params: CaseManagement_getCasemanagementCaseTerminateJobParams, options?: RequestOptions): Promise<Schemas.TerminateJob> {
    return this.http.request<Schemas.TerminateJob>({
      ...options,
      method: "GET",
      path: "/api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}",
      pathParams: { caseId: params.caseId, jobId: params.jobId },
    });
  }

}
