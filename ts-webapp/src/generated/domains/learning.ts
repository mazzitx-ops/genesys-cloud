/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Learning (learning)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Learning_postLearningAssessmentsScoringParams {
  /** Assessment form and answers to score */
  body: Schemas.LearningAssessmentScoringRequest;
}

export interface Learning_getLearningAssignmentsParams {
  query?: {
    /** Specifies the ID of the learning module. Fetch assignments for learning module ID */
    moduleId?: string;
    /** Specifies the range of dueDates to be queried. Milliseconds will be truncated. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Specifies the range of completion dates to be used for filtering. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Specifies if only the non-overdue (overdue is "False") or overdue (overdue is "True") assignments are returned. If overdue is "Any" or if the overdue parameter is not supplied, all assignments are returned */
    overdue?: "True" | "False" | "Any";
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Specifies if only the failed (pass is "False") or passed (pass is "True") assignments (completed with assessment)are returned. If pass is "Any" or if the pass parameter is not supplied, all assignments are returned */
    pass?: "True" | "False" | "Any";
    /** The minimum assessment score for an assignment (completed with assessment) to be included in the results (inclusive) */
    minPercentageScore?: number;
    /** The maximum assessment score for an assignment (completed with assessment) to be included in the results (inclusive) */
    maxPercentageScore?: number;
    /** Specifies result set sort order; if not specified, default sort order is descending (Desc) */
    sortOrder?: "Asc" | "Desc";
    /** Specifies which field to sort the results by, default sort is by recommendedCompletionDate */
    sortBy?: "RecommendedCompletionDate" | "DateModified";
    /** Specifies the list of user IDs to be queried, up to 100 user IDs. */
    userId?: string[];
    /** Specifies the module types to filter by. Informational, AssessedContent and Assessment are deprecated */
    types?: ("Informational" | "AssessedContent" | "Assessment" | "External" | "Native")[];
    /** Specifies the assignment states to filter by */
    states?: ("Assigned" | "InProgress" | "Completed" | "NotCompleted" | "InvalidSchedule")[];
    /** Specifies the expand option for returning additional information */
    expand?: "ModuleSummary"[];
  };
}

export interface Learning_postLearningAssignmentsParams {
  /** The Learning Assignment to be created */
  body?: Schemas.LearningAssignmentCreate;
}

export interface Learning_postLearningAssignmentsAggregatesQueryParams {
  /** Aggregate Request */
  body: Schemas.LearningAssignmentAggregateParam;
}

export interface Learning_postLearningAssignmentsBulkaddParams {
  /** The learning assignments to be created */
  body?: Schemas.LearningAssignmentItem[];
}

export interface Learning_postLearningAssignmentsBulkremoveParams {
  /** The IDs of the learning assignments to be removed */
  body?: string[];
}

export interface Learning_getLearningAssignmentsMeParams {
  query?: {
    /** Specifies the ID of the learning module. Fetch assignments for learning module ID */
    moduleId?: string;
    /** Specifies the range of dueDates to be queried. Milliseconds will be truncated. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Specifies the range of completion dates to be used for filtering. A maximum of 1 year can be specified in the range. End date is not inclusive. Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    completionInterval?: string;
    /** Specifies if only the non-overdue (overdue is "False") or overdue (overdue is "True") assignments are returned. If overdue is "Any" or if the overdue parameter is not supplied, all assignments are returned */
    overdue?: "True" | "False" | "Any";
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Specifies if only the failed (pass is "False") or passed (pass is "True") assignments (completed with assessment)are returned. If pass is "Any" or if the pass parameter is not supplied, all assignments are returned */
    pass?: "True" | "False" | "Any";
    /** The minimum assessment score for an assignment (completed with assessment) to be included in the results (inclusive) */
    minPercentageScore?: number;
    /** The maximum assessment score for an assignment (completed with assessment) to be included in the results (inclusive) */
    maxPercentageScore?: number;
    /** Specifies result set sort order; if not specified, default sort order is descending (Desc) */
    sortOrder?: "Asc" | "Desc";
    /** Specifies which field to sort the results by, default sort is by recommendedCompletionDate */
    sortBy?: "RecommendedCompletionDate" | "DateModified";
    /** Specifies the module types to filter by. Informational, AssessedContent and Assessment are deprecated */
    types?: ("Informational" | "AssessedContent" | "Assessment" | "External" | "Native")[];
    /** Specifies the assignment states to filter by */
    states?: ("Assigned" | "InProgress" | "Completed" | "NotCompleted" | "InvalidSchedule")[];
    /** Specifies the expand option for returning additional information */
    expand?: "ModuleSummary"[];
  };
}

