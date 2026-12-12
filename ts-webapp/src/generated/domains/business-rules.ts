/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Business Rules (business-rules)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface BusinessRules_getBusinessrulesDecisiontablesParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** One or more comma separated divisions to filters decision tables by. If nothing is provided, the decision tables associated with the list of divisions that the user has access to will be returned. */
    divisionIds?: string[];
    /** Search for decision tables with a name that contains the given search string. Search is case insensitive and will match any table that contains this string in any part of the name. */
    name?: string;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontablesParams {
  /** Decision Table */
  body: Schemas.CreateDecisionTableRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontablesSearchParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** Search for decision tables that use the schema with this ID. Cannot be combined with name search. Search results will not be paginated if used. */
    schemaId?: string;
    /** Search for decision tables with a name that contains the given search string. Search is case insensitive and will match any table that contains this string in any part of the name. Cannot be combined with schema search. Search results will not be paginated if used. */
    name?: string;
    /** Filters results to only decision tables that have at least one version in Published status */
    withPublishedVersion?: boolean;
    /** Fields to expand in response */
    expand?: ("ExecutionInputSchema" | "ExecutionOutputSchema")[];
    /** Decision table IDs to search for */
    ids?: string[];
  };
}

export interface BusinessRules_getBusinessrulesDecisiontableParams {
  /** Table ID */
  tableId: string;
}

