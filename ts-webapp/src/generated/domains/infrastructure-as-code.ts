/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Infrastructure as Code (infrastructure-as-code)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface InfrastructureAsCode_getInfrastructureascodeAcceleratorsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "asc" | "desc";
    /** Filter by name */
    name?: string;
    /** Filter by description */
    description?: string;
    /** Filter by origin */
    origin?: "community" | "partner" | "genesys";
    /** Filter by type */
    type?: "module" | "accelerator" | "blueprint";
    /** Filter by classification */
    classification?: string;
    /** Filter by tags */
    tags?: string;
  };
}

export interface InfrastructureAsCode_getInfrastructureascodeAcceleratorParams {
  /** Accelerator ID */
  acceleratorId: string;
  query?: {
    /** Preferred Language */
    preferredLanguage?: "ar" | "cs" | "da" | "de" | "en-US" | "es" | "fi" | "fr" | "it" | "iw" | "ko" | "ja" | "nl" | "no" | "pl" | "pt-BR" | "pt-PT" | "sv" | "th" | "tr" | "zh-CN" | "zh-TW";
  };
}

export interface InfrastructureAsCode_getInfrastructureascodeJobsParams {
  query?: {
    /** Number of jobs to show */
    maxResults?: number;
    /** Include error messages */
    includeErrors?: boolean;
    /** Sort by */
    sortBy?: "id" | "dateSubmitted" | "submittedBy" | "acceleratorId" | "status";
    /** Sort order */
    sortOrder?: "asc" | "desc";
    /** Find only jobs associated with this accelerator */
    acceleratorId?: string;
    /** Find only jobs submitted by this user */
    submittedBy?: string;
    /** Find only jobs in this state */
    status?: "Created" | "Queued" | "Running" | "Complete" | "Failed" | "Incomplete";
  };
}

export interface InfrastructureAsCode_postInfrastructureascodeJobsParams {
  body: Schemas.AcceleratorInput;
}

export interface InfrastructureAsCode_getInfrastructureascodeJobParams {
  /** Job ID */
  jobId: string;
  query?: {
    /** Include details of execution, including job results or error information */
    details?: boolean;
  };
}

/**
 * Infrastructure as Code API (5 operations).
 * Accelerated infrastructure configuration via reusable modules
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class InfrastructureAsCodeApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of available accelerators
   *
   * Search for accelerators that can be run.
   *
   * `GET /api/v2/infrastructureascode/accelerators`
   * OAuth Scopes: infrastructureascode, infrastructureascode:readonly
   * Permissions (ANY): infrastructureascode:accelerator:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators
   */
  async getInfrastructureascodeAccelerators(params: InfrastructureAsCode_getInfrastructureascodeAcceleratorsParams = {}, options?: RequestOptions): Promise<Schemas.AcceleratorList> {
    return this.http.request<Schemas.AcceleratorList>({
      ...options,
      method: "GET",
      path: "/api/v2/infrastructureascode/accelerators",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get information about an accelerator
   *
   * Get the complete metadata specification for an accelerator, including requirements and parameters.
   *
   * `GET /api/v2/infrastructureascode/accelerators/{acceleratorId}`
   * OAuth Scopes: infrastructureascode, infrastructureascode:readonly
   * Permissions (ANY): infrastructureascode:accelerator:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators--acceleratorId-
   */
  async getInfrastructureascodeAccelerator(params: InfrastructureAsCode_getInfrastructureascodeAcceleratorParams, options?: RequestOptions): Promise<Schemas.AcceleratorSpecification> {
    return this.http.request<Schemas.AcceleratorSpecification>({
      ...options,
      method: "GET",
      path: "/api/v2/infrastructureascode/accelerators/{acceleratorId}",
      pathParams: { acceleratorId: params.acceleratorId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get job history
   *
   * Get a history of submitted jobs, optionally including error messages.
   *
   * `GET /api/v2/infrastructureascode/jobs`
   * OAuth Scopes: infrastructureascode, infrastructureascode:readonly
   * Permissions (ANY): infrastructureascode:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs
   */
  async getInfrastructureascodeJobs(params: InfrastructureAsCode_getInfrastructureascodeJobsParams = {}, options?: RequestOptions): Promise<Schemas.InfrastructureascodeJob> {
    return this.http.request<Schemas.InfrastructureascodeJob>({
      ...options,
      method: "GET",
      path: "/api/v2/infrastructureascode/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Job
   *
   * Create and submit a job for remote execution or see job planning results.
   *
   * `POST /api/v2/infrastructureascode/jobs`
   * OAuth Scopes: infrastructureascode
   * Permissions (ANY): infrastructureascode:job:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-infrastructureascode-jobs
   */
  async postInfrastructureascodeJobs(params: InfrastructureAsCode_postInfrastructureascodeJobsParams, options?: RequestOptions): Promise<Schemas.InfrastructureascodeJob> {
    return this.http.request<Schemas.InfrastructureascodeJob>({
      ...options,
      method: "POST",
      path: "/api/v2/infrastructureascode/jobs",
      body: params.body,
    });
  }

  /**
   * Get job status and results
   *
   * Get the execution status of a submitted job, optionally including results and error details.
   *
   * `GET /api/v2/infrastructureascode/jobs/{jobId}`
   * OAuth Scopes: infrastructureascode, infrastructureascode:readonly
   * Permissions (ALL): infrastructureascode:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs--jobId-
   */
  async getInfrastructureascodeJob(params: InfrastructureAsCode_getInfrastructureascodeJobParams, options?: RequestOptions): Promise<Schemas.InfrastructureascodeJob> {
    return this.http.request<Schemas.InfrastructureascodeJob>({
      ...options,
      method: "GET",
      path: "/api/v2/infrastructureascode/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
