/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Task Management (task-management)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface TaskManagement_postTaskmanagementWorkbinsParams {
  /** Workbin */
  body: Schemas.WorkbinCreate;
}

export interface TaskManagement_postTaskmanagementWorkbinsQueryParams {
  /** QueryPostRequest */
  body: Schemas.WorkbinQueryRequest;
}

export interface TaskManagement_getTaskmanagementWorkbinParams {
  /** Workbin ID */
  workbinId: string;
}

export interface TaskManagement_patchTaskmanagementWorkbinParams {
  /** Workbin ID */
  workbinId: string;
  /** Json with attributes and their new values: {"description":"new description", "name":"new name"}. */
  body: Schemas.WorkbinUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorkbinParams {
  /** Workbin ID */
  workbinId: string;
}

export interface TaskManagement_getTaskmanagementWorkbinHistoryParams {
  /** Workbin ID */
  workbinId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_getTaskmanagementWorkbinVersionsParams {
  /** Workbin ID */
  workbinId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_getTaskmanagementWorkbinVersionParams {
  /** Workbin ID */
  workbinId: string;
  /** Workbin version */
  entityVersion: number;
}

export interface TaskManagement_postTaskmanagementWorkitemsParams {
  /** Workitem */
  body: Schemas.WorkitemCreate;
}

export interface TaskManagement_postTaskmanagementWorkitemsBulkAddJobsParams {
  /** Bulk job definition. */
  body: Schemas.BulkJobAddRequest;
}

export interface TaskManagement_getTaskmanagementWorkitemsBulkAddJobParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_patchTaskmanagementWorkitemsBulkAddJobParams {
  /** Bulk job id */
  bulkJobId: string;
  /** Bulk add job update request */
  body: Schemas.BulkJobUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorkitemsBulkAddJobParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsBulkAddJobResultsParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsBulkJobsUsersMeParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** The bulk job action. */
    action?: "TerminateWorkitems" | "AddWorkitems";
  };
}

export interface TaskManagement_postTaskmanagementWorkitemsBulkTerminateJobsParams {
  /** Bulk job definition. */
  body: Schemas.BulkJobTerminateRequest;
}

export interface TaskManagement_getTaskmanagementWorkitemsBulkTerminateJobParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_patchTaskmanagementWorkitemsBulkTerminateJobParams {
  /** Bulk job id */
  bulkJobId: string;
  /** Bulk job update request */
  body: Schemas.BulkJobUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorkitemsBulkTerminateJobParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsBulkTerminateJobResultsParams {
  /** Bulk job id */
  bulkJobId: string;
}

export interface TaskManagement_postTaskmanagementWorkitemsQueryParams {
  /** WorkitemQueryPostRequest */
  body: Schemas.WorkitemQueryPostRequest;
}

export interface TaskManagement_postTaskmanagementWorkitemsQueryJobsParams {
  /** WorkitemQueryJobCreate */
  body: Schemas.WorkitemQueryJobCreate;
}

export interface TaskManagement_getTaskmanagementWorkitemsQueryJobParams {
  /** jobId */
  jobId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsQueryJobResultsParams {
  /** jobId */
  jobId: string;
}

export interface TaskManagement_postTaskmanagementWorkitemsSchemasParams {
  /** Schema */
  body: Schemas.DataSchema;
}

export interface TaskManagement_getTaskmanagementWorkitemsSchemasCoretypeParams {
  /** Name of the core type */
  coreTypeName: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface TaskManagement_putTaskmanagementWorkitemsSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Data Schema */
  body: Schemas.DataSchema;
}

export interface TaskManagement_deleteTaskmanagementWorkitemsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemsSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemParams {
  /** Workitem ID */
  workitemId: string;
  query?: {
    /** Which fields to expand. Comma separated if more than one. */
    expands?: ("type" | "workbin" | "status" | "queue" | "assignee")[];
  };
}

export interface TaskManagement_patchTaskmanagementWorkitemParams {
  /** Workitem ID */
  workitemId: string;
  /** Workitem */
  body: Schemas.WorkitemUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorkitemParams {
  /** Workitem ID */
  workitemId: string;
}

export interface TaskManagement_postTaskmanagementWorkitemAcdCancelParams {
  /** Workitem ID */
  workitemId: string;
}

export interface TaskManagement_patchTaskmanagementWorkitemAssignmentParams {
  /** Workitem ID */
  workitemId: string;
  /** Targeted user */
  body: Schemas.WorkitemManualAssign;
}

export interface TaskManagement_postTaskmanagementWorkitemDisconnectParams {
  /** Workitem ID */
  workitemId: string;
}

export interface TaskManagement_getTaskmanagementWorkitemHistoryParams {
  /** Workitem ID */
  workitemId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_postTaskmanagementWorkitemTerminateParams {
  /** Workitem ID */
  workitemId: string;
  /** Terminated request */
  body?: Schemas.WorkitemTerminate;
}

export interface TaskManagement_patchTaskmanagementWorkitemUsersMeWrapupsParams {
  /** The ID of the Workitem. */
  workitemId: string;
  /** Request body to add/remove the wrapup code for workitem */
  body: Schemas.WorkitemWrapupUpdate;
}

export interface TaskManagement_getTaskmanagementWorkitemUserWrapupsParams {
  /** The ID of the Workitem. */
  workitemId: string;
  /** The ID of the user */
  userId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expands?: "wrapupCode";
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 50. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_patchTaskmanagementWorkitemUserWrapupsParams {
  /** The ID of the Workitem. */
  workitemId: string;
  /** The ID of the user */
  userId: string;
  /** Request body to add/remove a wrapup code for a workitem */
  body: Schemas.WorkitemWrapupUpdate;
}

export interface TaskManagement_getTaskmanagementWorkitemVersionsParams {
  /** Workitem ID */
  workitemId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_getTaskmanagementWorkitemVersionParams {
  /** Workitem ID */
  workitemId: string;
  /** Workitem version */
  entityVersion: number;
}

export interface TaskManagement_getTaskmanagementWorkitemWrapupsParams {
  /** The ID of the Workitem. */
  workitemId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expands?: "wrapupCode";
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 50. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_postTaskmanagementWorktypesParams {
  /** Worktype */
  body: Schemas.WorktypeCreate;
}

export interface TaskManagement_postTaskmanagementWorktypesQueryParams {
  /** QueryPostRequest */
  body: Schemas.WorktypeQueryRequest;
}

export interface TaskManagement_getTaskmanagementWorktypeParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expands?: ("defaultQueue" | "defaultSkills" | "defaultLanguage" | "schema" | "flow" | "defaultScript")[];
  };
}

export interface TaskManagement_patchTaskmanagementWorktypeParams {
  /** Worktype id */
  worktypeId: string;
  /** Worktype */
  body: Schemas.WorktypeUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorktypeParams {
  /** Worktype id */
  worktypeId: string;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsDatebasedRulesParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
  };
}

export interface TaskManagement_postTaskmanagementWorktypeFlowsDatebasedRulesParams {
  /** Worktype id */
  worktypeId: string;
  /** Rule */
  body: Schemas.WorkitemDateBasedRuleCreate;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsDatebasedRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_patchTaskmanagementWorktypeFlowsDatebasedRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
  /** Rule */
  body: Schemas.WorkitemDateBasedRuleUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorktypeFlowsDatebasedRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsOnattributechangeRulesParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
  };
}

export interface TaskManagement_postTaskmanagementWorktypeFlowsOnattributechangeRulesParams {
  /** Worktype id */
  worktypeId: string;
  /** Rule */
  body: Schemas.WorkitemOnAttributeChangeRuleCreate;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsOnattributechangeRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_patchTaskmanagementWorktypeFlowsOnattributechangeRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
  /** Rule */
  body: Schemas.WorkitemOnAttributeChangeRuleUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorktypeFlowsOnattributechangeRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsOncreateRulesParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
  };
}

export interface TaskManagement_postTaskmanagementWorktypeFlowsOncreateRulesParams {
  /** Worktype id */
  worktypeId: string;
  /** Rule */
  body: Schemas.WorkitemOnCreateRuleCreate;
}

export interface TaskManagement_getTaskmanagementWorktypeFlowsOncreateRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_patchTaskmanagementWorktypeFlowsOncreateRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
  /** Rule */
  body: Schemas.WorkitemOnCreateRuleUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorktypeFlowsOncreateRuleParams {
  /** Worktype id */
  worktypeId: string;
  /** ruleId */
  ruleId: string;
}

export interface TaskManagement_getTaskmanagementWorktypeHistoryParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Comma-separated list of fields. The response will contain only versions created as a result of changes to these fields. */
    fields?: ("name" | "serviceLevelTarget" | "defaultWorkbinId" | "defaultDueDurationSeconds" | "defaultExpirationSeconds" | "defaultPriority" | "defaultLanguageId" | "defaultSkillIds" | "defaultQueueId" | "assignmentEnabled" | "defaultStatusId" | "statuses")[];
  };
}

export interface TaskManagement_getTaskmanagementWorktypeStatusesParams {
  /** Worktype id */
  worktypeId: string;
}

export interface TaskManagement_postTaskmanagementWorktypeStatusesParams {
  /** Worktype id */
  worktypeId: string;
  /** Status */
  body: Schemas.WorkitemStatusCreate;
}

export interface TaskManagement_getTaskmanagementWorktypeStatusParams {
  /** Worktype id */
  worktypeId: string;
  /** Status id */
  statusId: string;
}

export interface TaskManagement_patchTaskmanagementWorktypeStatusParams {
  /** Worktype id */
  worktypeId: string;
  /** Status id */
  statusId: string;
  /** Status */
  body: Schemas.WorkitemStatusUpdate;
}

export interface TaskManagement_deleteTaskmanagementWorktypeStatusParams {
  /** Worktype id */
  worktypeId: string;
  /** Status id */
  statusId: string;
}

export interface TaskManagement_getTaskmanagementWorktypeVersionsParams {
  /** Worktype id */
  worktypeId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface TaskManagement_getTaskmanagementWorktypeVersionParams {
  /** Worktype id */
  worktypeId: string;
  /** Worktype version */
  entityVersion: number;
}

/**
 * Task Management API (76 operations).
 * Task Management
 */
export class TaskManagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Create a workbin
   *
   * `POST /api/v2/taskmanagement/workbins`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workbin:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins
   */
  async postTaskmanagementWorkbins(params: TaskManagement_postTaskmanagementWorkbinsParams, options?: RequestOptions): Promise<Schemas.Workbin> {
    return this.http.request<Schemas.Workbin>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workbins",
      body: params.body,
    });
  }

