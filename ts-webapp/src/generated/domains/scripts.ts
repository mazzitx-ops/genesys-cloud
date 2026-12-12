/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Scripts (scripts)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Scripts_getScriptsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand */
    expand?: string;
    /** Name filter */
    name?: string;
    /** Feature filter */
    feature?: string;
    /** Secure flow id filter */
    flowId?: string;
    /** SortBy */
    sortBy?: "modifiedDate" | "createdDate" | "name";
    /** SortOrder */
    sortOrder?: "ascending" | "descending";
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
    /** Filters scripts to requested divisionIds */
    divisionIds?: string;
  };
}

export interface Scripts_getScriptsDivisionviewsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand */
    expand?: string;
    /** Name filter */
    name?: string;
    /** Feature filter */
    feature?: string;
    /** Secure flow id filter */
    flowId?: string;
    /** SortBy */
    sortBy?: "modifiedDate" | "createdDate" | "name";
    /** SortOrder */
    sortOrder?: "ascending" | "descending";
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
    /** Filters scripts to requested divisionIds */
    divisionIds?: string;
  };
}

export interface Scripts_getScriptsPublishedParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand */
    expand?: string;
    /** Name filter */
    name?: string;
    /** Feature filter */
    feature?: string;
    /** Secure flow id filter */
    flowId?: string;
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
    /** Filters scripts to requested divisionIds */
    divisionIds?: string;
  };
}

export interface Scripts_postScriptsPublishedParams {
  /** body */
  body?: Schemas.PublishScriptRequestData;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsPublishedDivisionviewsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand */
    expand?: string;
    /** Name filter */
    name?: string;
    /** Feature filter */
    feature?: string;
    /** Secure flow id filter */
    flowId?: string;
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
    /** Filters scripts to requested divisionIds */
    divisionIds?: string;
  };
}