export interface Learning_getLearningAssignmentParams {
  /** The ID of Learning Assignment */
  assignmentId: string;
  query?: {
    /** Fields to expand in response */
    expand?: ("module" | "assessment" | "assessmentForm" | "module.coverArt" | "step" | "step.moduleStep")[];
  };
}

export interface Learning_patchLearningAssignmentParams {
  /** The ID of Learning Assignment */
  assignmentId: string;
  /** The Learning Assignment to be updated */
  body?: Schemas.LearningAssignmentUpdate;
}

export interface Learning_deleteLearningAssignmentParams {
  /** The Learning Assignment ID */
  assignmentId: string;
}

export interface Learning_postLearningAssignmentReassignParams {
  /** The Learning Assignment ID */
  assignmentId: string;
}

export interface Learning_patchLearningAssignmentRescheduleParams {
  /** The ID of Learning Assignment */
  assignmentId: string;
  /** The Learning assignment reschedule model */
  body?: Schemas.LearningAssignmentReschedule;
}

export interface Learning_postLearningAssignmentResetParams {
  /** The Learning Assignment ID */
  assignmentId: string;
}

export interface Learning_getLearningAssignmentStepParams {
  /** The ID of Learning Assignment */
  assignmentId: string;
  /** The ID of Learning Assignment Step */
  stepId: string;
  query?: {
    /** The ID of SCO to load */
    shareableContentObjectId?: string;
    /** The default SCO to retrieve */
    defaultShareableContentObject?: "First" | "Last" | "Next";
    /** Fields to expand in response */
    expand?: "moduleStep"[];
  };
}

export interface Learning_patchLearningAssignmentStepParams {
  /** The ID of Learning Assignment */
  assignmentId: string;
  /** The ID of Learning Assignment Step */
  stepId: string;
  /** The Learning Assignment Step to be updated */
  body?: Schemas.LearningAssignmentStep;
}

export interface Learning_getLearningModulesParams {
  query?: {
    /** Specifies the module types. Informational, AssessedContent and Assessment are deprecated */
    types?: ("Informational" | "AssessedContent" | "Assessment" | "External" | "Native")[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
    /** Sort by */
    sortBy?: "name" | "createddate" | "percentpassed" | "averagescore";
    /** Search Term (searchable by name) */
    searchTerm?: string;
    /** Fields to expand in response(case insensitive) */
    expand?: ("rule" | "summaryData")[];
    /** Specifies the module statuses to filter by */
    statuses?: ("Unpublished" | "Published" | "Archived")[];
    /** Specifies the module external IDs to filter by. Only one ID is allowed */
    externalIds?: string[];
  };
}

export interface Learning_postLearningModulesParams {
  /** The learning module to be created */
  body: Schemas.LearningModuleRequest;
}

export interface Learning_getLearningModulesAssignmentsParams {
  query: {
    /** The IDs of the users to include */
    userIds: string[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Search Term (searches by name and description) */
    searchTerm?: string;
    /** Specifies if only modules with overdue/not overdue (overdue is "True" or "False") assignments are returned. If overdue is "Any" or omitted, both are returned and can including modules that are unassigned. */
    overdue?: "True" | "False" | "Any";
    /** Specifies the assignment states to return. */
    assignmentStates?: ("NotAssigned" | "Assigned" | "InProgress" | "Completed" | "InvalidSchedule")[];
    /** Fields to expand in response(case insensitive) */
    expand?: "coverArt"[];
  };
}

export interface Learning_getLearningModulesCoverartCoverArtIdParams {
  /** Key identifier for the cover art */
  coverArtId: string;
}

export interface Learning_getLearningModuleParams {
  /** The ID of the learning module */
  moduleId: string;
  query?: {
    /** Fields to expand in response(case insensitive) */
    expand?: ("assessmentForm" | "coverArt")[];
  };
}

export interface Learning_putLearningModuleParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The learning module to be updated */
  body: Schemas.LearningModuleRequest;
}

export interface Learning_deleteLearningModuleParams {
  /** The ID of the learning module */
  moduleId: string;
}

export interface Learning_postLearningModuleJobsParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The learning module job request */
  body: Schemas.LearningModuleJobRequest;
}