  /**
   * Query for workbins
   *
   * `POST /api/v2/taskmanagement/workbins/query`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:workbin:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins-query
   */
  async postTaskmanagementWorkbinsQuery(params: TaskManagement_postTaskmanagementWorkbinsQueryParams, options?: RequestOptions): Promise<Schemas.WorkbinQueryEntityListing> {
    return this.http.request<Schemas.WorkbinQueryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workbins/query",
      body: params.body,
    });
  }

  /**
   * Get a workbin
   *
   * `GET /api/v2/taskmanagement/workbins/{workbinId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workbin:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId-
   */
  async getTaskmanagementWorkbin(params: TaskManagement_getTaskmanagementWorkbinParams, options?: RequestOptions): Promise<Schemas.Workbin> {
    return this.http.request<Schemas.Workbin>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workbins/{workbinId}",
      pathParams: { workbinId: params.workbinId },
    });
  }

  /**
   * Update the attributes of a workbin
   *
   * `PATCH /api/v2/taskmanagement/workbins/{workbinId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workbin:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workbins--workbinId-
   */
  async patchTaskmanagementWorkbin(params: TaskManagement_patchTaskmanagementWorkbinParams, options?: RequestOptions): Promise<Schemas.Workbin> {
    return this.http.request<Schemas.Workbin>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workbins/{workbinId}",
      pathParams: { workbinId: params.workbinId },
      body: params.body,
    });
  }

  /**
   * Delete a workbin
   *
   * `DELETE /api/v2/taskmanagement/workbins/{workbinId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workbin:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workbins--workbinId-
   */
  async deleteTaskmanagementWorkbin(params: TaskManagement_deleteTaskmanagementWorkbinParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/workbins/{workbinId}",
      pathParams: { workbinId: params.workbinId },
    });
  }

  /**
   * Get a listing of a workbin's attribute change history
   *
   * `GET /api/v2/taskmanagement/workbins/{workbinId}/history`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workbin:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--history
   */
  async getTaskmanagementWorkbinHistory(params: TaskManagement_getTaskmanagementWorkbinHistoryParams, options?: RequestOptions): Promise<Schemas.WorkbinChangeListing> {
    return this.http.request<Schemas.WorkbinChangeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workbins/{workbinId}/history",
      pathParams: { workbinId: params.workbinId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get all versions of a workbin
   *
   * `GET /api/v2/taskmanagement/workbins/{workbinId}/versions`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workbin:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions
   */
  async getTaskmanagementWorkbinVersions(params: TaskManagement_getTaskmanagementWorkbinVersionsParams, options?: RequestOptions): Promise<Schemas.WorkbinVersionListing> {
    return this.http.request<Schemas.WorkbinVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workbins/{workbinId}/versions",
      pathParams: { workbinId: params.workbinId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a version of a workbin
   *
   * `GET /api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workbin:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions--entityVersion-
   */
  async getTaskmanagementWorkbinVersion(params: TaskManagement_getTaskmanagementWorkbinVersionParams, options?: RequestOptions): Promise<Schemas.WorkbinVersion> {
    return this.http.request<Schemas.WorkbinVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}",
      pathParams: { workbinId: params.workbinId, entityVersion: params.entityVersion },
    });
  }

  /**
   * Create a workitem
   *
   * `POST /api/v2/taskmanagement/workitems`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems
   */
  async postTaskmanagementWorkitems(params: TaskManagement_postTaskmanagementWorkitemsParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems",
      body: params.body,
    });
  }

  /**
   * Create a workitem bulk add job.
   *
   * `POST /api/v2/taskmanagement/workitems/bulk/add/jobs`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:bulkAddJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-add-jobs
   */
  async postTaskmanagementWorkitemsBulkAddJobs(params: TaskManagement_postTaskmanagementWorkitemsBulkAddJobsParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/bulk/add/jobs",
      body: params.body,
    });
  }

  /**
   * Get the bulk add job associated with the job id.
   *
   * `GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:bulkAddJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
   */
  async getTaskmanagementWorkitemsBulkAddJob(params: TaskManagement_getTaskmanagementWorkitemsBulkAddJobParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Update workitem bulk add job.
   *
   * `PATCH /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:bulkAddJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
   */
  async patchTaskmanagementWorkitemsBulkAddJob(params: TaskManagement_patchTaskmanagementWorkitemsBulkAddJobParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
      body: params.body,
    });
  }

  /**
   * Delete a bulk add job
   *
   * `DELETE /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:bulkAddJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
   */
  async deleteTaskmanagementWorkitemsBulkAddJob(params: TaskManagement_deleteTaskmanagementWorkitemsBulkAddJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Get bulk add job results.
   *
   * `GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:bulkAddJobResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId--results
   */
  async getTaskmanagementWorkitemsBulkAddJobResults(params: TaskManagement_getTaskmanagementWorkitemsBulkAddJobResultsParams, options?: RequestOptions): Promise<Schemas.BulkJobAddResponse> {
    return this.http.request<Schemas.BulkJobAddResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Get bulk jobs created by the currently logged in user.
   *
   * `GET /api/v2/taskmanagement/workitems/bulk/jobs/users/me`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:bulkJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-jobs-users-me
   */
  async getTaskmanagementWorkitemsBulkJobsUsersMe(params: TaskManagement_getTaskmanagementWorkitemsBulkJobsUsersMeParams = {}, options?: RequestOptions): Promise<Schemas.BulkJobsListing> {
    return this.http.request<Schemas.BulkJobsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/bulk/jobs/users/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a workitem bulk terminate job.
   *
   * `POST /api/v2/taskmanagement/workitems/bulk/terminate/jobs`
   * OAuth Scopes: workitems
   * Permissions (ALL): workitems:bulkTerminateJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-terminate-jobs
   */
  async postTaskmanagementWorkitemsBulkTerminateJobs(params: TaskManagement_postTaskmanagementWorkitemsBulkTerminateJobsParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/bulk/terminate/jobs",
      body: params.body,
    });
  }

  /**
   * Get the bulk job associated with the job id.
   *
   * `GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:bulkTerminateJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
   */
  async getTaskmanagementWorkitemsBulkTerminateJob(params: TaskManagement_getTaskmanagementWorkitemsBulkTerminateJobParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Update workitem bulk terminate job.
   *
   * `PATCH /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}`
   * OAuth Scopes: workitems
   * Permissions (ALL): workitems:bulkTerminateJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
   */
  async patchTaskmanagementWorkitemsBulkTerminateJob(params: TaskManagement_patchTaskmanagementWorkitemsBulkTerminateJobParams, options?: RequestOptions): Promise<Schemas.BulkJob> {
    return this.http.request<Schemas.BulkJob>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
      body: params.body,
    });
  }

  /**
   * Delete a Bulk job
   *
   * `DELETE /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}`
   * OAuth Scopes: workitems
   * Permissions (ALL): workitems:bulkTerminateJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
   */
  async deleteTaskmanagementWorkitemsBulkTerminateJob(params: TaskManagement_deleteTaskmanagementWorkitemsBulkTerminateJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Get bulk terminate job results.
   *
   * `GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:bulkTerminateJobResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId--results
   */
  async getTaskmanagementWorkitemsBulkTerminateJobResults(params: TaskManagement_getTaskmanagementWorkitemsBulkTerminateJobResultsParams, options?: RequestOptions): Promise<Schemas.BulkJobTerminateResultsResponse> {
    return this.http.request<Schemas.BulkJobTerminateResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results",
      pathParams: { bulkJobId: params.bulkJobId },
    });
  }

  /**
   * Query for workitems
   *
   * This query requires at least one EQ filter on the workbinId, assigneeId, queueId or typeId attributes. A maximum of three filters are allowed.
   *
   * `POST /api/v2/taskmanagement/workitems/query`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitem:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query
   */
  async postTaskmanagementWorkitemsQuery(params: TaskManagement_postTaskmanagementWorkitemsQueryParams, options?: RequestOptions): Promise<Schemas.WorkitemPostQueryEntityListing> {
    return this.http.request<Schemas.WorkitemPostQueryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/query",
      body: params.body,
    });
  }

  /**
   * Create a workitem query job
   *
   * `POST /api/v2/taskmanagement/workitems/query/jobs`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:queryJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query-jobs
   */
  async postTaskmanagementWorkitemsQueryJobs(params: TaskManagement_postTaskmanagementWorkitemsQueryJobsParams, options?: RequestOptions): Promise<Schemas.WorkitemQueryJobResponse> {
    return this.http.request<Schemas.WorkitemQueryJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/query/jobs",
      body: params.body,
    });
  }

  /**
   * Get the workitem query job associated with the job id.
   *
   * `GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:queryJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId-
   */
  async getTaskmanagementWorkitemsQueryJob(params: TaskManagement_getTaskmanagementWorkitemsQueryJobParams, options?: RequestOptions): Promise<Schemas.WorkitemQueryJobResponse> {
    return this.http.request<Schemas.WorkitemQueryJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/query/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get results from for workitem query job
   *
   * `GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}/results`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:queryJobResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId--results
   */
  async getTaskmanagementWorkitemsQueryJobResults(params: TaskManagement_getTaskmanagementWorkitemsQueryJobResultsParams, options?: RequestOptions): Promise<Schemas.WorkitemPagedEntityListing> {
    return this.http.request<Schemas.WorkitemPagedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/query/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/taskmanagement/workitems/schemas`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas
   */
  async getTaskmanagementWorkitemsSchemas(options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/taskmanagement/workitems/schemas`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitemSchema:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-schemas
   */
  async postTaskmanagementWorkitemsSchemas(params: TaskManagement_postTaskmanagementWorkitemsSchemasParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/schemas",
      body: params.body,
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/coretypes`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes
   */
  async getTaskmanagementWorkitemsSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/coretypes",
    });
  }

  /**
   * Get a specific named core type.
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes--coreTypeName-
   */
  async getTaskmanagementWorkitemsSchemasCoretype(params: TaskManagement_getTaskmanagementWorkitemsSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/limits`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-limits
   */
  async getTaskmanagementWorkitemsSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/{schemaId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId-
   */
  async getTaskmanagementWorkitemsSchema(params: TaskManagement_getTaskmanagementWorkitemsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/taskmanagement/workitems/schemas/{schemaId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitemSchema:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-taskmanagement-workitems-schemas--schemaId-
   */
  async putTaskmanagementWorkitemsSchema(params: TaskManagement_putTaskmanagementWorkitemsSchemaParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/taskmanagement/workitems/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Delete a schema
   *
   * `DELETE /api/v2/taskmanagement/workitems/schemas/{schemaId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitemSchema:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-schemas--schemaId-
   */
  async deleteTaskmanagementWorkitemsSchema(params: TaskManagement_deleteTaskmanagementWorkitemsSchemaParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/workitems/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get all versions of a schema
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions
   */
  async getTaskmanagementWorkitemsSchemaVersions(params: TaskManagement_getTaskmanagementWorkitemsSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.DataSchemaListing> {
    return this.http.request<Schemas.DataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitemSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions--versionId-
   */
  async getTaskmanagementWorkitemsSchemaVersion(params: TaskManagement_getTaskmanagementWorkitemsSchemaVersionParams, options?: RequestOptions): Promise<Schemas.DataSchema> {
    return this.http.request<Schemas.DataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Get a workitem
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitem:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId-
   */
  async getTaskmanagementWorkitem(params: TaskManagement_getTaskmanagementWorkitemParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}",
      pathParams: { workitemId: params.workitemId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update the attributes of a workitem
   *
   * `PATCH /api/v2/taskmanagement/workitems/{workitemId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:accept, workitems:workitem:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId-
   */
  async patchTaskmanagementWorkitem(params: TaskManagement_patchTaskmanagementWorkitemParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/{workitemId}",
      pathParams: { workitemId: params.workitemId },
      body: params.body,
    });
  }

  /**
   * Delete a workitem
   *
   * `DELETE /api/v2/taskmanagement/workitems/{workitemId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems--workitemId-
   */
  async deleteTaskmanagementWorkitem(params: TaskManagement_deleteTaskmanagementWorkitemParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/workitems/{workitemId}",
      pathParams: { workitemId: params.workitemId },
    });
  }

  /**
   * Cancel the assignment process for a workitem that is currently queued for assignment through ACD.
   *
   * `POST /api/v2/taskmanagement/workitems/{workitemId}/acd/cancel`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:cancelRouting
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--acd-cancel
   */
  async postTaskmanagementWorkitemAcdCancel(params: TaskManagement_postTaskmanagementWorkitemAcdCancelParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/acd/cancel",
      pathParams: { workitemId: params.workitemId },
    });
  }

  /**
   * Attempts to manually assign a specified workitem to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.
   *
   * `PATCH /api/v2/taskmanagement/workitems/{workitemId}/assignment`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:assign, workitems:workitem:pull
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--assignment
   */
  async patchTaskmanagementWorkitemAssignment(params: TaskManagement_patchTaskmanagementWorkitemAssignmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/assignment",
      pathParams: { workitemId: params.workitemId },
      body: params.body,
    });
  }

  /**
   * Disconnect the assignee of the workitem
   *
   * `POST /api/v2/taskmanagement/workitems/{workitemId}/disconnect`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--disconnect
   */
  async postTaskmanagementWorkitemDisconnect(params: TaskManagement_postTaskmanagementWorkitemDisconnectParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/disconnect",
      pathParams: { workitemId: params.workitemId },
    });
  }

  /**
   * Get a listing of a workitem's attribute change history
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}/history`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitem:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--history
   */
  async getTaskmanagementWorkitemHistory(params: TaskManagement_getTaskmanagementWorkitemHistoryParams, options?: RequestOptions): Promise<Schemas.WorkitemChangeListing> {
    return this.http.request<Schemas.WorkitemChangeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/history",
      pathParams: { workitemId: params.workitemId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Terminate a workitem
   *
   * `POST /api/v2/taskmanagement/workitems/{workitemId}/terminate`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:workitem:terminate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--terminate
   */
  async postTaskmanagementWorkitemTerminate(params: TaskManagement_postTaskmanagementWorkitemTerminateParams, options?: RequestOptions): Promise<Schemas.Workitem> {
    return this.http.request<Schemas.Workitem>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/terminate",
      pathParams: { workitemId: params.workitemId },
      body: params.body,
    });
  }

  /**
   * Add/Remove a wrapup code for the current user in a workitem.
   *
   * `PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:wrapupSelf:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users-me-wrapups
   */
  async patchTaskmanagementWorkitemUsersMeWrapups(params: TaskManagement_patchTaskmanagementWorkitemUsersMeWrapupsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups",
      pathParams: { workitemId: params.workitemId },
      body: params.body,
    });
  }

  /**
   * Get all wrapup codes added for the given user for a workitem.
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:wrapup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
   */
  async getTaskmanagementWorkitemUserWrapups(params: TaskManagement_getTaskmanagementWorkitemUserWrapupsParams, options?: RequestOptions): Promise<Schemas.WorkitemWrapupEntityListing> {
    return this.http.request<Schemas.WorkitemWrapupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups",
      pathParams: { workitemId: params.workitemId, userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add/Remove a wrapup code for a given user in a workitem.
   *
   * `PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:wrapup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
   */
  async patchTaskmanagementWorkitemUserWrapups(params: TaskManagement_patchTaskmanagementWorkitemUserWrapupsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups",
      pathParams: { workitemId: params.workitemId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get all versions of a workitem
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}/versions`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitem:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions
   */
  async getTaskmanagementWorkitemVersions(params: TaskManagement_getTaskmanagementWorkitemVersionsParams, options?: RequestOptions): Promise<Schemas.WorkitemVersionListing> {
    return this.http.request<Schemas.WorkitemVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/versions",
      pathParams: { workitemId: params.workitemId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a version of a workitem
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:workitem:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions--entityVersion-
   */
  async getTaskmanagementWorkitemVersion(params: TaskManagement_getTaskmanagementWorkitemVersionParams, options?: RequestOptions): Promise<Schemas.WorkitemVersion> {
    return this.http.request<Schemas.WorkitemVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}",
      pathParams: { workitemId: params.workitemId, entityVersion: params.entityVersion },
    });
  }

  /**
   * Get all wrapup codes added for all users for a workitem.
   *
   * `GET /api/v2/taskmanagement/workitems/{workitemId}/wrapups`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:wrapup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--wrapups
   */
  async getTaskmanagementWorkitemWrapups(params: TaskManagement_getTaskmanagementWorkitemWrapupsParams, options?: RequestOptions): Promise<Schemas.WorkitemWrapupEntityListing> {
    return this.http.request<Schemas.WorkitemWrapupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/workitems/{workitemId}/wrapups",
      pathParams: { workitemId: params.workitemId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a worktype
   *
   * `POST /api/v2/taskmanagement/worktypes`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:worktype:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes
   */
  async postTaskmanagementWorktypes(params: TaskManagement_postTaskmanagementWorktypesParams, options?: RequestOptions): Promise<Schemas.Worktype> {
    return this.http.request<Schemas.Worktype>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes",
      body: params.body,
    });
  }

  /**
   * Query for worktypes
   *
   * Optional request field 'expands' may include 'schema' to populate the name on each worktype's schema reference.
   *
   * `POST /api/v2/taskmanagement/worktypes/query`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ALL): workitems:worktype:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes-query
   */
  async postTaskmanagementWorktypesQuery(params: TaskManagement_postTaskmanagementWorktypesQueryParams, options?: RequestOptions): Promise<Schemas.WorktypeQueryEntityListing> {
    return this.http.request<Schemas.WorktypeQueryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes/query",
      body: params.body,
    });
  }

  /**
   * Get a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:worktype:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId-
   */
  async getTaskmanagementWorktype(params: TaskManagement_getTaskmanagementWorktypeParams, options?: RequestOptions): Promise<Schemas.Worktype> {
    return this.http.request<Schemas.Worktype>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expands: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update the attributes of a worktype
   *
   * `PATCH /api/v2/taskmanagement/worktypes/{worktypeId}`
   * OAuth Scopes: workitems
   * Permissions (ALL): workitems:worktype:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId-
   */
  async patchTaskmanagementWorktype(params: TaskManagement_patchTaskmanagementWorktypeParams, options?: RequestOptions): Promise<Schemas.Worktype> {
    return this.http.request<Schemas.Worktype>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}",
      pathParams: { worktypeId: params.worktypeId },
      body: params.body,
    });
  }

  /**
   * Delete a worktype
   *
   * `DELETE /api/v2/taskmanagement/worktypes/{worktypeId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:worktype:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId-
   */
  async deleteTaskmanagementWorktype(params: TaskManagement_deleteTaskmanagementWorktypeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}",
      pathParams: { worktypeId: params.worktypeId },
    });
  }

  /**
   * Get all date based rules for a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleDateBased:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
   */
  async getTaskmanagementWorktypeFlowsDatebasedRules(params: TaskManagement_getTaskmanagementWorktypeFlowsDatebasedRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemDateBasedRuleListing> {
    return this.http.request<Schemas.WorkitemDateBasedRuleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a date based rule to a worktype
   *
   * `POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleDateBased:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
   */
  async postTaskmanagementWorktypeFlowsDatebasedRules(params: TaskManagement_postTaskmanagementWorktypeFlowsDatebasedRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemDateBasedRule> {
    return this.http.request<Schemas.WorkitemDateBasedRule>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules",
      pathParams: { worktypeId: params.worktypeId },
      body: params.body,
    });
  }

  /**
   * Get a date based rule
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleDateBased:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
   */
  async getTaskmanagementWorktypeFlowsDatebasedRule(params: TaskManagement_getTaskmanagementWorktypeFlowsDatebasedRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemDateBasedRule> {
    return this.http.request<Schemas.WorkitemDateBasedRule>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Update the attributes of a date based rule
   *
   * `PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleDateBased:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
   */
  async patchTaskmanagementWorktypeFlowsDatebasedRule(params: TaskManagement_patchTaskmanagementWorktypeFlowsDatebasedRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemDateBasedRule> {
    return this.http.request<Schemas.WorkitemDateBasedRule>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete a date based rule
   *
   * `DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleDateBased:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
   */
  async deleteTaskmanagementWorktypeFlowsDatebasedRule(params: TaskManagement_deleteTaskmanagementWorktypeFlowsDatebasedRuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Get all attribute-change rules for a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleOnAttributeChange:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
   */
  async getTaskmanagementWorktypeFlowsOnattributechangeRules(params: TaskManagement_getTaskmanagementWorktypeFlowsOnattributechangeRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemOnAttributeChangeRuleListing> {
    return this.http.request<Schemas.WorkitemOnAttributeChangeRuleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add an attribute-change rule to a worktype
   *
   * `POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnAttributeChange:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
   */
  async postTaskmanagementWorktypeFlowsOnattributechangeRules(params: TaskManagement_postTaskmanagementWorktypeFlowsOnattributechangeRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemOnAttributeChangeRule> {
    return this.http.request<Schemas.WorkitemOnAttributeChangeRule>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules",
      pathParams: { worktypeId: params.worktypeId },
      body: params.body,
    });
  }

  /**
   * Get an attribute change rule
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleOnAttributeChange:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
   */
  async getTaskmanagementWorktypeFlowsOnattributechangeRule(params: TaskManagement_getTaskmanagementWorktypeFlowsOnattributechangeRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemOnAttributeChangeRule> {
    return this.http.request<Schemas.WorkitemOnAttributeChangeRule>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Update the attributes of a rule
   *
   * `PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnAttributeChange:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
   */
  async patchTaskmanagementWorktypeFlowsOnattributechangeRule(params: TaskManagement_patchTaskmanagementWorktypeFlowsOnattributechangeRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemOnAttributeChangeRule> {
    return this.http.request<Schemas.WorkitemOnAttributeChangeRule>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete a rule
   *
   * `DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnAttributeChange:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
   */
  async deleteTaskmanagementWorktypeFlowsOnattributechangeRule(params: TaskManagement_deleteTaskmanagementWorktypeFlowsOnattributechangeRuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Get all on-create rules for a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleOnCreate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
   */
  async getTaskmanagementWorktypeFlowsOncreateRules(params: TaskManagement_getTaskmanagementWorktypeFlowsOncreateRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemOnCreateRuleListing> {
    return this.http.request<Schemas.WorkitemOnCreateRuleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add an on-create rule to a worktype
   *
   * `POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnCreate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
   */
  async postTaskmanagementWorktypeFlowsOncreateRules(params: TaskManagement_postTaskmanagementWorktypeFlowsOncreateRulesParams, options?: RequestOptions): Promise<Schemas.WorkitemOnCreateRule> {
    return this.http.request<Schemas.WorkitemOnCreateRule>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules",
      pathParams: { worktypeId: params.worktypeId },
      body: params.body,
    });
  }

  /**
   * Get an on-create rule
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:flowRuleOnCreate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
   */
  async getTaskmanagementWorktypeFlowsOncreateRule(params: TaskManagement_getTaskmanagementWorktypeFlowsOncreateRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemOnCreateRule> {
    return this.http.request<Schemas.WorkitemOnCreateRule>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Update the attributes of a rule
   *
   * `PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnCreate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
   */
  async patchTaskmanagementWorktypeFlowsOncreateRule(params: TaskManagement_patchTaskmanagementWorktypeFlowsOncreateRuleParams, options?: RequestOptions): Promise<Schemas.WorkitemOnCreateRule> {
    return this.http.request<Schemas.WorkitemOnCreateRule>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete a rule
   *
   * `DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:flowRuleOnCreate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
   */
  async deleteTaskmanagementWorktypeFlowsOncreateRule(params: TaskManagement_deleteTaskmanagementWorktypeFlowsOncreateRuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}",
      pathParams: { worktypeId: params.worktypeId, ruleId: params.ruleId },
    });
  }

  /**
   * Get a listing of a worktype's attribute change history
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/history`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:worktype:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--history
   */
  async getTaskmanagementWorktypeHistory(params: TaskManagement_getTaskmanagementWorktypeHistoryParams, options?: RequestOptions): Promise<Schemas.WorktypeChangeListing> {
    return this.http.request<Schemas.WorktypeChangeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/history",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { fields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get list of statuses for this worktype.
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:status:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses
   */
  async getTaskmanagementWorktypeStatuses(params: TaskManagement_getTaskmanagementWorktypeStatusesParams, options?: RequestOptions): Promise<Schemas.WorkitemStatusListing> {
    return this.http.request<Schemas.WorkitemStatusListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/statuses",
      pathParams: { worktypeId: params.worktypeId },
    });
  }

  /**
   * Add a status to a worktype
   *
   * `POST /api/v2/taskmanagement/worktypes/{worktypeId}/statuses`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:status:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--statuses
   */
  async postTaskmanagementWorktypeStatuses(params: TaskManagement_postTaskmanagementWorktypeStatusesParams, options?: RequestOptions): Promise<Schemas.WorkitemStatus | Schemas.Worktype> {
    return this.http.request<Schemas.WorkitemStatus | Schemas.Worktype>({
      ...options,
      method: "POST",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/statuses",
      pathParams: { worktypeId: params.worktypeId },
      body: params.body,
    });
  }

  /**
   * Get a status
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:status:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
   */
  async getTaskmanagementWorktypeStatus(params: TaskManagement_getTaskmanagementWorktypeStatusParams, options?: RequestOptions): Promise<Schemas.WorkitemStatus> {
    return this.http.request<Schemas.WorkitemStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}",
      pathParams: { worktypeId: params.worktypeId, statusId: params.statusId },
    });
  }

  /**
   * Update the attributes of a status
   *
   * `PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:status:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
   */
  async patchTaskmanagementWorktypeStatus(params: TaskManagement_patchTaskmanagementWorktypeStatusParams, options?: RequestOptions): Promise<Schemas.WorkitemStatus> {
    return this.http.request<Schemas.WorkitemStatus>({
      ...options,
      method: "PATCH",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}",
      pathParams: { worktypeId: params.worktypeId, statusId: params.statusId },
      body: params.body,
    });
  }

  /**
   * Delete a status
   *
   * `DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}`
   * OAuth Scopes: workitems
   * Permissions (ANY): workitems:status:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
   */
  async deleteTaskmanagementWorktypeStatus(params: TaskManagement_deleteTaskmanagementWorktypeStatusParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}",
      pathParams: { worktypeId: params.worktypeId, statusId: params.statusId },
    });
  }

  /**
   * Get all versions of a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:worktype:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions
   */
  async getTaskmanagementWorktypeVersions(params: TaskManagement_getTaskmanagementWorktypeVersionsParams, options?: RequestOptions): Promise<Schemas.WorktypeVersionListing> {
    return this.http.request<Schemas.WorktypeVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/versions",
      pathParams: { worktypeId: params.worktypeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a version of a worktype
   *
   * `GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}`
   * OAuth Scopes: workitems, workitems:readonly
   * Permissions (ANY): workitems:worktype:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions--entityVersion-
   */
  async getTaskmanagementWorktypeVersion(params: TaskManagement_getTaskmanagementWorktypeVersionParams, options?: RequestOptions): Promise<Schemas.WorktypeVersion> {
    return this.http.request<Schemas.WorktypeVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}",
      pathParams: { worktypeId: params.worktypeId, entityVersion: params.entityVersion },
    });
  }

}