export interface BusinessRules_patchBusinessrulesDecisiontableParams {
  /** Table ID */
  tableId: string;
  /** Decision Table */
  body: Schemas.UpdateDecisionTableRequest;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableParams {
  /** Table ID */
  tableId: string;
  query?: {
    /** Force delete decision table (under certain conditions) */
    forceDelete?: boolean;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontableExecuteParams {
  /** Table ID */
  tableId: string;
  /** Decision Table */
  body: Schemas.DecisionTableExecutionRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontableExportsParams {
  /** Table ID */
  tableId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontableExportsParams {
  /** Table ID */
  tableId: string;
  /** Export job request */
  body: Schemas.DecisionTableExportJobRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontableExportParams {
  /** Table ID */
  tableId: string;
  /** Export Job ID */
  exportJobId: string;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableExportParams {
  /** Table ID */
  tableId: string;
  /** Export Job ID */
  exportJobId: string;
}

export interface BusinessRules_getBusinessrulesDecisiontableImportsParams {
  /** Table ID */
  tableId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontableImportsParams {
  /** Table ID */
  tableId: string;
  /** Import job create request */
  body: Schemas.CreateDecisionTableImportJobRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontableImportParams {
  /** Table ID */
  tableId: string;
  /** Import job ID */
  importJobId: string;
}

export interface BusinessRules_patchBusinessrulesDecisiontableImportParams {
  /** Table ID */
  tableId: string;
  /** Import job ID */
  importJobId: string;
  /** Import job update request */
  body: Schemas.UpdateDecisionTableImportJobRequest;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableImportParams {
  /** Table ID */
  tableId: string;
  /** Import job ID */
  importJobId: string;
}

export interface BusinessRules_getBusinessrulesDecisiontableVersionsParams {
  /** Table ID */
  tableId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** Filter by version status. Repeatable. */
    status?: ("Draft" | "Published" | "Error" | "Preparing" | "Superseded")[];
    /** When true, returns only versions that have snapshot metadata. */
    hasSnapshot?: boolean;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionsParams {
  /** Table ID */
  tableId: string;
  /** Decision Table Version */
  body?: Schemas.CreateDecisionTableVersionRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontableVersionParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
}

export interface BusinessRules_patchBusinessrulesDecisiontableVersionParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Decision Table */
  body: Schemas.UpdateDecisionTableVersionRequest;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableVersionParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionCopyParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Decision Table */
  body: Schemas.CopyDecisionTableRequest;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionExecuteParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Decision Table */
  body: Schemas.DecisionTableExecutionRequest;
}

export interface BusinessRules_putBusinessrulesDecisiontableVersionPublishParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRollbackParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Rollback request */
  body?: Schemas.RollbackDecisionTableVersionRequest;
}

export interface BusinessRules_getBusinessrulesDecisiontableVersionRowsParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  query?: {
    /** Page number of the entities to return. Defaults to 1. */
    pageNumber?: string;
    /** Number of entities to return. Maximum of 100. Defaults to 25. */
    pageSize?: string;
  };
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRowsParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Create decision table row request */
  body: Schemas.CreateDecisionTableRowRequest;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkAddParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Bulk add decision table rows request */
  body: Schemas.BulkAddDecisionTableRowsRequest;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkRemoveParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  body: Schemas.BulkDeleteDecisionTableRowsRequest;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkUpdateParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Bulk update decision table rows request */
  body: Schemas.BulkUpdateDecisionTableRowsRequest;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionRowsSearchParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Search decision table rows request */
  body: Schemas.SearchDecisionTableRowsRequest;
  query?: {
    /** Page number of the entities to return. Defaults to 1. */
    pageNumber?: string;
    /** Number of entities to return. Maximum of 100. Defaults to 25. */
    pageSize?: string;
  };
}

export interface BusinessRules_getBusinessrulesDecisiontableVersionRowParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Row ID */
  rowId: string;
}

export interface BusinessRules_putBusinessrulesDecisiontableVersionRowParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Row ID */
  rowId: string;
  /** Full update decision table row request */
  body: Schemas.PutDecisionTableRowRequest;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableVersionRowParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Row ID */
  rowId: string;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionSnapshotParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
  /** Snapshot request */
  body: Schemas.CreateDecisionTableSnapshotRequest;
}

export interface BusinessRules_deleteBusinessrulesDecisiontableVersionSnapshotParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
}

export interface BusinessRules_postBusinessrulesDecisiontableVersionSyncParams {
  /** Table ID */
  tableId: string;
  /** Table Version */
  tableVersion: number;
}

export interface BusinessRules_postBusinessrulesSchemasParams {
  /** Business Rules Schema Create Request */
  body: Schemas.BusinessRulesSchemaCreateRequest;
}

export interface BusinessRules_getBusinessrulesSchemasCoretypeParams {
  /** The core type's name */
  coreTypeName: string;
}

export interface BusinessRules_getBusinessrulesSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface BusinessRules_putBusinessrulesSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Business Rules Schema Update Request */
  body: Schemas.BusinessRulesSchemaUpdateRequest;
}

export interface BusinessRules_deleteBusinessrulesSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface BusinessRules_getBusinessrulesSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of items per page (must be between 1 and 100) */
    pageSize?: string;
  };
}

export interface BusinessRules_getBusinessrulesSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version number */
  schemaVersion: string;
}

/**
 * Business Rules API (46 operations).
 * Business Rules
 */
export class BusinessRulesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of decision tables.
   *
   * `GET /api/v2/businessrules/decisiontables`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables
   */
  async getBusinessrulesDecisiontables(params: BusinessRules_getBusinessrulesDecisiontablesParams = {}, options?: RequestOptions): Promise<Schemas.DecisionTableListing> {
    return this.http.request<Schemas.DecisionTableListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a decision table
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `POST /api/v2/businessrules/decisiontables`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:add, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables
   */
  async postBusinessrulesDecisiontables(params: BusinessRules_postBusinessrulesDecisiontablesParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables",
      body: params.body,
    });
  }

  /**
   * Search for decision tables.
   *
   * `GET /api/v2/businessrules/decisiontables/search`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTable:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables-search
   */
  async getBusinessrulesDecisiontablesSearch(params: BusinessRules_getBusinessrulesDecisiontablesSearchParams = {}, options?: RequestOptions): Promise<Schemas.DecisionTableListing> {
    return this.http.request<Schemas.DecisionTableListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a decision table
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId-
   */
  async getBusinessrulesDecisiontable(params: BusinessRules_getBusinessrulesDecisiontableParams, options?: RequestOptions): Promise<Schemas.DecisionTable> {
    return this.http.request<Schemas.DecisionTable>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}",
      pathParams: { tableId: params.tableId },
    });
  }

  /**
   * Update a decision table
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `PATCH /api/v2/businessrules/decisiontables/{tableId}`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:edit, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId-
   */
  async patchBusinessrulesDecisiontable(params: BusinessRules_patchBusinessrulesDecisiontableParams, options?: RequestOptions): Promise<Schemas.DecisionTable> {
    return this.http.request<Schemas.DecisionTable>({
      ...options,
      method: "PATCH",
      path: "/api/v2/businessrules/decisiontables/{tableId}",
      pathParams: { tableId: params.tableId },
      body: params.body,
    });
  }

  /**
   * Delete a decision table
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId-
   */
  async deleteBusinessrulesDecisiontable(params: BusinessRules_deleteBusinessrulesDecisiontableParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}",
      pathParams: { tableId: params.tableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Execute a published decision table
   *
   * Example request payload: {"inputs":{"schemaPropertykey1":"inputValue1","schemaPropertykey2":"inputValue2"}}
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/execute`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--execute
   */
  async postBusinessrulesDecisiontableExecute(params: BusinessRules_postBusinessrulesDecisiontableExecuteParams, options?: RequestOptions): Promise<Schemas.DecisionTableExecutionResponse> {
    return this.http.request<Schemas.DecisionTableExecutionResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/execute",
      pathParams: { tableId: params.tableId },
      body: params.body,
    });
  }

  /**
   * List export jobs for a decision table
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/exports`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableExportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports
   */
  async getBusinessrulesDecisiontableExports(params: BusinessRules_getBusinessrulesDecisiontableExportsParams, options?: RequestOptions): Promise<Schemas.DecisionTableExportJobListing> {
    return this.http.request<Schemas.DecisionTableExportJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/exports",
      pathParams: { tableId: params.tableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an export job for a decision table version
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/exports`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableExportJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--exports
   */
  async postBusinessrulesDecisiontableExports(params: BusinessRules_postBusinessrulesDecisiontableExportsParams, options?: RequestOptions): Promise<Schemas.DecisionTableExportJob> {
    return this.http.request<Schemas.DecisionTableExportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/exports",
      pathParams: { tableId: params.tableId },
      body: params.body,
    });
  }

  /**
   * Get an export job for a decision table
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableExportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
   */
  async getBusinessrulesDecisiontableExport(params: BusinessRules_getBusinessrulesDecisiontableExportParams, options?: RequestOptions): Promise<Schemas.DecisionTableExportJob> {
    return this.http.request<Schemas.DecisionTableExportJob>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}",
      pathParams: { tableId: params.tableId, exportJobId: params.exportJobId },
    });
  }

  /**
   * Delete an export job for a decision table
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTableExportJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
   */
  async deleteBusinessrulesDecisiontableExport(params: BusinessRules_deleteBusinessrulesDecisiontableExportParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}",
      pathParams: { tableId: params.tableId, exportJobId: params.exportJobId },
    });
  }

  /**
   * List decision table row import jobs
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/imports`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableImportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports
   */
  async getBusinessrulesDecisiontableImports(params: BusinessRules_getBusinessrulesDecisiontableImportsParams, options?: RequestOptions): Promise<Schemas.DecisionTableImportJobListing> {
    return this.http.request<Schemas.DecisionTableImportJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/imports",
      pathParams: { tableId: params.tableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a decision table row import job
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/imports`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableImportJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--imports
   */
  async postBusinessrulesDecisiontableImports(params: BusinessRules_postBusinessrulesDecisiontableImportsParams, options?: RequestOptions): Promise<Schemas.DecisionTableImportJob> {
    return this.http.request<Schemas.DecisionTableImportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/imports",
      pathParams: { tableId: params.tableId },
      body: params.body,
    });
  }

  /**
   * Get decision table row import job
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableImportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
   */
  async getBusinessrulesDecisiontableImport(params: BusinessRules_getBusinessrulesDecisiontableImportParams, options?: RequestOptions): Promise<Schemas.DecisionTableImportJob> {
    return this.http.request<Schemas.DecisionTableImportJob>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}",
      pathParams: { tableId: params.tableId, importJobId: params.importJobId },
    });
  }

  /**
   * Update decision table row import job
   *
   * Cancels an in-progress import job by supplying a status of Cancelled. Cancellation is idempotent: cancelling a job that is already Cancelled returns 200 with the cancelled job. Cancelling a job that is still Uploading or Processing returns 200. A job that has already finished (Complete or Failed) can no longer be cancelled.
   *
   * `PATCH /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTableImportJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
   */
  async patchBusinessrulesDecisiontableImport(params: BusinessRules_patchBusinessrulesDecisiontableImportParams, options?: RequestOptions): Promise<Schemas.DecisionTableImportJob> {
    return this.http.request<Schemas.DecisionTableImportJob>({
      ...options,
      method: "PATCH",
      path: "/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}",
      pathParams: { tableId: params.tableId, importJobId: params.importJobId },
      body: params.body,
    });
  }

  /**
   * Delete decision table row import job
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTableImportJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
   */
  async deleteBusinessrulesDecisiontableImport(params: BusinessRules_deleteBusinessrulesDecisiontableImportParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}",
      pathParams: { tableId: params.tableId, importJobId: params.importJobId },
    });
  }

  /**
   * Get a list of decision table versions
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/versions`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions
   */
  async getBusinessrulesDecisiontableVersions(params: BusinessRules_getBusinessrulesDecisiontableVersionsParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersionListing> {
    return this.http.request<Schemas.DecisionTableVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions",
      pathParams: { tableId: params.tableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { status: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new decision table version. When sourceVersion is not provided, the draft is created from the published version.
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions
   */
  async postBusinessrulesDecisiontableVersions(params: BusinessRules_postBusinessrulesDecisiontableVersionsParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions",
      pathParams: { tableId: params.tableId },
      body: params.body,
    });
  }

  /**
   * Get a decision table version
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
   */
  async getBusinessrulesDecisiontableVersion(params: BusinessRules_getBusinessrulesDecisiontableVersionParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
    });
  }

  /**
   * Update a decision table version
   *
   * `PATCH /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
   */
  async patchBusinessrulesDecisiontableVersion(params: BusinessRules_patchBusinessrulesDecisiontableVersionParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "PATCH",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Delete a decision table version
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
   */
  async deleteBusinessrulesDecisiontableVersion(params: BusinessRules_deleteBusinessrulesDecisiontableVersionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
    });
  }

  /**
   * Copy a decision table version
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:copy
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--copy
   */
  async postBusinessrulesDecisiontableVersionCopy(params: BusinessRules_postBusinessrulesDecisiontableVersionCopyParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Execute a decision table version
   *
   * Example request payload: {"inputs":{"schemaPropertykey1":"inputValue1","schemaPropertykey2":"inputValue2"}}
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--execute
   */
  async postBusinessrulesDecisiontableVersionExecute(params: BusinessRules_postBusinessrulesDecisiontableVersionExecuteParams, options?: RequestOptions): Promise<Schemas.DecisionTableExecutionResponse> {
    return this.http.request<Schemas.DecisionTableExecutionResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Publish a decision table version
   *
   * `PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--publish
   */
  async putBusinessrulesDecisiontableVersionPublish(params: BusinessRules_putBusinessrulesDecisiontableVersionPublishParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "PUT",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
    });
  }

  /**
   * Re-publish a superseded decision table version as the current published version
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:rollback
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rollback
   */
  async postBusinessrulesDecisiontableVersionRollback(params: BusinessRules_postBusinessrulesDecisiontableVersionRollbackParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Get a list of decision table rows.
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
   */
  async getBusinessrulesDecisiontableVersionRows(params: BusinessRules_getBusinessrulesDecisiontableVersionRowsParams, options?: RequestOptions): Promise<Schemas.DecisionTableRowListing> {
    return this.http.request<Schemas.DecisionTableRowListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a decision table row
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
   */
  async postBusinessrulesDecisiontableVersionRows(params: BusinessRules_postBusinessrulesDecisiontableVersionRowsParams, options?: RequestOptions): Promise<Schemas.DecisionTableRow> {
    return this.http.request<Schemas.DecisionTableRow>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Bulk add decision table rows
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-add
   */
  async postBusinessrulesDecisiontableVersionRowsBulkAdd(params: BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkAddParams, options?: RequestOptions): Promise<Schemas.BulkAddDecisionTableRowsResponse> {
    return this.http.request<Schemas.BulkAddDecisionTableRowsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Bulk delete decision table rows
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-remove
   */
  async postBusinessrulesDecisiontableVersionRowsBulkRemove(params: BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Bulk update decision table rows
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-update
   */
  async postBusinessrulesDecisiontableVersionRowsBulkUpdate(params: BusinessRules_postBusinessrulesDecisiontableVersionRowsBulkUpdateParams, options?: RequestOptions): Promise<Schemas.BulkUpdateDecisionTableRowsResponse> {
    return this.http.request<Schemas.BulkUpdateDecisionTableRowsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Search for decision table rows
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableRow:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-search
   */
  async postBusinessrulesDecisiontableVersionRowsSearch(params: BusinessRules_postBusinessrulesDecisiontableVersionRowsSearchParams, options?: RequestOptions): Promise<Schemas.DecisionTableRowListing> {
    return this.http.request<Schemas.DecisionTableRowListing>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a decision table row
   *
   * `GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:decisionTableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
   */
  async getBusinessrulesDecisiontableVersionRow(params: BusinessRules_getBusinessrulesDecisiontableVersionRowParams, options?: RequestOptions): Promise<Schemas.DecisionTableRow> {
    return this.http.request<Schemas.DecisionTableRow>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion, rowId: params.rowId },
    });
  }

  /**
   * Full update a decision table row
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
   */
  async putBusinessrulesDecisiontableVersionRow(params: BusinessRules_putBusinessrulesDecisiontableVersionRowParams, options?: RequestOptions): Promise<Schemas.DecisionTableRow> {
    return this.http.request<Schemas.DecisionTableRow>({
      ...options,
      method: "PUT",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion, rowId: params.rowId },
      body: params.body,
    });
  }

  /**
   * Delete a decision table row
   *
   * Required permissions depend on table content: if the table or row contains queue references, routing:queue:view is required in each queue's division. Future platform objects will require their associated permissions in the relevant divisions when the table or row contains references to them.
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}`
   * OAuth Scopes: business-rules
   * Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
   */
  async deleteBusinessrulesDecisiontableVersionRow(params: BusinessRules_deleteBusinessrulesDecisiontableVersionRowParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion, rowId: params.rowId },
    });
  }

  /**
   * Creates a decision table version snapshot
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTableSnapshot:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
   */
  async postBusinessrulesDecisiontableVersionSnapshot(params: BusinessRules_postBusinessrulesDecisiontableVersionSnapshotParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
      body: params.body,
    });
  }

  /**
   * Deletes a decision table version snapshot
   *
   * `DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTableSnapshot:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
   */
  async deleteBusinessrulesDecisiontableVersionSnapshot(params: BusinessRules_deleteBusinessrulesDecisiontableVersionSnapshotParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
    });
  }

  /**
   * Update the Business Rules Schema to the latest version for a given decision table version
   *
   * `POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:decisionTable:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--sync
   */
  async postBusinessrulesDecisiontableVersionSync(params: BusinessRules_postBusinessrulesDecisiontableVersionSyncParams, options?: RequestOptions): Promise<Schemas.DecisionTableVersion> {
    return this.http.request<Schemas.DecisionTableVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync",
      pathParams: { tableId: params.tableId, tableVersion: params.tableVersion },
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/businessrules/schemas`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas
   */
  async getBusinessrulesSchemas(options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchemaListing> {
    return this.http.request<Schemas.BusinessRulesDataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/businessrules/schemas`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:businessRulesSchema:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-schemas
   */
  async postBusinessrulesSchemas(params: BusinessRules_postBusinessrulesSchemasParams, options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchema> {
    return this.http.request<Schemas.BusinessRulesDataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/businessrules/schemas",
      body: params.body,
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/businessrules/schemas/coretypes`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes
   */
  async getBusinessrulesSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas/coretypes",
    });
  }

  /**
   * Get a specific named core type.
   *
   * `GET /api/v2/businessrules/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes--coreTypeName-
   */
  async getBusinessrulesSchemasCoretype(params: BusinessRules_getBusinessrulesSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/businessrules/schemas/{schemaId}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId-
   */
  async getBusinessrulesSchema(params: BusinessRules_getBusinessrulesSchemaParams, options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchema> {
    return this.http.request<Schemas.BusinessRulesDataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/businessrules/schemas/{schemaId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:businessRulesSchema:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-schemas--schemaId-
   */
  async putBusinessrulesSchema(params: BusinessRules_putBusinessrulesSchemaParams, options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchema> {
    return this.http.request<Schemas.BusinessRulesDataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/businessrules/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Delete a schema
   *
   * `DELETE /api/v2/businessrules/schemas/{schemaId}`
   * OAuth Scopes: business-rules
   * Permissions (ANY): businessrules:businessRulesSchema:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-schemas--schemaId-
   */
  async deleteBusinessrulesSchema(params: BusinessRules_deleteBusinessrulesSchemaParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/businessrules/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * List schema versions
   *
   * `GET /api/v2/businessrules/schemas/{schemaId}/versions`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions
   */
  async getBusinessrulesSchemaVersions(params: BusinessRules_getBusinessrulesSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchemaListing> {
    return this.http.request<Schemas.BusinessRulesDataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a schema version
   *
   * `GET /api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}`
   * OAuth Scopes: business-rules, business-rules:readonly
   * Permissions (ANY): businessrules:businessRulesSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions--schemaVersion-
   */
  async getBusinessrulesSchemaVersion(params: BusinessRules_getBusinessrulesSchemaVersionParams, options?: RequestOptions): Promise<Schemas.BusinessRulesDataSchema> {
    return this.http.request<Schemas.BusinessRulesDataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}",
      pathParams: { schemaId: params.schemaId, schemaVersion: params.schemaVersion },
    });
  }

}