export interface Learning_getLearningModuleJobParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The ID of the learning module job */
  jobId: string;
}

export interface Learning_getLearningModulePreviewParams {
  /** The ID of the learning module */
  moduleId: string;
}

export interface Learning_putLearningModulePreviewParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The learning module to be updated */
  body: Schemas.LearningModulePreviewUpdateRequest;
}

export interface Learning_postLearningModulePublishParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The request body */
  body?: Schemas.LearningModulePublishRequest;
}

export interface Learning_getLearningModuleRuleParams {
  /** The ID of the learning module */
  moduleId: string;
}

export interface Learning_putLearningModuleRuleParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The learning module rule to be updated */
  body: Schemas.LearningModuleRule;
  query?: {
    /** Whether to assign the module to users or not */
    assign?: boolean;
  };
}

export interface Learning_patchLearningModuleUserAssignmentsParams {
  /** Key identifier for the module */
  moduleId: string;
  /** Key identifier for the user */
  userId: string;
  /** The learning request for updating the assignment */
  body: Schemas.LearningAssignmentExternalUpdate;
}

export interface Learning_getLearningModuleVersionParams {
  /** The ID of the learning module */
  moduleId: string;
  /** The version of learning module */
  versionId: string;
  query?: {
    /** Fields to expand in response(case insensitive) */
    expand?: ("assessmentForm" | "coverArt")[];
  };
}

export interface Learning_postLearningRulesQueryParams {
  /** The learning module rule to fetch users */
  body: Schemas.LearningAssignmentUserQuery;
  query: {
    /** Page size */
    pageSize: number;
    /** Page number */
    pageNumber: number;
  };
}

export interface Learning_postLearningScheduleslotsJobsParams {
  /** The slots search request */
  body: Schemas.LearningScheduleSlotsJobRequest;
}

export interface Learning_getLearningScheduleslotsJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface Learning_postLearningScheduleslotsQueryParams {
  /** The slot search request */
  body: Schemas.LearningScheduleSlotsQueryRequest;
}

export interface Learning_postLearningScormParams {
  /** The SCORM package to be uploaded */
  body?: Schemas.LearningScormUploadRequest;
}

export interface Learning_getLearningScormScormIdParams {
  /** The ID of the SCORM package */
  scormId: string;
}

/**
 * Learning API (37 operations).
 * Manage learning modules
 */