export interface Scripts_getScriptsPublishedDivisionviewVariablesParams {
  /** Script ID */
  scriptId: string;
  query?: {
    /** input */
    input?: "true" | "false";
    /** output */
    output?: "true" | "false";
    /** type */
    type?: "string" | "number" | "boolean";
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsPublishedScriptIdParams {
  /** Script ID */
  scriptId: string;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsPublishedScriptIdPagesParams {
  /** Script ID */
  scriptId: string;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsPublishedScriptIdPageParams {
  /** Script ID */
  scriptId: string;
  /** Page ID */
  pageId: string;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsPublishedScriptIdVariablesParams {
  /** Script ID */
  scriptId: string;
  query?: {
    /** input */
    input?: "true" | "false";
    /** output */
    output?: "true" | "false";
    /** type */
    type?: "string" | "number" | "boolean";
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptsUploadStatusParams {
  /** Upload ID */
  uploadId: string;
  query?: {
    /** Enable longPolling endpoint */
    longPoll?: boolean;
  };
}

export interface Scripts_getScriptParams {
  /** Script ID */
  scriptId: string;
}

export interface Scripts_postScriptExportParams {
  /** Script ID */
  scriptId: string;
  body?: Schemas.ExportScriptRequest;
}

export interface Scripts_getScriptPagesParams {
  /** Script ID */
  scriptId: string;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

export interface Scripts_getScriptPageParams {
  /** Script ID */
  scriptId: string;
  /** Page ID */
  pageId: string;
  query?: {
    /** Advanced usage - controls the data version of the script */
    scriptDataVersion?: string;
  };
}

/**
 * Scripts API (15 operations).
 * Agent-facing scripts for interactions
 * @see https://developer.genesys.cloud/routing/scripts/
 */
export class ScriptsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of scripts
   *
   * `GET /api/v2/scripts`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts
   */
  async getScripts(params: Scripts_getScriptsParams = {}, options?: RequestOptions): Promise<Schemas.ScriptEntityListing> {
    return this.http.request<Schemas.ScriptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the metadata for a list of scripts
   *
   * `GET /api/v2/scripts/divisionviews`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-divisionviews
   */
  async getScriptsDivisionviews(params: Scripts_getScriptsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ScriptEntityListing> {
    return this.http.request<Schemas.ScriptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the published scripts.
   *
   * `GET /api/v2/scripts/published`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published
   */
  async getScriptsPublished(params: Scripts_getScriptsPublishedParams = {}, options?: RequestOptions): Promise<Schemas.ScriptEntityListing> {
    return this.http.request<Schemas.ScriptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Publish a script.
   *
   * `POST /api/v2/scripts/published`
   * OAuth Scopes: scripts
   * Permissions (ANY): scripter:publishedScript:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts-published
   */
  async postScriptsPublished(params: Scripts_postScriptsPublishedParams = {}, options?: RequestOptions): Promise<Schemas.Script> {
    return this.http.request<Schemas.Script>({
      ...options,
      method: "POST",
      path: "/api/v2/scripts/published",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the published scripts metadata.
   *
   * `GET /api/v2/scripts/published/divisionviews`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews
   */
  async getScriptsPublishedDivisionviews(params: Scripts_getScriptsPublishedDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ScriptEntityListing> {
    return this.http.request<Schemas.ScriptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the published variables
   *
   * `GET /api/v2/scripts/published/divisionviews/{scriptId}/variables`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews--scriptId--variables
   */
  async getScriptsPublishedDivisionviewVariables(params: Scripts_getScriptsPublishedDivisionviewVariablesParams, options?: RequestOptions): Promise<{ [key: string]: unknown }> {
    return this.http.request<{ [key: string]: unknown }>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/divisionviews/{scriptId}/variables",
      pathParams: { scriptId: params.scriptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the published script.
   *
   * `GET /api/v2/scripts/published/{scriptId}`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId-
   */
  async getScriptsPublishedScriptId(params: Scripts_getScriptsPublishedScriptIdParams, options?: RequestOptions): Promise<Schemas.Script> {
    return this.http.request<Schemas.Script>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/{scriptId}",
      pathParams: { scriptId: params.scriptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the list of published pages
   *
   * `GET /api/v2/scripts/published/{scriptId}/pages`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages
   */
  async getScriptsPublishedScriptIdPages(params: Scripts_getScriptsPublishedScriptIdPagesParams, options?: RequestOptions): Promise<Schemas.Page[]> {
    return this.http.request<Schemas.Page[]>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/{scriptId}/pages",
      pathParams: { scriptId: params.scriptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the published page.
   *
   * `GET /api/v2/scripts/published/{scriptId}/pages/{pageId}`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages--pageId-
   */
  async getScriptsPublishedScriptIdPage(params: Scripts_getScriptsPublishedScriptIdPageParams, options?: RequestOptions): Promise<Schemas.Page> {
    return this.http.request<Schemas.Page>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/{scriptId}/pages/{pageId}",
      pathParams: { scriptId: params.scriptId, pageId: params.pageId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the published variables
   *
   * `GET /api/v2/scripts/published/{scriptId}/variables`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:publishedScript:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--variables
   */
  async getScriptsPublishedScriptIdVariables(params: Scripts_getScriptsPublishedScriptIdVariablesParams, options?: RequestOptions): Promise<{ [key: string]: unknown }> {
    return this.http.request<{ [key: string]: unknown }>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/published/{scriptId}/variables",
      pathParams: { scriptId: params.scriptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the upload status of an imported script
   *
   * `GET /api/v2/scripts/uploads/{uploadId}/status`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-uploads--uploadId--status
   */
  async getScriptsUploadStatus(params: Scripts_getScriptsUploadStatusParams, options?: RequestOptions): Promise<Schemas.ImportScriptStatusResponse> {
    return this.http.request<Schemas.ImportScriptStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/uploads/{uploadId}/status",
      pathParams: { uploadId: params.uploadId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a script
   *
   * `GET /api/v2/scripts/{scriptId}`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId-
   */
  async getScript(params: Scripts_getScriptParams, options?: RequestOptions): Promise<Schemas.Script> {
    return this.http.request<Schemas.Script>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/{scriptId}",
      pathParams: { scriptId: params.scriptId },
    });
  }

  /**
   * Export a script via download service.
   *
   * `POST /api/v2/scripts/{scriptId}/export`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts--scriptId--export
   */
  async postScriptExport(params: Scripts_postScriptExportParams, options?: RequestOptions): Promise<Schemas.ExportScriptResponse> {
    return this.http.request<Schemas.ExportScriptResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/scripts/{scriptId}/export",
      pathParams: { scriptId: params.scriptId },
      body: params.body,
    });
  }

  /**
   * Get the list of pages
   *
   * `GET /api/v2/scripts/{scriptId}/pages`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages
   */
  async getScriptPages(params: Scripts_getScriptPagesParams, options?: RequestOptions): Promise<Schemas.Page[]> {
    return this.http.request<Schemas.Page[]>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/{scriptId}/pages",
      pathParams: { scriptId: params.scriptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a page
   *
   * `GET /api/v2/scripts/{scriptId}/pages/{pageId}`
   * OAuth Scopes: scripts, scripts:readonly
   * Permissions (ANY): scripter:script:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages--pageId-
   */
  async getScriptPage(params: Scripts_getScriptPageParams, options?: RequestOptions): Promise<Schemas.Page> {
    return this.http.request<Schemas.Page>({
      ...options,
      method: "GET",
      path: "/api/v2/scripts/{scriptId}/pages/{pageId}",
      pathParams: { scriptId: params.scriptId, pageId: params.pageId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