export class LearningApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Score learning assessment for preview
   *
   * `POST /api/v2/learning/assessments/scoring`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:add, learning:module:edit, learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assessments-scoring
   */
  async postLearningAssessmentsScoring(params: Learning_postLearningAssessmentsScoringParams, options?: RequestOptions): Promise<Schemas.AssessmentScoringSet> {
    return this.http.request<Schemas.AssessmentScoringSet>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assessments/scoring",
      body: params.body,
    });
  }

  /**
   * List of Learning module Assignments
   *
   * Either moduleId or user value is required
   *
   * `GET /api/v2/learning/assignments`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments
   */
  async getLearningAssignments(params: Learning_getLearningAssignmentsParams = {}, options?: RequestOptions): Promise<Schemas.LearningAssignmentsDomainEntity> {
    return this.http.request<Schemas.LearningAssignmentsDomainEntity>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/assignments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userId: "multi", types: "multi", states: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create Learning Assignment
   *
   * `POST /api/v2/learning/assignments`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:add, learning:assignmentOnSchedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments
   */
  async postLearningAssignments(params: Learning_postLearningAssignmentsParams = {}, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments",
      body: params.body,
    });
  }

  /**
   * Retrieve aggregated assignment data
   *
   * `POST /api/v2/learning/assignments/aggregates/query`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-aggregates-query
   */
  async postLearningAssignmentsAggregatesQuery(params: Learning_postLearningAssignmentsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.LearningAssignmentAggregateResponse> {
    return this.http.request<Schemas.LearningAssignmentAggregateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Add multiple learning assignments
   *
   * `POST /api/v2/learning/assignments/bulkadd`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkadd
   */
  async postLearningAssignmentsBulkadd(params: Learning_postLearningAssignmentsBulkaddParams = {}, options?: RequestOptions): Promise<Schemas.LearningAssignmentBulkAddResponse> {
    return this.http.request<Schemas.LearningAssignmentBulkAddResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments/bulkadd",
      body: params.body,
    });
  }

  /**
   * Remove multiple Learning Assignments
   *
   * `POST /api/v2/learning/assignments/bulkremove`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkremove
   */
  async postLearningAssignmentsBulkremove(params: Learning_postLearningAssignmentsBulkremoveParams = {}, options?: RequestOptions): Promise<Schemas.LearningAssignmentBulkRemoveResponse> {
    return this.http.request<Schemas.LearningAssignmentBulkRemoveResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments/bulkremove",
      body: params.body,
    });
  }

  /**
   * List of Learning Assignments assigned to current user
   *
   * `GET /api/v2/learning/assignments/me`
   * OAuth Scopes: learning, learning:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments-me
   */
  async getLearningAssignmentsMe(params: Learning_getLearningAssignmentsMeParams = {}, options?: RequestOptions): Promise<Schemas.LearningAssignmentsDomainEntity> {
    return this.http.request<Schemas.LearningAssignmentsDomainEntity>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/assignments/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { types: "multi", states: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get Learning Assignment
   *
   * Permission not required if you are the assigned user of the learning assignment
   *
   * `GET /api/v2/learning/assignments/{assignmentId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:assignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId-
   */
  async getLearningAssignment(params: Learning_getLearningAssignmentParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/assignments/{assignmentId}",
      pathParams: { assignmentId: params.assignmentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update Learning Assignment
   *
   * `PATCH /api/v2/learning/assignments/{assignmentId}`
   * OAuth Scopes: learning
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId-
   */
  async patchLearningAssignment(params: Learning_patchLearningAssignmentParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/learning/assignments/{assignmentId}",
      pathParams: { assignmentId: params.assignmentId },
      body: params.body,
    });
  }

  /**
   * Delete a learning assignment
   *
   * `DELETE /api/v2/learning/assignments/{assignmentId}`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-assignments--assignmentId-
   */
  async deleteLearningAssignment(params: Learning_deleteLearningAssignmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/learning/assignments/{assignmentId}",
      pathParams: { assignmentId: params.assignmentId },
    });
  }

  /**
   * Reassign Learning Assignment
   *
   * This will reassign the state of the assignment to 'Assigned' and update the assignment to the latest version of the module
   *
   * `POST /api/v2/learning/assignments/{assignmentId}/reassign`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reassign
   */
  async postLearningAssignmentReassign(params: Learning_postLearningAssignmentReassignParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments/{assignmentId}/reassign",
      pathParams: { assignmentId: params.assignmentId },
    });
  }

  /**
   * Reschedule Learning Assignment
   *
   * `PATCH /api/v2/learning/assignments/{assignmentId}/reschedule`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:reschedule
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--reschedule
   */
  async patchLearningAssignmentReschedule(params: Learning_patchLearningAssignmentRescheduleParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/learning/assignments/{assignmentId}/reschedule",
      pathParams: { assignmentId: params.assignmentId },
      body: params.body,
    });
  }

  /**
   * Reset Learning Assignment
   *
   * This will reset the state of the assignment to 'Assigned' and remove the version of Learning module associated with the assignment
   *
   * `POST /api/v2/learning/assignments/{assignmentId}/reset`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:reset
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reset
   */
  async postLearningAssignmentReset(params: Learning_postLearningAssignmentResetParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/assignments/{assignmentId}/reset",
      pathParams: { assignmentId: params.assignmentId },
    });
  }

  /**
   * Get Learning Assignment Step
   *
   * Permission not required if you are the assigned user of the learning assignment
   *
   * `GET /api/v2/learning/assignments/{assignmentId}/steps/{stepId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:assignment:viewOwn
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId--steps--stepId-
   */
  async getLearningAssignmentStep(params: Learning_getLearningAssignmentStepParams, options?: RequestOptions): Promise<Schemas.LearningAssignmentStep> {
    return this.http.request<Schemas.LearningAssignmentStep>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/assignments/{assignmentId}/steps/{stepId}",
      pathParams: { assignmentId: params.assignmentId, stepId: params.stepId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update Learning Assignment Step
   *
   * Permission not required if you are the assigned user of the learning assignment
   *
   * `PATCH /api/v2/learning/assignments/{assignmentId}/steps/{stepId}`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:assignment:editOwn
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--steps--stepId-
   */
  async patchLearningAssignmentStep(params: Learning_patchLearningAssignmentStepParams, options?: RequestOptions): Promise<Schemas.LearningAssignmentStep> {
    return this.http.request<Schemas.LearningAssignmentStep>({
      ...options,
      method: "PATCH",
      path: "/api/v2/learning/assignments/{assignmentId}/steps/{stepId}",
      pathParams: { assignmentId: params.assignmentId, stepId: params.stepId },
      body: params.body,
    });
  }

  /**
   * Get all learning modules of an organization
   *
   * `GET /api/v2/learning/modules`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules
   */
  async getLearningModules(params: Learning_getLearningModulesParams = {}, options?: RequestOptions): Promise<Schemas.LearningModuleList> {
    return this.http.request<Schemas.LearningModuleList>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { types: "multi", expand: "multi", statuses: "multi", externalIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new learning module
   *
   * This will create a new unpublished learning module with the specified fields.
   *
   * `POST /api/v2/learning/modules`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules
   */
  async postLearningModules(params: Learning_postLearningModulesParams, options?: RequestOptions): Promise<Schemas.LearningModule> {
    return this.http.request<Schemas.LearningModule>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/modules",
      body: params.body,
    });
  }

  /**
   * Get all learning modules of an organization including assignments for a specific user
   *
   * `GET /api/v2/learning/modules/assignments`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ALL): learning:assignment:view, learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-assignments
   */
  async getLearningModulesAssignments(params: Learning_getLearningModulesAssignmentsParams, options?: RequestOptions): Promise<Schemas.AssignedLearningModuleDomainEntityListing> {
    return this.http.request<Schemas.AssignedLearningModuleDomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/assignments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userIds: "multi", assignmentStates: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a specific Learning Module cover art using ID
   *
   * `GET /api/v2/learning/modules/coverart/{coverArtId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:coverart:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-coverart--coverArtId-
   */
  async getLearningModulesCoverartCoverArtId(params: Learning_getLearningModulesCoverartCoverArtIdParams, options?: RequestOptions): Promise<Schemas.LearningModuleCoverArtResponse> {
    return this.http.request<Schemas.LearningModuleCoverArtResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/coverart/{coverArtId}",
      pathParams: { coverArtId: params.coverArtId },
    });
  }

  /**
   * Get a learning module
   *
   * `GET /api/v2/learning/modules/{moduleId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId-
   */
  async getLearningModule(params: Learning_getLearningModuleParams, options?: RequestOptions): Promise<Schemas.LearningModule> {
    return this.http.request<Schemas.LearningModule>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/{moduleId}",
      pathParams: { moduleId: params.moduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a learning module
   *
   * This will update the name, description, completion time in days and inform steps for a learning module
   *
   * `PUT /api/v2/learning/modules/{moduleId}`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId-
   */
  async putLearningModule(params: Learning_putLearningModuleParams, options?: RequestOptions): Promise<Schemas.LearningModule> {
    return this.http.request<Schemas.LearningModule>({
      ...options,
      method: "PUT",
      path: "/api/v2/learning/modules/{moduleId}",
      pathParams: { moduleId: params.moduleId },
      body: params.body,
    });
  }

  /**
   * Delete a learning module
   *
   * This will delete a learning module if it is unpublished or it will delete a published and archived learning module
   *
   * `DELETE /api/v2/learning/modules/{moduleId}`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-modules--moduleId-
   */
  async deleteLearningModule(params: Learning_deleteLearningModuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/learning/modules/{moduleId}",
      pathParams: { moduleId: params.moduleId },
    });
  }

  /**
   * Starts a specified operation on learning module
   *
   * This will initiate operation specified in the request body for a learning module
   *
   * `POST /api/v2/learning/modules/{moduleId}/jobs`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--jobs
   */
  async postLearningModuleJobs(params: Learning_postLearningModuleJobsParams, options?: RequestOptions): Promise<Schemas.LearningModuleJobResponse> {
    return this.http.request<Schemas.LearningModuleJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/modules/{moduleId}/jobs",
      pathParams: { moduleId: params.moduleId },
      body: params.body,
    });
  }

  /**
   * Get a specific Learning Module job status
   *
   * `GET /api/v2/learning/modules/{moduleId}/jobs/{jobId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--jobs--jobId-
   */
  async getLearningModuleJob(params: Learning_getLearningModuleJobParams, options?: RequestOptions): Promise<Schemas.LearningModuleJobResponse> {
    return this.http.request<Schemas.LearningModuleJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/{moduleId}/jobs/{jobId}",
      pathParams: { moduleId: params.moduleId, jobId: params.jobId },
    });
  }

  /**
   * Get a learning module preview
   *
   * `GET /api/v2/learning/modules/{moduleId}/preview`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:preview
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--preview
   */
  async getLearningModulePreview(params: Learning_getLearningModulePreviewParams, options?: RequestOptions): Promise<Schemas.LearningModulePreviewGetResponse> {
    return this.http.request<Schemas.LearningModulePreviewGetResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/{moduleId}/preview",
      pathParams: { moduleId: params.moduleId },
    });
  }

  /**
   * Update a learning module preview
   *
   * This will update a learning module preview
   *
   * `PUT /api/v2/learning/modules/{moduleId}/preview`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:preview
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--preview
   */
  async putLearningModulePreview(params: Learning_putLearningModulePreviewParams, options?: RequestOptions): Promise<Schemas.LearningModulePreviewUpdateResponse> {
    return this.http.request<Schemas.LearningModulePreviewUpdateResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/learning/modules/{moduleId}/preview",
      pathParams: { moduleId: params.moduleId },
      body: params.body,
    });
  }

  /**
   * Publish a Learning module
   *
   * `POST /api/v2/learning/modules/{moduleId}/publish`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:module:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--publish
   */
  async postLearningModulePublish(params: Learning_postLearningModulePublishParams, options?: RequestOptions): Promise<Schemas.LearningModulePublishResponse> {
    return this.http.request<Schemas.LearningModulePublishResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/modules/{moduleId}/publish",
      pathParams: { moduleId: params.moduleId },
      body: params.body,
    });
  }

  /**
   * Get a learning module rule
   *
   * `GET /api/v2/learning/modules/{moduleId}/rule`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:rule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--rule
   */
  async getLearningModuleRule(params: Learning_getLearningModuleRuleParams, options?: RequestOptions): Promise<Schemas.LearningModuleRule> {
    return this.http.request<Schemas.LearningModuleRule>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/{moduleId}/rule",
      pathParams: { moduleId: params.moduleId },
    });
  }

  /**
   * Update a learning module rule
   *
   * This will update a learning module rule with the specified fields.
   *
   * `PUT /api/v2/learning/modules/{moduleId}/rule`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:rule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--rule
   */
  async putLearningModuleRule(params: Learning_putLearningModuleRuleParams, options?: RequestOptions): Promise<Schemas.LearningModuleRule> {
    return this.http.request<Schemas.LearningModuleRule>({
      ...options,
      method: "PUT",
      path: "/api/v2/learning/modules/{moduleId}/rule",
      pathParams: { moduleId: params.moduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Update an external assignment for a specific user
   *
   * `PATCH /api/v2/learning/modules/{moduleId}/users/{userId}/assignments`
   * OAuth Scopes: learning
   * Permissions (ALL): learning:externalAssignment:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-modules--moduleId--users--userId--assignments
   */
  async patchLearningModuleUserAssignments(params: Learning_patchLearningModuleUserAssignmentsParams, options?: RequestOptions): Promise<Schemas.LearningAssignment> {
    return this.http.request<Schemas.LearningAssignment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/learning/modules/{moduleId}/users/{userId}/assignments",
      pathParams: { moduleId: params.moduleId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get specific version of a published module
   *
   * `GET /api/v2/learning/modules/{moduleId}/versions/{versionId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:module:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--versions--versionId-
   */
  async getLearningModuleVersion(params: Learning_getLearningModuleVersionParams, options?: RequestOptions): Promise<Schemas.LearningModule> {
    return this.http.request<Schemas.LearningModule>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/modules/{moduleId}/versions/{versionId}",
      pathParams: { moduleId: params.moduleId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get users for learning module rule
   *
   * This will get the users who matches the given rule.
   *
   * `POST /api/v2/learning/rules/query`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:rule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-rules-query
   */
  async postLearningRulesQuery(params: Learning_postLearningRulesQueryParams, options?: RequestOptions): Promise<Schemas.LearningAssignmentUserListing> {
    return this.http.request<Schemas.LearningAssignmentUserListing>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/rules/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Start job to retrieve slots where a learning activity can be scheduled.
   *
   * `POST /api/v2/learning/scheduleslots/jobs`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:scheduleSlotJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-jobs
   */
  async postLearningScheduleslotsJobs(params: Learning_postLearningScheduleslotsJobsParams, options?: RequestOptions): Promise<Schemas.LearningScheduleSlotsJobResponse> {
    return this.http.request<Schemas.LearningScheduleSlotsJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/scheduleslots/jobs",
      body: params.body,
    });
  }

  /**
   * Retrieve the status of the job for the slots where a learning activity can be scheduled.
   *
   * `GET /api/v2/learning/scheduleslots/jobs/{jobId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:scheduleSlotJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scheduleslots-jobs--jobId-
   */
  async getLearningScheduleslotsJob(params: Learning_getLearningScheduleslotsJobParams, options?: RequestOptions): Promise<Schemas.LearningScheduleSlotsJobResponse> {
    return this.http.request<Schemas.LearningScheduleSlotsJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/scheduleslots/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get list of possible slots where a learning activity can be scheduled.
   *
   * `POST /api/v2/learning/scheduleslots/query`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:scheduleSlot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-query
   */
  async postLearningScheduleslotsQuery(params: Learning_postLearningScheduleslotsQueryParams, options?: RequestOptions): Promise<Schemas.LearningScheduleSlotsQueryResponse> {
    return this.http.request<Schemas.LearningScheduleSlotsQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/scheduleslots/query",
      body: params.body,
    });
  }

  /**
   * Create a SCORM package upload request
   *
   * `POST /api/v2/learning/scorm`
   * OAuth Scopes: learning
   * Permissions (ANY): learning:scorm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scorm
   */
  async postLearningScorm(params: Learning_postLearningScormParams = {}, options?: RequestOptions): Promise<Schemas.LearningScormUploadResponse> {
    return this.http.request<Schemas.LearningScormUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/learning/scorm",
      body: params.body,
    });
  }

  /**
   * Get Learning SCORM Result
   *
   * `GET /api/v2/learning/scorm/{scormId}`
   * OAuth Scopes: learning, learning:readonly
   * Permissions (ANY): learning:scorm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scorm--scormId-
   */
  async getLearningScormScormId(params: Learning_getLearningScormScormIdParams, options?: RequestOptions): Promise<Schemas.LearningScormResponse> {
    return this.http.request<Schemas.LearningScormResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/learning/scorm/{scormId}",
      pathParams: { scormId: params.scormId },
    });
  }

}
