/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Workforce Management (workforce-management)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface WorkforceManagement_getWorkforcemanagementAdherenceParams {
  query: {
    /** User Id(s) for which to fetch current schedule adherence information.  Min 1, Max of 100 userIds per request */
    userId: string[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementAdherenceAdjustmentsParams {
  /** body */
  body: Schemas.AddAdherenceAdjustmentAgentRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAdherenceAdjustmentsQueryParams {
  /** body */
  body: Schemas.AgentQueryAdherenceAdjustmentsRequest;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** The page size for the listing. The maximum page size is 500. */
    pageSize?: string;
  };
}

export interface WorkforceManagement_getWorkforcemanagementAdherenceAdjustmentParams {
  /** The ID of the adherence adjustment */
  adjustmentId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAdherenceAdjustmentParams {
  /** The ID of the adherence adjustment to update */
  adjustmentId: string;
  /** body */
  body: Schemas.UpdateAdherenceAdjustmentAgentRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementAdherenceAdjustmentParams {
  /** The ID of the adherence adjustment to delete */
  adjustmentId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAdherenceExplanationsParams {
  /** The request body */
  body: Schemas.AddAdherenceExplanationAgentRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAdherenceExplanationsJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAdherenceExplanationsQueryParams {
  /** The request body */
  body: Schemas.AgentQueryAdherenceExplanationsRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementAdherenceExplanationParams {
  /** The ID of the explanation to update */
  explanationId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAdherenceHistoricalBulkParams {
  /** body */
  body: Schemas.WfmHistoricalAdherenceBulkQuery;
}

export interface WorkforceManagement_getWorkforcemanagementAdherenceHistoricalBulkJobParams {
  /** ID of the job to get */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementAdherenceHistoricalJobParams {
  /** jobId */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsParams {
  /** body */
  body: Schemas.MoveAgentsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsIntegrationsHrisQueryParams {
  /** body */
  body: Schemas.QueryAgentsIntegrationsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsMeAdherenceHistoricalJobsParams {
  /** body */
  body?: Schemas.WfmHistoricalAdherenceQueryForAgent;
  query?: {
    /** Which fields, if any, to expand with. wfm:AgentHistoricalAdherenceConformance:view permission is required for conformance, and wfm:agentSchedule:view permission is required for scheduledActivities. */
    expand?: ("exceptionInfo" | "actuals" | "scheduledActivities" | "conformance")[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementAgentsMeAdherenceHistoricalJobParams {
  /** ID of the job to get */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsMePossibleworkshiftsParams {
  /** body */
  body: Schemas.AgentPossibleWorkShiftsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkAddParams {
  /** body */
  body: Schemas.AgentBulkAddOpportunityEnrollmentsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkStatusesUpdateParams {
  /** body */
  body: Schemas.AgentBulkStatusUpdateOpportunityEnrollmentsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesQueryParams {
  /** body */
  body: Schemas.QueryOpportunitiesRequest;
  query?: {
    /** List of resources to expand */
    expand?: "enrollment";
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementAgentAdherenceAdjustmentsParams {
  /** The ID of the agent */
  agentId: string;
  /** body */
  body: Schemas.AddAdherenceAdjustmentAdminRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentAdherenceAdjustmentsQueryParams {
  /** The ID of the agent */
  agentId: string;
  /** body */
  body: Schemas.AgentQueryAdherenceAdjustmentsRequest;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** The page size for the listing. The maximum page size is 500. */
    pageSize?: string;
  };
}

export interface WorkforceManagement_getWorkforcemanagementAgentAdherenceAdjustmentParams {
  /** The ID of the agent */
  agentId: string;
  /** The ID of the adherence adjustment */
  adjustmentId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAgentAdherenceAdjustmentParams {
  /** The ID of the agent */
  agentId: string;
  /** The ID of the adherence adjustment */
  adjustmentId: string;
  /** body */
  body: Schemas.UpdateAdherenceAdjustmentAdminRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementAgentAdherenceAdjustmentParams {
  /** The ID of the agent */
  agentId: string;
  /** The ID of the adherence adjustment */
  adjustmentId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAgentAdherenceExplanationsParams {
  /** The ID of the agent to query */
  agentId: string;
  /** The request body */
  body: Schemas.AddAdherenceExplanationAdminRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentAdherenceExplanationsQueryParams {
  /** The ID of the agent to query */
  agentId: string;
  /** The request body */
  body: Schemas.AgentQueryAdherenceExplanationsRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementAgentAdherenceExplanationParams {
  /** The ID of the agent to query */
  agentId: string;
  /** The ID of the explanation to update */
  explanationId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAgentAdherenceExplanationParams {
  /** The ID of the agent to query */
  agentId: string;
  /** The ID of the explanation to update */
  explanationId: string;
  /** The request body */
  body: Schemas.UpdateAdherenceExplanationStatusRequest;
}

export interface WorkforceManagement_putWorkforcemanagementAgentIntegrationsHrisParams {
  /** The ID of the agent */
  agentId: string;
  /** body */
  body: Schemas.AgentIntegrationsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAgentManagementunitParams {
  /** The ID of the agent to look up */
  agentId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAgentUnavailabletimesParams {
  /** The ID of the agent */
  agentId: string;
  /** body */
  body: Schemas.UpdateUnavailableTimesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentUnavailabletimesQueryParams {
  /** The ID of the agent */
  agentId: string;
  /** body */
  body: Schemas.QueryAgentUnavailableTimesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementAgentschedulesManagementunitsMineParams {
  /** body */
  body: Schemas.AgentMuScheduleQuery;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementAgentschedulesMineParams {
  /** body */
  body: Schemas.BuGetCurrentAgentScheduleRequest;
  query?: {
    /** Include to access additional data on the agent schedules */
    expand?: "agentSchedules.workPlansPerWeek"[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementAlternativeshiftsOffersJobsParams {
  /** The request body */
  body: Schemas.AlternativeShiftOffersRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsOffersJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementAlternativeshiftsOffersSearchJobsParams {
  /** The request body */
  body: Schemas.AlternativeShiftSearchOffersRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsOffersSearchJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesParams {
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementAlternativeshiftsTradesParams {
  /** The request body */
  body: Schemas.CreateAlternativeShiftTradeRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAlternativeshiftsTradesStateJobsParams {
  /** The request body */
  body: Schemas.AdminBulkUpdateAlternativeShiftTradeStateRequest;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesStateJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradeParams {
  /** The ID of the alternative shift trade */
  tradeId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementAlternativeshiftsTradeParams {
  /** The ID of the alternative shift trade */
  tradeId: string;
  /** body */
  body: Schemas.AgentUpdateAlternativeShiftTradeRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitsParams {
  query?: {
    /** If specified, the list of business units for which the user is authorized to use the requested feature will be returned */
    feature?: "AgentHistoricalAdherence" | "AgentHistoricalAdherenceConformance" | "AgentSchedule" | "AgentAdherenceAdjustments" | "AgentTimeOffRequest" | "AgentWorkPlanBid" | "AgentScheduleBid" | "AgentScheduleChangeConstraint" | "AgentShiftActivityRule" | "AgentShiftTrade" | "AlternativeShift" | "Coaching" | "Learning" | "AgentUnavailableTimes" | "AgentSelfScheduleJob" | "AgentSelfScheduleOffers" | "AgentSelfScheduleQuery" | "AgentSelfScheduleActivityMove" | "SelfScheduleSettings" | "AgentSelfScheduleSettings" | "AgentOpportunitiesQuery" | "AgentOpportunitiesEnrollments" | "AgentOpportunitiesEnrollmentsStatuses" | "AgentOpportunitySettings" | "AgentSchedulingPreferencesQuery" | "AgentSchedulingPreferences" | "AgentSchedulingPreferencesSettings" | "ActivityCodes" | "ActivityPlans" | "ActivityPlanDeletionJob" | "ActivityPlanOccurrenceDeletionJob" | "ActivityPlanOccurrenceRunJob" | "ActivityPlanOccurrenceSessionDeletionJob" | "ActivityPlanOccurrenceSessionUsersDeletionJob" | "ActivityPlanSessionCreateJob" | "ActivityPlanSessionEditJob" | "ActivityPlanSummary" | "ActivityPlanRuleQuery" | "ActivityPlanRunJob" | "AdherenceAdjustmentsSettings" | "AdherenceAdjustmentsReasonCodes" | "AdherenceAdjustments" | "UnavailableTimes" | "Agents" | "BuActivityCodes" | "BusinessUnits" | "CapacityPlan" | "CapacityPlanForecast" | "CapacityPlanForecastInputs" | "CapacityPlanPerformancePrediction" | "ContinuousForecast" | "MainForecastDiagnostics" | "PredictionsForecastingScenarioJobs" | "PredictionsForecastingScenarios" | "HistoricalAdherence" | "HistoricalShrinkage" | "IntradayMonitoring" | "BuIntradayMonitoring" | "ManagementUnits" | "RealTimeAdherence" | "Schedules" | "BuSchedules" | "ServiceGoalTemplates" | "PlanningGroups" | "PlanningGroupsRoutePathsActuals" | "LongTermStaffing" | "ShiftTrading" | "ShortTermForecasts" | "BuShortTermForecasts" | "StaffingGroups" | "TimeOffPlans" | "TimeOffRequests" | "TimeOffLimits" | "WorkPlanBids" | "WorkPlanBidGroups" | "WorkPlanRotations" | "WorkPlans" | "ScheduleBid" | "ScheduleBidGroup" | "ScheduleChangeConstraint" | "ScheduleChangeConstraintBulk" | "ScheduleChangeConstraintListing" | "ScheduleChangeConstraintWorkPlans" | "ShiftActivityRule" | "ShiftActivityRuleBulk" | "ShiftActivityRuleListing" | "ShiftActivityRuleWorkPlans" | "Opportunities" | "OpportunitySettings" | "OpportunitiesQuery" | "OpportunitiesEnrollmentsQuery" | "OpportunitiesExternalActivitiesQuery" | "OpportunitiesStatuses" | "OpportunitiesEnrollmentsStatuses" | "SchedulingPreferencesQuery" | "SchedulingPreferencesSettings" | "SchedulingPreferencesSchedulesQuery" | "SchedulingPreferencesSettingsQuery" | "DecisionMetrics";
    /** If specified, the list of business units belonging to the specified division will be returned */
    divisionId?: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitsParams {
  /** body */
  body: Schemas.CreateBusinessUnitRequest;
  query?: {
    /** Whether to include scheduling default message severities */
    includeSchedulingDefaultMessageSeverities?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitsDivisionviewsParams {
  query?: {
    /** The divisionIds to filter by. If omitted, will return business units in all divisions */
    divisionId?: string[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  query?: {
    /** Include to access additional data on the business unit */
    expand?: ("settings" | "settings.timeZone" | "settings.startDayOfWeek" | "settings.shortTermForecasting" | "settings.scheduling" | "settings.notifications.scheduling" | "settings.learning" | "settings.coaching")[];
    /** Whether to include scheduling default message severities */
    includeSchedulingDefaultMessageSeverities?: boolean;
  };
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** body */
  body: Schemas.UpdateBusinessUnitRequest;
  query?: {
    /** Whether to include scheduling default message severities */
    includeSchedulingDefaultMessageSeverities?: boolean;
  };
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivitycodesParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivitycodesParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateActivityCodeRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitActivitycodesBulkParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkUpdateActivityCodeRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivitycodeParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** The ID of the activity code to fetch */
  activityCodeId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitActivitycodeParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** The ID of the activity code to update */
  activityCodeId: string;
  /** body */
  body: Schemas.UpdateActivityCodeRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitActivitycodeParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  /** The ID of the activity code to delete */
  activityCodeId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query?: {
    /** Optionally filter by activity plan state */
    state?: "Active" | "Inactive";
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateActivityPlanRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplansJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan to fetch */
  activityPlanId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitActivityplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan to update */
  activityPlanId: string;
  /** body */
  body: Schemas.UpdateActivityPlanRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanDeletionsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan to delete */
  activityPlanId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanDeletionsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan associated with the deletion job */
  activityPlanId: string;
  /** The ID of the activity plan deletion job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan associated with the run job */
  activityPlanId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrencesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** body */
  body: Schemas.ActivityPlanDeletionOccurrenceIds;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrences deletion job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
  /** The ID of the activity plan occurrence deletion job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
  /** body */
  body: Schemas.ActivityPlanDeletionSessionIds;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
  /** The ID of the activity plan sessions deletion job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
  /** The ID of the activity plan occurrence session */
  sessionId: string;
  /** body */
  body: Schemas.ActivityPlanDeletionSessionUserIds;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan */
  activityPlanId: string;
  /** The ID of the activity plan occurrence */
  occurrenceId: string;
  /** The ID of the activity plan occurrence session */
  sessionId: string;
  /** The ID of the activity plan occurrence session users deletion job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanRunsJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan to run */
  activityPlanId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanRunsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the activity plan associated with the run job */
  activityPlanId: string;
  /** The ID of the activity plan run job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query: {
    /** The IDs of the adherence adjustments to fetch */
    adjustmentIds: string[];
  };
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.UpdateAdherenceAdjustmentsBulkRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query: {
    /** The IDs of the adherence adjustments to delete */
    adjustmentIds: string[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuQueryAdherenceAdjustmentsRequest;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** The page size for the listing. The maximum page size is 500. */
    pageSize?: string;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuQueryAdherenceAdjustmentsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the query job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateAdherenceAdjustmentsReasonCodeRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query: {
    /** The IDs of the reason codes to fetch */
    ids: string[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateAdherenceAdjustmentsReasonCodesBulkRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.UpdateAdherenceAdjustmentsReasonCodesBulkRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query: {
    /** The IDs of the reason codes to delete */
    ids: string[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the reason code to fetch */
  reasonCodeId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the reason code to update */
  reasonCodeId: string;
  /** body */
  body: Schemas.UpdateAdherenceAdjustmentsReasonCodeRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the reason code to delete */
  reasonCodeId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.UpdateBuAdherenceAdjustmentsSettingsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceExplanationsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.BuQueryAdherenceExplanationsRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAgentschedulesSearchParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuSearchAgentSchedulesRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitAlternativeshiftsSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.UpdateAlternativeShiftBuSettingsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitAlternativeshiftsTradesSearchParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.SearchAlternativeShiftTradesRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsTradesSearchJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsTradeParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the alternative shift trade */
  tradeId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecastParams {
  businessUnitId: string;
  /** weekDateId of forecast, format yyyy-MM-dd. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** forecastId of forecast */
  forecastId: string;
  query?: {
    /** Granularity to access staffing requirements data, defaults to weekly */
    granularity?: "weekly" | "monthly";
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecastForceregenerateParams {
  businessUnitId: string;
  /** weekDateId of forecast, format yyyy-MM-dd. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** forecastId of forecast */
  forecastId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CapacityPlanRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansBulkRemoveParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CapacityPlanDeleteRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansForecastUploadurlsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CapacityPlanForecastImportUploadRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitCapacityplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  /** body */
  body: Schemas.UpdateCapacityPlanRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanCopyParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  /** body */
  body: Schemas.CopyCapacityPlanRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanForecastParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  query?: {
    /** Granularity to access capacity plan forecast data, defaults to weekly */
    granularity?: "weekly" | "monthly";
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanRequirementGenerateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  query?: {
    /** Granularity to access staffing group data, defaults to weekly */
    granularity?: "weekly" | "monthly";
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  body: Schemas.CreateCapacityPlanStaffingGroupMetricChangeRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistoryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  query?: {
    /** The date to delete records that are created on or before this date in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    beforeDateId?: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistoryQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
  body: Schemas.QueryCapacityPlanStaffingGroupMetricChangeHistory;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanStaffingrequirementsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the capacity plan */
  capacityPlanId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitDecisionmetricsJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the update job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitDecisionmetricsUpdateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.DecisionMetricsUpdateJobRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitDecisionmetricsUpdateUploadurlParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.UploadUrlRequestBody;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitIntradayParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.IntradayPlanningGroupRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitIntradayPlanninggroupsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query: {
    /** yyyy-MM-dd date string interpreted in the configured business unit time zone. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    date: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.AggregatedExportJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The job ID */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.AggregatedExportJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The job ID */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.AggregatedExportSnapshotJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The job ID */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitManagementunitsParams {
  /** The ID of the business unit, or 'mine' for the business unit of the logged-in user. */
  businessUnitId: string;
  query?: {
    /** If specified, the list of management units for which the user is authorized to use the requested feature will be returned */
    feature?: "AgentHistoricalAdherence" | "AgentHistoricalAdherenceConformance" | "AgentSchedule" | "AgentAdherenceAdjustments" | "AgentTimeOffRequest" | "AgentWorkPlanBid" | "AgentScheduleBid" | "AgentScheduleChangeConstraint" | "AgentShiftActivityRule" | "AgentShiftTrade" | "AlternativeShift" | "Coaching" | "Learning" | "AgentUnavailableTimes" | "AgentSelfScheduleJob" | "AgentSelfScheduleOffers" | "AgentSelfScheduleQuery" | "AgentSelfScheduleActivityMove" | "SelfScheduleSettings" | "AgentSelfScheduleSettings" | "AgentOpportunitiesQuery" | "AgentOpportunitiesEnrollments" | "AgentOpportunitiesEnrollmentsStatuses" | "AgentOpportunitySettings" | "AgentSchedulingPreferencesQuery" | "AgentSchedulingPreferences" | "AgentSchedulingPreferencesSettings" | "ActivityCodes" | "ActivityPlans" | "ActivityPlanDeletionJob" | "ActivityPlanOccurrenceDeletionJob" | "ActivityPlanOccurrenceRunJob" | "ActivityPlanOccurrenceSessionDeletionJob" | "ActivityPlanOccurrenceSessionUsersDeletionJob" | "ActivityPlanSessionCreateJob" | "ActivityPlanSessionEditJob" | "ActivityPlanSummary" | "ActivityPlanRuleQuery" | "ActivityPlanRunJob" | "AdherenceAdjustmentsSettings" | "AdherenceAdjustmentsReasonCodes" | "AdherenceAdjustments" | "UnavailableTimes" | "Agents" | "BuActivityCodes" | "BusinessUnits" | "CapacityPlan" | "CapacityPlanForecast" | "CapacityPlanForecastInputs" | "CapacityPlanPerformancePrediction" | "ContinuousForecast" | "MainForecastDiagnostics" | "PredictionsForecastingScenarioJobs" | "PredictionsForecastingScenarios" | "HistoricalAdherence" | "HistoricalShrinkage" | "IntradayMonitoring" | "BuIntradayMonitoring" | "ManagementUnits" | "RealTimeAdherence" | "Schedules" | "BuSchedules" | "ServiceGoalTemplates" | "PlanningGroups" | "PlanningGroupsRoutePathsActuals" | "LongTermStaffing" | "ShiftTrading" | "ShortTermForecasts" | "BuShortTermForecasts" | "StaffingGroups" | "TimeOffPlans" | "TimeOffRequests" | "TimeOffLimits" | "WorkPlanBids" | "WorkPlanBidGroups" | "WorkPlanRotations" | "WorkPlans" | "ScheduleBid" | "ScheduleBidGroup" | "ScheduleChangeConstraint" | "ScheduleChangeConstraintBulk" | "ScheduleChangeConstraintListing" | "ScheduleChangeConstraintWorkPlans" | "ShiftActivityRule" | "ShiftActivityRuleBulk" | "ShiftActivityRuleListing" | "ShiftActivityRuleWorkPlans" | "Opportunities" | "OpportunitySettings" | "OpportunitiesQuery" | "OpportunitiesEnrollmentsQuery" | "OpportunitiesExternalActivitiesQuery" | "OpportunitiesStatuses" | "OpportunitiesEnrollmentsStatuses" | "SchedulingPreferencesQuery" | "SchedulingPreferencesSettings" | "SchedulingPreferencesSchedulesQuery" | "SchedulingPreferencesSettingsQuery" | "DecisionMetrics";
    /** If specified, the list of management units belonging to the specified division will be returned */
    divisionId?: string;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitMinimumstaffingSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitMinimumstaffingSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.MinimumStaffingRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkAddParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkAddOpportunitiesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkPublishParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkOpportunitiesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkRemoveParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkOpportunitiesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkStatusesUpdateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkOpportunitiesStatusUpdateRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsBulkStatusesUpdateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkOpportunityEnrollmentsStatusUpdateRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryOpportunityEnrollmentsRequest;
  query?: {
    /** List of resources to expand */
    expand?: "opportunities";
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesExternalactivitiesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BulkOpportunitiesExternalActivitiesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryOpportunitiesRequest;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitOpportunityParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the opportunity */
  opportunityId: string;
  query?: {
    /** List of resources to expand */
    expand?: "agentIds";
  };
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitOpportunityParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the opportunity */
  opportunityId: string;
  /** body */
  body: Schemas.PatchOpportunityRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitPlanninggroupsParams {
  /** The ID of the business unit. */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitPlanninggroupsParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** body */
  body: Schemas.CreatePlanningGroupRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitPlanninggroupParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of a planning group to fetch */
  planningGroupId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitPlanninggroupParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of a planning group to update */
  planningGroupId: string;
  /** body */
  body: Schemas.UpdatePlanningGroupRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitPlanninggroupParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of a planning group to delete */
  planningGroupId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The schedule bid to be created */
  body: Schemas.CreateScheduleBid;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidsEffectiveschedulesetsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryEffectiveScheduleSetsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid */
  bidId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid */
  bidId: string;
  /** The schedule bid to be updated */
  body: Schemas.UpdateScheduleBid;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulebidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid */
  bidId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidCopyParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid to copy */
  bidId: string;
  /** body */
  body: Schemas.CopyScheduleBid;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidGroupsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** body */
  body: Schemas.ScheduleBidGroupCreate;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupsSummaryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** Schedule Bid Group id */
  bidGroupId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** Schedule Bid Group id */
  bidGroupId: string;
  /** body */
  body: Schemas.ScheduleBidGroupUpdate;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulebidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** Schedule Bid Group id */
  bidGroupId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupPreferencesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** The ID of the schedule bid group */
  bidGroupId: string;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
    /** Include to fetch agents' preferences with priorities */
    expand?: "agentsScheduleBidPreferences.agentScheduleBidPreferencePriorities"[];
  };
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidGroupPreferencesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule bid associated with the bid groups */
  bidId: string;
  /** The ID of the schedule bid group */
  bidGroupId: string;
  /** body */
  body: Schemas.AgentsBidAssignedScheduleSetOverrideRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulerSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulerSettingsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuSchedulerSettingsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule run */
  runId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulingRunParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule run */
  runId: string;
  /** body */
  body: Schemas.PatchBuScheduleRunRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulingRunParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule run */
  runId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunResultParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the schedule run */
  runId: string;
  query: {
    /** The IDs of the management units for which to fetch the reschedule results */
    managementUnitIds: string[];
    /** The fields to expand. Omitting will return an empty response */
    expand: ("headcountForecast" | "generationResults" | "agentSchedules")[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitServicegoaltemplatesParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  query?: {
    /** Include to access additional data on the service goal template */
    expand?: "impactOverride"[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitServicegoaltemplatesParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateServiceGoalTemplate;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitServicegoaltemplateParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of a service goal template to fetch */
  serviceGoalTemplateId: string;
  query?: {
    /** Include to access additional data on the service goal template */
    expand?: "impactOverride"[];
  };
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitServicegoaltemplateParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of a service goal template to update */
  serviceGoalTemplateId: string;
  /** body */
  body: Schemas.UpdateServiceGoalTemplate;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitServicegoaltemplateParams {
  /** The ID of the business unit. */
  businessUnitId: string;
  /** The ID of the service goal template to delete */
  serviceGoalTemplateId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesEvaluateJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.EvaluateShiftTradeListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesEvaluateJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesQueryJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.QueryShiftTradeListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesQueryJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesStateBulkJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.BulkUpdateShiftTradeListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesStateBulkJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.SearchUnmatchedShiftTradeListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingWeeksSummaryJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The request body */
  body: Schemas.QueryWeekSummaryListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingWeeksSummaryJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitStaffinggroupsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query?: {
    /** The ID of the management unit to get management unit specific staffing groups */
    managementUnitId?: string;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.CreateStaffingGroupRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsPlanninggroupsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryPlanningGroupToStaffingGroupsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryUserStaffingGroupListRequest;
  query?: {
    /** Force the result of this operation to be sent via download service */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitStaffinggroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the staffing group to fetch */
  staffingGroupId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitStaffinggroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the staffing group to update */
  staffingGroupId: string;
  /** body */
  body: Schemas.UpdateStaffingGroupRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitStaffinggroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the staffing group to delete */
  staffingGroupId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query?: {
    /** The ID of the management unit to get management unit specific time-off limit objects */
    managementUnitId?: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuCreateTimeOffLimitRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitsValuesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryTimeOffLimitValuesRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit to fetch */
  timeOffLimitId: string;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitTimeofflimitParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit object to delete */
  timeOffLimitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitGranularityconversionParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit */
  timeOffLimitId: string;
  /** body */
  body: Schemas.BuConvertTimeOffLimitGranularityJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJobsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit */
  timeOffLimitId: string;
  query?: {
    /** Status to filter the list of jobs */
    statuses?: "Complete" | "Error" | "Processing";
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJobParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit */
  timeOffLimitId: string;
  /** The ID of the convert time off limit granularity job */
  jobId: string;
}

export interface WorkforceManagement_putWorkforcemanagementBusinessunitTimeofflimitValuesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit object to set values for */
  timeOffLimitId: string;
  /** body */
  body: Schemas.BuSetTimeOffLimitValuesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesImportParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit object to set limit values for */
  timeOffLimitId: string;
  /** body */
  body: Schemas.BuImportTimeOffLimitValuesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesImportUploadurlParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit object to set values for */
  timeOffLimitId: string;
  /** body */
  body: Schemas.BuTimeOffLimitValuesImportUploadUrlRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off limit */
  timeOffLimitId: string;
  /** body */
  body: Schemas.QueryTimeOffLimitValuesForGranularityRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeoffplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query?: {
    /** The ID of the management unit to get management unit specific staffing groups */
    managementUnitId?: string;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
    /** Include to access additional data for the time-off plans */
    expand?: "overrideDates"[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitTimeoffplansParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.BuCreateTimeOffPlanRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitTimeoffplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off plan to fetch */
  timeOffPlanId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitTimeoffplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off plan to update */
  timeOffPlanId: string;
  /** body */
  body: Schemas.BuUpdateTimeOffPlanRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitTimeoffplanParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the time-off plan to delete */
  timeOffPlanId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitUnavailabletimesSchedulesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryAgentScheduleUnavailableTimesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitUnavailabletimesSettingsQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** body */
  body: Schemas.QueryAvailabilityManagementUnitsSettingsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitUsersParams {
  /** The ID of the business unit */
  businessUnitId: string;
  query?: {
    /** The IDs of the management units for which to retrieve users */
    managementUnitIds?: string[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastsParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format or 'recent' (without quotes) to fetch recent forecasts */
  weekDateId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsGenerateParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.GenerateBuForecastRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsImportParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.WfmProcessUploadRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsImportUploadurlParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.UploadUrlRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
  query?: {
    /** Include to access additional data on the forecast */
    expand?: ("planningGroups" | "generationResults")[];
  };
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitWeekShorttermforecastParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastCopyParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast to copy */
  forecastId: string;
  /** body */
  body: Schemas.CopyBuForecastRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastDataParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
  query?: {
    /** The week number to fetch (for multi-week forecasts) */
    weekNumber?: number;
    /** Force the result of this operation to be sent via download service.  For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastGenerationresultsParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastLongtermforecastdataParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
  query?: {
    /** Force the result of this operation to be sent via download service.  For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastPlanninggroupsParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastStaffingrequirementParams {
  /** The ID of the business unit to which the forecast belongs */
  businessUnitId: string;
  /** The week start date of the forecast in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the forecast */
  forecastId: string;
  query?: {
    /** The week numbers to fetch (for multi-week forecasts) staffing requirements. Returns all week data if the list is not specified */
    weekNumbers?: string[];
    /** Expand to include minimum staffing values in (staffing requirement response or applied to base staffing requirement values) */
    expand?: ("results.planningGroupStaffingRequirements.minimumStaffPerInterval" | "results.planningGroupStaffingRequirements.effectiveStaffPerInterval")[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format, or 'recent' (without quotes) to get recent schedules */
  weekId: string;
  query?: {
    /** If weekId == 'recent', specify the earliest schedule start week date (inclusive) to include in the 'recent' range, in yyyy-MM-dd format. Ignored if weekId != 'recent'. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    earliestWeekDate?: string;
    /** If weekId == 'recent', specify the latest schedule start week date (inclusive) to include in the 'recent' range, in yyyy-MM-dd format. Ignored if weekId != 'recent'. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    latestWeekDate?: string;
    /** includeOnlyPublished */
    includeOnlyPublished?: boolean;
    /** expand */
    expand?: "shortTermForecast.description";
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** body */
  body: Schemas.BuCreateBlankScheduleRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesGenerateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** body */
  body: Schemas.BuGenerateScheduleRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesImportParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  body: Schemas.WfmProcessUploadRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesImportUploadurlParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** body */
  body: Schemas.UploadUrlRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  query?: {
    /** expand */
    expand?: "managementUnits.agents";
  };
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitWeekScheduleParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleAgentschedulesQueryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  /** body */
  body: Schemas.BuQueryAgentSchedulesRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleCopyParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule to copy */
  scheduleId: string;
  /** body */
  body: Schemas.BuCopyScheduleRequest;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleGenerationresultsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleHeadcountforecastParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  query?: {
    /** Whether to force the result to come via download url.  For testing purposes only */
    forceDownload?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleHistoryAgentParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  /** THe ID of the agent */
  agentId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsParams {
  /** The ID of the business unit to which the performance prediction belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format */
  weekId: string;
  /** The ID of the schedule the performance prediction belongs to */
  scheduleId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationsParams {
  /** The ID of the business unit to which the performance prediction belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format */
  weekId: string;
  /** The ID of the schedule the performance prediction belongs to */
  scheduleId: string;
  /** body */
  body: Schemas.WfmProcessUploadRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationsUploadurlParams {
  /** The ID of the business unit to which the performance prediction belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format */
  weekId: string;
  /** The ID of the schedule the performance prediction belongs to */
  scheduleId: string;
  /** body */
  body: Schemas.UploadUrlRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationParams {
  /** The ID of the business unit to which the performance prediction belongs */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format */
  weekId: string;
  /** The ID of the schedule the recalculation belongs to */
  scheduleId: string;
  /** The ID of the recalculation request */
  recalculationId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleRescheduleParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  /** body */
  body: Schemas.BuRescheduleRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleUpdateParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  /** body */
  body: Schemas.ProcessScheduleUpdateUploadRequest;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleUpdateUploadurlParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekId: string;
  /** The ID of the schedule */
  scheduleId: string;
  /** body */
  body: Schemas.UploadUrlRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidsParams {
  /** The ID of the business unit */
  businessUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid to be created */
  body: Schemas.CreateWorkPlanBid;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The id of the workplanbid */
  bidId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The id of the workplanbid */
  bidId: string;
  /** The work plan bid to be updated */
  body: Schemas.UpdateWorkPlanBid;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitWorkplanbidParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the work plan bid */
  bidId: string;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidCopyParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The ID of the work plan bid to copy */
  bidId: string;
  /** body */
  body: Schemas.CopyWorkPlanBid;
}

export interface WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidGroupsParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** body */
  body: Schemas.WorkPlanBidGroupCreate;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupsSummaryParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** Work Plan Bid Group id */
  bidGroupId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** Work Plan Bid Group id */
  bidGroupId: string;
  /** body */
  body: Schemas.WorkPlanBidGroupUpdate;
}

export interface WorkforceManagement_deleteWorkforcemanagementBusinessunitWorkplanbidGroupParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** Work Plan Bid Group id */
  bidGroupId: string;
}

export interface WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupPreferencesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** The ID of the work plan bid group */
  bidGroupId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidGroupPreferencesParams {
  /** The ID of the business unit */
  businessUnitId: string;
  /** The work plan bid id of the bid groups */
  bidId: string;
  /** The ID of the work plan bid group */
  bidGroupId: string;
  /** body */
  body: Schemas.AgentsBidAssignedWorkPlanOverrideRequest;
}

export interface WorkforceManagement_getWorkforcemanagementCalendarDataIcsParams {
  query: {
    /** The id of the ics-formatted calendar */
    calendarId: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementCalendarUrlIcsParams {
  query?: {
    /** A language tag (which is sometimes referred to as a "locale identifier") to use to localize default activity code names in the ics-formatted calendar */
    language?: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementHistoricaldataBulkRemoveJobsParams {
  /** body */
  body: Schemas.HistoricalImportDeleteFilesJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementHistoricaldataBulkRemoveJobParams {
  /** The job ID of the historical data delete request */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementHistoricaldataImportstatusJobIdParams {
  /** The job Id of the historical data import request */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementHistoricaldataValidateParams {
  /** body */
  body: Schemas.ValidationServiceRequest;
}

export interface WorkforceManagement_getWorkforcemanagementIntegrationsHrisTimeofftypesJobParams {
  /** The ID of the job. */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementIntegrationsHriTimeofftypesJobsParams {
  /** The ID of the HRIS integration for which time off types are queried. */
  hrisIntegrationId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitsParams {
  query?: {
    /** Deprecated, paging is not supported */
    pageSize?: number;
    /** Deprecated, paging is not supported */
    pageNumber?: number;
    /** Deprecated, expand settings on the single MU route */
    expand?: "details";
    /** If specified, the list of management units for which the user is authorized to use the requested feature will be returned */
    feature?: "AgentHistoricalAdherence" | "AgentHistoricalAdherenceConformance" | "AgentSchedule" | "AgentAdherenceAdjustments" | "AgentTimeOffRequest" | "AgentWorkPlanBid" | "AgentScheduleBid" | "AgentScheduleChangeConstraint" | "AgentShiftActivityRule" | "AgentShiftTrade" | "AlternativeShift" | "Coaching" | "Learning" | "AgentUnavailableTimes" | "AgentSelfScheduleJob" | "AgentSelfScheduleOffers" | "AgentSelfScheduleQuery" | "AgentSelfScheduleActivityMove" | "SelfScheduleSettings" | "AgentSelfScheduleSettings" | "AgentOpportunitiesQuery" | "AgentOpportunitiesEnrollments" | "AgentOpportunitiesEnrollmentsStatuses" | "AgentOpportunitySettings" | "AgentSchedulingPreferencesQuery" | "AgentSchedulingPreferences" | "AgentSchedulingPreferencesSettings" | "ActivityCodes" | "ActivityPlans" | "ActivityPlanDeletionJob" | "ActivityPlanOccurrenceDeletionJob" | "ActivityPlanOccurrenceRunJob" | "ActivityPlanOccurrenceSessionDeletionJob" | "ActivityPlanOccurrenceSessionUsersDeletionJob" | "ActivityPlanSessionCreateJob" | "ActivityPlanSessionEditJob" | "ActivityPlanSummary" | "ActivityPlanRuleQuery" | "ActivityPlanRunJob" | "AdherenceAdjustmentsSettings" | "AdherenceAdjustmentsReasonCodes" | "AdherenceAdjustments" | "UnavailableTimes" | "Agents" | "BuActivityCodes" | "BusinessUnits" | "CapacityPlan" | "CapacityPlanForecast" | "CapacityPlanForecastInputs" | "CapacityPlanPerformancePrediction" | "ContinuousForecast" | "MainForecastDiagnostics" | "PredictionsForecastingScenarioJobs" | "PredictionsForecastingScenarios" | "HistoricalAdherence" | "HistoricalShrinkage" | "IntradayMonitoring" | "BuIntradayMonitoring" | "ManagementUnits" | "RealTimeAdherence" | "Schedules" | "BuSchedules" | "ServiceGoalTemplates" | "PlanningGroups" | "PlanningGroupsRoutePathsActuals" | "LongTermStaffing" | "ShiftTrading" | "ShortTermForecasts" | "BuShortTermForecasts" | "StaffingGroups" | "TimeOffPlans" | "TimeOffRequests" | "TimeOffLimits" | "WorkPlanBids" | "WorkPlanBidGroups" | "WorkPlanRotations" | "WorkPlans" | "ScheduleBid" | "ScheduleBidGroup" | "ScheduleChangeConstraint" | "ScheduleChangeConstraintBulk" | "ScheduleChangeConstraintListing" | "ScheduleChangeConstraintWorkPlans" | "ShiftActivityRule" | "ShiftActivityRuleBulk" | "ShiftActivityRuleListing" | "ShiftActivityRuleWorkPlans" | "Opportunities" | "OpportunitySettings" | "OpportunitiesQuery" | "OpportunitiesEnrollmentsQuery" | "OpportunitiesExternalActivitiesQuery" | "OpportunitiesStatuses" | "OpportunitiesEnrollmentsStatuses" | "SchedulingPreferencesQuery" | "SchedulingPreferencesSettings" | "SchedulingPreferencesSchedulesQuery" | "SchedulingPreferencesSettingsQuery" | "DecisionMetrics";
    /** If specified, the list of management units belonging to the specified division will be returned */
    divisionId?: string;
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitsParams {
  /** body */
  body: Schemas.CreateManagementUnitApiRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitsDivisionviewsParams {
  query?: {
    /** The divisionIds to filter by. If omitted, will return all divisions */
    divisionId?: string[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  query?: {
    expand?: ("settings" | "settings.adherence" | "settings.timeOff" | "settings.scheduling" | "settings.shortTermForecasting" | "settings.shiftTrading")[];
  };
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.UpdateManagementUnitRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementManagementunitParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitActivitycodesParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitAdherenceParams {
  /** The ID of the management unit */
  managementUnitId: string;
  query?: {
    /** Force the result of this operation to be sent via download service.  For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitAgentsParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.UpdateMuAgentsRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitAgentsWorkplansBulkParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.UpdateMuAgentWorkPlansBatchRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitAgentsWorkplansQueryParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.GetAgentsWorkPlansRequest;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitAgentParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The agent id */
  agentId: string;
  query?: {
    /** Excludes all capabilities of the agent such as queues, languages, and skills */
    excludeCapabilities?: boolean;
    expand?: "workPlanOverrides"[];
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitAgentShifttradesParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The agent id */
  agentId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitAgentschedulesSearchParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.BuSearchAgentSchedulesRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitDecisionmetricsParams {
  /** The ID of the management unit */
  managementUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitHistoricaladherencequeryParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** body */
  body: Schemas.WfmHistoricalAdherenceQuery;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitMoveParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.MoveManagementUnitRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitSchedulesSearchParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.UserListScheduleRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitSelfscheduleSettingsParams {
  /** The ID of the management unit */
  managementUnitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitSelfscheduleSettingsParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** body */
  body: Schemas.SelfScheduleManagementUnitSettingsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitShifttradesMatchedParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitShifttradesUsersParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitShrinkageJobsParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** body */
  body: Schemas.WfmHistoricalShrinkageRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitTimeofflimitsParams {
  /** The ID of the management unit. */
  managementUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeofflimitsParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** body */
  body: Schemas.CreateTimeOffLimitRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeofflimitsValuesQueryParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** body */
  body: Schemas.QueryTimeOffLimitValuesRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitTimeofflimitParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The ID of the time off limit to fetch */
  timeOffLimitId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitTimeofflimitParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The id of time off limit object to update */
  timeOffLimitId: string;
  /** body */
  body: Schemas.UpdateTimeOffLimitRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementManagementunitTimeofflimitParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The ID of the time off limit object to delete */
  timeOffLimitId: string;
}

export interface WorkforceManagement_putWorkforcemanagementManagementunitTimeofflimitValuesParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The ID of the time off limit object to set values for */
  timeOffLimitId: string;
  /** body */
  body: Schemas.SetTimeOffLimitValuesRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitTimeoffplansParams {
  /** The ID of the management unit */
  managementUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffplansParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** body */
  body: Schemas.CreateTimeOffPlanRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitTimeoffplanParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** The ID of the time off plan to fetch */
  timeOffPlanId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitTimeoffplanParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** The ID of the time off plan to update */
  timeOffPlanId: string;
  /** body */
  body: Schemas.UpdateTimeOffPlanRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementManagementunitTimeoffplanParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** The ID of the time off plan to delete */
  timeOffPlanId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.CreateAdminTimeOffRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsEvaluateJobsParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** body */
  body: Schemas.EvaluateTimeOffRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsIntegrationstatusQueryParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** body */
  body: Schemas.QueryTimeOffIntegrationStatusRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsQueryParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.TimeOffRequestQueryBody;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsWaitlistpositionsQueryParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** body */
  body: Schemas.QueryWaitlistPositionsRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitTimeoffrequestUserIntegrationstatusParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The ID of the time off request. */
  timeOffRequestId: string;
  /** The ID of user to whom the time off request belongs. */
  userId: string;
  /** body */
  body: Schemas.SetTimeOffIntegrationStatusRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitUnavailabletimesSettingsParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** body */
  body: Schemas.UpdateManagementUnitsSettingsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitUsersParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffbalanceJobsParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** The ID of the user */
  userId: string;
  /** The request body */
  body: Schemas.TimeOffBalanceRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestsParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The userId to whom the Time Off Request applies. */
  userId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffrequestsEstimateParams {
  /** The ID of the management unit */
  managementUnitId: string;
  /** The id of the user for whom the time off request estimate is requested */
  userId: string;
  /** body */
  body: Schemas.EstimateAvailableTimeOffRequest;
  query?: {
    /** Limit response to the specified field */
    includeOnly?: "overrideDateType";
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The userId to whom the Time Off Request applies. */
  userId: string;
  /** Time Off Request Id */
  timeOffRequestId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitUserTimeoffrequestParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The id of the user the requested time off request belongs to */
  userId: string;
  /** The id of the time off request to update */
  timeOffRequestId: string;
  /** body */
  body: Schemas.AdminTimeOffRequestPatch;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffrequestTimeoffbalanceJobsParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The userId to whom the time off request applies. */
  userId: string;
  /** The time off request id. */
  timeOffRequestId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestTimeofflimitsParams {
  /** The ID of the management unit. */
  managementUnitId: string;
  /** The userId to whom the time off request applies. */
  userId: string;
  /** The ID of the time off request, which dates and activityCodeId determine limit values to retrieve */
  timeOffRequestId: string;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWeekShifttradesParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  query?: {
    /** Whether to evaluate the matches for violations */
    evaluateMatches?: boolean;
    /** Whether to include all shift trades with either the initiating shift or the receiving shift in the week */
    includeCrossWeekShifts?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.AddShiftTradeRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesSearchParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.SearchShiftTradesRequest;
  query?: {
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesStateBulkParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** body */
  body: Schemas.BulkShiftTradeStateUpdateRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification.  For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitWeekShifttradeParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the shift trade to update */
  tradeId: string;
  /** body */
  body: Schemas.PatchShiftTradeRequest;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradeMatchParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The start week date of the initiating shift in yyyy-MM-dd format. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
  weekDateId: string;
  /** The ID of the shift trade to update */
  tradeId: string;
  /** body */
  body: Schemas.MatchShiftTradeRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWeekSchedulesParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. */
  weekId: string;
  query?: {
    /** Return only published schedules */
    includeOnlyPublished?: boolean;
    /** The start date of the earliest week to query in yyyy-MM-dd format */
    earliestWeekDate?: string;
    /** The start date of the latest week to query in yyyy-MM-dd format */
    latestWeekDate?: string;
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWeekScheduleParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** First day of schedule week in yyyy-MM-dd format. */
  weekId: string;
  /** The ID of the schedule to fetch */
  scheduleId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: "generationResults" | "headcountForecast";
    /** Force the result of this operation to be sent via download service.  For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWorkplanrotationsParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  query?: {
    expand?: "agents"[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWorkplanrotationsParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.AddWorkPlanRotationRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWorkplanrotationParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan rotation to fetch */
  workPlanRotationId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitWorkplanrotationParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan rotation to update */
  workPlanRotationId: string;
  /** body */
  body: Schemas.UpdateWorkPlanRotationRequest;
}

export interface WorkforceManagement_deleteWorkforcemanagementManagementunitWorkplanrotationParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan rotation to be deleted */
  workPlanRotationId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWorkplanrotationCopyParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan rotation to create a copy */
  workPlanRotationId: string;
  /** body */
  body: Schemas.CopyWorkPlanRotationRequest;
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWorkplansParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  query?: {
    /** Include to access additional data on the work plans */
    expand?: ("agentCount" | "agents" | "optionalDays" | "shifts" | "shiftStartVariances" | "details")[];
    /** Exclude specific data on the work plans from the response */
    exclude?: "shifts.activities"[];
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWorkplansParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** body */
  body: Schemas.CreateWorkPlan;
  query?: {
    /** Allows to create work plan even if the validation result is invalid */
    validationMode?: "Ignore";
  };
}

export interface WorkforceManagement_getWorkforcemanagementManagementunitWorkplanParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan to fetch */
  workPlanId: string;
  query?: {
    /** limit response to the specified fields */
    includeOnly?: ("agentCount" | "agents" | "optionalDays" | "shifts" | "shiftStartVariances")[];
  };
}

export interface WorkforceManagement_patchWorkforcemanagementManagementunitWorkplanParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan to update */
  workPlanId: string;
  /** body */
  body: Schemas.WorkPlan;
  query?: {
    /** Allows to update work plan even if validation result is invalid */
    validationMode?: "Ignore";
  };
}

export interface WorkforceManagement_deleteWorkforcemanagementManagementunitWorkplanParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan to delete */
  workPlanId: string;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWorkplanCopyParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan to create a copy */
  workPlanId: string;
  /** body */
  body: Schemas.CopyWorkPlan;
}

export interface WorkforceManagement_postWorkforcemanagementManagementunitWorkplanValidateParams {
  /** The ID of the management unit, or 'mine' for the management unit of the logged-in user. */
  managementUnitId: string;
  /** The ID of the work plan to validate. For new work plan, use the word 'new' for the ID. */
  workPlanId: string;
  /** body */
  body: Schemas.WorkPlanValidationRequest;
  query?: {
    expand?: "messages"[];
  };
}

export interface WorkforceManagement_postWorkforcemanagementNotificationsUpdateParams {
  /** body */
  body: Schemas.UpdateNotificationsRequest;
}

export interface WorkforceManagement_getWorkforcemanagementSchedulebidPreferenceParams {
  /** The ID of the schedule bid */
  bidId: string;
}

export interface WorkforceManagement_putWorkforcemanagementSchedulebidPreferenceParams {
  /** The ID of the schedule bid */
  bidId: string;
  /** body */
  body: Schemas.UpdateAgentScheduleBiddingPreference;
}

export interface WorkforceManagement_getWorkforcemanagementSchedulebidSchedulesetsParams {
  /** The ID of the schedule bid */
  bidId: string;
}

export interface WorkforceManagement_postWorkforcemanagementSchedulesParams {
  /** body */
  body?: Schemas.CurrentUserScheduleRequestBody;
}

export interface WorkforceManagement_getWorkforcemanagementSchedulingjobParams {
  /** The id of the scheduling job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementSelfscheduleActivitymoveParams {
  /** The ID of the activity move */
  activityMoveId: string;
}

export interface WorkforceManagement_postWorkforcemanagementSelfscheduleJobsParams {
  /** The request body */
  body: Schemas.SelfScheduleJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementSelfscheduleJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementSelfscheduleOffersJobsParams {
  /** The request body */
  body: Schemas.SelfScheduleOffersJobRequest;
}

export interface WorkforceManagement_getWorkforcemanagementSelfscheduleOffersJobParams {
  /** The ID of the offer job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementShifttradingTradesJobsParams {
  /** The request body */
  body: Schemas.AddShiftTradeJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementShifttradingTradesJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementShifttradingTradesMineQueryJobsParams {
  /** The request body */
  body: Schemas.QueryAgentShiftTradeListJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
    /** Force the result of this operation to be sent via download service. For testing/app development purposes */
    forceDownloadService?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementShifttradingTradesMineQueryJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementShifttradingTradeJobsParams {
  /** The ID of the shift trade to update */
  tradeId: string;
  /** The request body */
  body: Schemas.UpdateShiftTradeJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementShifttradingTradeJobParams {
  /** The ID of the shift trade to update */
  tradeId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementShifttradingTradeMatchJobsParams {
  /** The ID of the shift trade to match */
  tradeId: string;
  /** The request body */
  body: Schemas.MatchShiftTradeJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementShifttradingTradeMatchJobParams {
  /** The ID of the shift trade to update */
  tradeId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementShifttradingTradeStateJobsParams {
  /** The ID of the shift trade to update state */
  tradeId: string;
  /** The request body */
  body: Schemas.UpdateShiftTradeStateJobRequest;
  query?: {
    /** Force the result of this operation to be sent asynchronously via notification. For testing/app development purposes */
    forceAsync?: boolean;
  };
}

export interface WorkforceManagement_getWorkforcemanagementShifttradingTradeStateJobParams {
  /** The ID of the shift trade to update */
  tradeId: string;
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementShrinkageJobParams {
  /** jobId */
  jobId: string;
}

export interface WorkforceManagement_getWorkforcemanagementTeamAdherenceParams {
  /** The ID of the team */
  teamId: string;
}

export interface WorkforceManagement_postWorkforcemanagementTeamAdherenceHistoricalParams {
  /** The ID of the team */
  teamId: string;
  /** body */
  body: Schemas.WfmHistoricalAdherenceQueryForTeams;
}

export interface WorkforceManagement_postWorkforcemanagementTeamShrinkageJobsParams {
  /** The ID of the team */
  teamId: string;
  /** body */
  body: Schemas.WfmHistoricalShrinkageTeamsRequest;
}

export interface WorkforceManagement_postWorkforcemanagementTimeoffbalanceJobsParams {
  /** The request body */
  body: Schemas.TimeOffBalanceRequest;
}

export interface WorkforceManagement_getWorkforcemanagementTimeoffbalanceJobParams {
  /** The ID of the job. */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementTimeofflimitsAvailableQueryParams {
  /** body */
  body: Schemas.AvailableTimeOffRequest;
}

export interface WorkforceManagement_postWorkforcemanagementTimeoffrequestsParams {
  /** body */
  body: Schemas.CreateAgentTimeOffRequest;
}

export interface WorkforceManagement_postWorkforcemanagementTimeoffrequestsEstimateParams {
  /** body */
  body: Schemas.EstimateAvailableTimeOffRequest;
  query?: {
    /** Limit response to the specified field */
    includeOnly?: "overrideDateType";
  };
}

export interface WorkforceManagement_getWorkforcemanagementTimeoffrequestsEvaluateJobParams {
  /** The job id. */
  jobId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementTimeoffrequestsEvaluateJobStatusParams {
  /** The job id. */
  jobId: string;
  /** The request body */
  body: Schemas.UpdateEvaluateTimeOffJobStatus;
}

export interface WorkforceManagement_postWorkforcemanagementTimeoffrequestsIntegrationstatusQueryParams {
  /** body */
  body: Schemas.CurrentUserTimeOffIntegrationStatusRequest;
}

export interface WorkforceManagement_getWorkforcemanagementTimeoffrequestParams {
  /** The ID of the time off request */
  timeOffRequestId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementTimeoffrequestParams {
  /** The ID of the time off request */
  timeOffRequestId: string;
  /** body */
  body: Schemas.AgentTimeOffRequestPatch;
}

export interface WorkforceManagement_getWorkforcemanagementTimeoffrequestWaitlistpositionsParams {
  /** The ID of the time off request */
  timeOffRequestId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementUnavailabletimesParams {
  /** body */
  body: Schemas.UpdateUnavailableTimesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementUnavailabletimesQueryParams {
  /** body */
  body: Schemas.QueryAgentUnavailableTimesRequest;
}

export interface WorkforceManagement_postWorkforcemanagementUnavailabletimesValidationJobsParams {
  /** body */
  body: Schemas.ValidateAgentUnavailableTimesRequest;
}

export interface WorkforceManagement_getWorkforcemanagementUnavailabletimesValidationJobParams {
  /** The ID of the job */
  jobId: string;
}

export interface WorkforceManagement_postWorkforcemanagementUsersActivityParams {
  /** Request body */
  body: Schemas.UsersActivityRequest;
}

export interface WorkforceManagement_patchWorkforcemanagementUsersWorkplanbidranksBulkParams {
  /** Users */
  body: Schemas.WorkPlanBidRanks[];
}

export interface WorkforceManagement_getWorkforcemanagementUserWorkplanbidranksParams {
  /** The userId to whom the work plan bid ranks apply. */
  userId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementUserWorkplanbidranksParams {
  /** The userId to whom the work plan bid ranks apply. */
  userId: string;
  /** body */
  body: Schemas.WorkPlanBidRanks;
}

export interface WorkforceManagement_getWorkforcemanagementWorkplanbidPreferencesParams {
  /** The ID of the work plan bid */
  bidId: string;
}

export interface WorkforceManagement_patchWorkforcemanagementWorkplanbidPreferencesParams {
  /** The ID of the work plan bid */
  bidId: string;
  /** body */
  body: Schemas.UpdateAgentWorkPlanBiddingPreference;
}

export interface WorkforceManagement_getWorkforcemanagementWorkplanbidWorkplansParams {
  /** The ID of the work plan bid */
  bidId: string;
}

/**
 * Workforce Management API (397 operations).
 * Adherence, Schedules, Forecasts, Intraday Monitoring, Time Off Requests, Configuration
 * @see https://developer.genesys.cloud/useragentman/workforcemanagement/
 */
export class WorkforceManagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of UserScheduleAdherence records for the requested users
   *
   * `GET /api/v2/workforcemanagement/adherence`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:realtimeAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence
   */
  async getWorkforcemanagementAdherence(params: WorkforceManagement_getWorkforcemanagementAdherenceParams, options?: RequestOptions): Promise<Schemas.UserScheduleAdherence[]> {
    return this.http.request<Schemas.UserScheduleAdherence[]>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Submit an adherence adjustment for the current user
   *
   * `POST /api/v2/workforcemanagement/adherence/adjustments`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentAdherenceAdjustments:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments
   */
  async postWorkforcemanagementAdherenceAdjustments(params: WorkforceManagement_postWorkforcemanagementAdherenceAdjustmentsParams, options?: RequestOptions): Promise<Schemas.CurrentAgentAdherenceAdjustment> {
    return this.http.request<Schemas.CurrentAgentAdherenceAdjustment>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/adherence/adjustments",
      body: params.body,
    });
  }

  /**
   * Query adherence adjustments for the current user
   *
   * `POST /api/v2/workforcemanagement/adherence/adjustments/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAdherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments-query
   */
  async postWorkforcemanagementAdherenceAdjustmentsQuery(params: WorkforceManagement_postWorkforcemanagementAdherenceAdjustmentsQueryParams, options?: RequestOptions): Promise<Schemas.CurrentAgentCursorAdherenceAdjustmentsListing> {
    return this.http.request<Schemas.CurrentAgentCursorAdherenceAdjustmentsListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/adherence/adjustments/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an adherence adjustment for the current user
   *
   * `GET /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAdherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
   */
  async getWorkforcemanagementAdherenceAdjustment(params: WorkforceManagement_getWorkforcemanagementAdherenceAdjustmentParams, options?: RequestOptions): Promise<Schemas.CurrentAgentAdherenceAdjustment> {
    return this.http.request<Schemas.CurrentAgentAdherenceAdjustment>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}",
      pathParams: { adjustmentId: params.adjustmentId },
    });
  }

  /**
   * Update an adherence adjustment for the current user
   *
   * `PATCH /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentAdherenceAdjustments:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
   */
  async patchWorkforcemanagementAdherenceAdjustment(params: WorkforceManagement_patchWorkforcemanagementAdherenceAdjustmentParams, options?: RequestOptions): Promise<Schemas.CurrentAgentAdherenceAdjustment> {
    return this.http.request<Schemas.CurrentAgentAdherenceAdjustment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}",
      pathParams: { adjustmentId: params.adjustmentId },
      body: params.body,
    });
  }

  /**
   * Delete an adherence adjustment for the current user
   *
   * `DELETE /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentAdherenceAdjustments:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
   */
  async deleteWorkforcemanagementAdherenceAdjustment(params: WorkforceManagement_deleteWorkforcemanagementAdherenceAdjustmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}",
      pathParams: { adjustmentId: params.adjustmentId },
    });
  }

  /**
   * Submit an adherence explanation for the current user
   *
   * `POST /api/v2/workforcemanagement/adherence/explanations`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentAdherenceExplanation:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations
   */
  async postWorkforcemanagementAdherenceExplanations(params: WorkforceManagement_postWorkforcemanagementAdherenceExplanationsParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationAsyncResponse> {
    return this.http.request<Schemas.AdherenceExplanationAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/adherence/explanations",
      body: params.body,
    });
  }

  /**
   * Query the status of an adherence explanation operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations-jobs--jobId-
   */
  async getWorkforcemanagementAdherenceExplanationsJob(params: WorkforceManagement_getWorkforcemanagementAdherenceExplanationsJobParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationJob> {
    return this.http.request<Schemas.AdherenceExplanationJob>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query adherence explanations for the current user
   *
   * `POST /api/v2/workforcemanagement/adherence/explanations/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAdherenceExplanation:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations-query
   */
  async postWorkforcemanagementAdherenceExplanationsQuery(params: WorkforceManagement_postWorkforcemanagementAdherenceExplanationsQueryParams, options?: RequestOptions): Promise<Schemas.QueryAdherenceExplanationsResponse> {
    return this.http.request<Schemas.QueryAdherenceExplanationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/adherence/explanations/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an adherence explanation for the current user
   *
   * `GET /api/v2/workforcemanagement/adherence/explanations/{explanationId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAdherenceExplanation:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations--explanationId-
   */
  async getWorkforcemanagementAdherenceExplanation(params: WorkforceManagement_getWorkforcemanagementAdherenceExplanationParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationResponse> {
    return this.http.request<Schemas.AdherenceExplanationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence/explanations/{explanationId}",
      pathParams: { explanationId: params.explanationId },
    });
  }

  /**
   * Request a historical adherence report in bulk
   *
   * `POST /api/v2/workforcemanagement/adherence/historical/bulk`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:historicalAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-historical-bulk
   */
  async postWorkforcemanagementAdherenceHistoricalBulk(params: WorkforceManagement_postWorkforcemanagementAdherenceHistoricalBulkParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalAdherenceBulkResponse> {
    return this.http.request<Schemas.WfmHistoricalAdherenceBulkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/adherence/historical/bulk",
      body: params.body,
    });
  }

  /**
   * Request to fetch the status of the historical adherence bulk job. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-bulk-jobs--jobId-
   */
  async getWorkforcemanagementAdherenceHistoricalBulkJob(params: WorkforceManagement_getWorkforcemanagementAdherenceHistoricalBulkJobParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalAdherenceBulkResponse> {
    return this.http.request<Schemas.WfmHistoricalAdherenceBulkResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query the status of a historical adherence request operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/adherence/historical/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:historicalAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-jobs--jobId-
   */
  async getWorkforcemanagementAdherenceHistoricalJob(params: WorkforceManagement_getWorkforcemanagementAdherenceHistoricalJobParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalAdherenceResponse> {
    return this.http.request<Schemas.WfmHistoricalAdherenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/adherence/historical/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Move agents in and out of management unit
   *
   * `POST /api/v2/workforcemanagement/agents`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents
   */
  async postWorkforcemanagementAgents(params: WorkforceManagement_postWorkforcemanagementAgentsParams, options?: RequestOptions): Promise<Schemas.MoveAgentsResponse> {
    return this.http.request<Schemas.MoveAgentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents",
      body: params.body,
    });
  }

  /**
   * Query integrations for agents
   *
   * `POST /api/v2/workforcemanagement/agents/integrations/hris/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-integrations-hris-query
   */
  async postWorkforcemanagementAgentsIntegrationsHrisQuery(params: WorkforceManagement_postWorkforcemanagementAgentsIntegrationsHrisQueryParams, options?: RequestOptions): Promise<Schemas.AgentsIntegrationsListing> {
    return this.http.request<Schemas.AgentsIntegrationsListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/integrations/hris/query",
      body: params.body,
    });
  }

  /**
   * Request an agent historical adherence report
   *
   * The maximum supported range for historical adherence queries is 31 days, or 7 days when the expand query parameter includes any of the following: exceptionInfo, actuals, scheduledActivities
   *
   * `POST /api/v2/workforcemanagement/agents/me/adherence/historical/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentHistoricalAdherence:view, wfm:agentHistoricalAdherenceConformance:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-adherence-historical-jobs
   */
  async postWorkforcemanagementAgentsMeAdherenceHistoricalJobs(params: WorkforceManagement_postWorkforcemanagementAgentsMeAdherenceHistoricalJobsParams = {}, options?: RequestOptions): Promise<Schemas.WfmAgentHistoricalAdherenceResponse> {
    return this.http.request<Schemas.WfmAgentHistoricalAdherenceResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/me/adherence/historical/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Request to fetch the status of the agent adherence job. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-adherence-historical-jobs--jobId-
   */
  async getWorkforcemanagementAgentsMeAdherenceHistoricalJob(params: WorkforceManagement_getWorkforcemanagementAgentsMeAdherenceHistoricalJobParams, options?: RequestOptions): Promise<Schemas.WfmAgentHistoricalAdherenceResponse> {
    return this.http.request<Schemas.WfmAgentHistoricalAdherenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get the management unit to which the currently logged in agent belongs
   *
   * `GET /api/v2/workforcemanagement/agents/me/managementunit`
   * OAuth Scopes: coaching, workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-managementunit
   */
  async getWorkforcemanagementAgentsMeManagementunit(options?: RequestOptions): Promise<Schemas.AgentManagementUnitReference> {
    return this.http.request<Schemas.AgentManagementUnitReference>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/agents/me/managementunit",
    });
  }

  /**
   * Get agent possible work shifts for requested time frame
   *
   * `POST /api/v2/workforcemanagement/agents/me/possibleworkshifts`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentPossibleWorkShifts:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-possibleworkshifts
   */
  async postWorkforcemanagementAgentsMePossibleworkshifts(params: WorkforceManagement_postWorkforcemanagementAgentsMePossibleworkshiftsParams, options?: RequestOptions): Promise<Schemas.AgentPossibleWorkShiftsResponse> {
    return this.http.request<Schemas.AgentPossibleWorkShiftsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/me/possibleworkshifts",
      body: params.body,
    });
  }

  /**
   * Bulk add enrollments to opportunities for the authenticated agent
   *
   * Allows an agent to enroll in opportunities. This endpoint can return partial success.
   *
   * `POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentOpportunitiesEnrollments:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-add
   */
  async postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkAdd(params: WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkAddParams, options?: RequestOptions): Promise<Schemas.AgentBulkAddOpportunityEnrollmentsResponse> {
    return this.http.request<Schemas.AgentBulkAddOpportunityEnrollmentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add",
      body: params.body,
    });
  }

  /**
   * Bulk update enrollment status for the authenticated agent
   *
   * Allows an agent to update the status of their enrollments (e.g. withdraw). Returns partial success if some enrollments cannot be updated.
   *
   * `POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentOpportunitiesEnrollmentsStatuses:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-statuses-update
   */
  async postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkStatusesUpdate(params: WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesEnrollmentsBulkStatusesUpdateParams, options?: RequestOptions): Promise<Schemas.AgentBulkStatusUpdateOpportunityEnrollmentsResponse> {
    return this.http.request<Schemas.AgentBulkStatusUpdateOpportunityEnrollmentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update",
      body: params.body,
    });
  }

  /**
   * Query opportunities for the authenticated agent
   *
   * Queries within the specified date range. Each opportunity includes the agent's enrollment details if they have enrolled.
   *
   * `POST /api/v2/workforcemanagement/agents/opportunities/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentOpportunitiesQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-query
   */
  async postWorkforcemanagementAgentsOpportunitiesQuery(params: WorkforceManagement_postWorkforcemanagementAgentsOpportunitiesQueryParams, options?: RequestOptions): Promise<Schemas.AgentQueryOpportunitiesResponse> {
    return this.http.request<Schemas.AgentQueryOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/opportunities/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Submit an adherence adjustment on behalf of the requested agent
   *
   * `POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustments:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments
   */
  async postWorkforcemanagementAgentAdherenceAdjustments(params: WorkforceManagement_postWorkforcemanagementAgentAdherenceAdjustmentsParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustment> {
    return this.http.request<Schemas.AdherenceAdjustment>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Query adherence adjustments for the requested agent
   *
   * `POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments-query
   */
  async postWorkforcemanagementAgentAdherenceAdjustmentsQuery(params: WorkforceManagement_postWorkforcemanagementAgentAdherenceAdjustmentsQueryParams, options?: RequestOptions): Promise<Schemas.CursorAdherenceAdjustmentsListing> {
    return this.http.request<Schemas.CursorAdherenceAdjustmentsListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query",
      pathParams: { agentId: params.agentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an adherence adjustment for the requested agent
   *
   * `GET /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
   */
  async getWorkforcemanagementAgentAdherenceAdjustment(params: WorkforceManagement_getWorkforcemanagementAgentAdherenceAdjustmentParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustment> {
    return this.http.request<Schemas.AdherenceAdjustment>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}",
      pathParams: { agentId: params.agentId, adjustmentId: params.adjustmentId },
    });
  }

  /**
   * Update an adherence adjustment for the requested agent
   *
   * `PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustments:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
   */
  async patchWorkforcemanagementAgentAdherenceAdjustment(params: WorkforceManagement_patchWorkforcemanagementAgentAdherenceAdjustmentParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustment> {
    return this.http.request<Schemas.AdherenceAdjustment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}",
      pathParams: { agentId: params.agentId, adjustmentId: params.adjustmentId },
      body: params.body,
    });
  }

  /**
   * Delete an adherence adjustment for the requested agent
   *
   * `DELETE /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustments:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
   */
  async deleteWorkforcemanagementAgentAdherenceAdjustment(params: WorkforceManagement_deleteWorkforcemanagementAgentAdherenceAdjustmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}",
      pathParams: { agentId: params.agentId, adjustmentId: params.adjustmentId },
    });
  }

  /**
   * Add an adherence explanation for the requested user
   *
   * `POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceExplanation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations
   */
  async postWorkforcemanagementAgentAdherenceExplanations(params: WorkforceManagement_postWorkforcemanagementAgentAdherenceExplanationsParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationAsyncResponse> {
    return this.http.request<Schemas.AdherenceExplanationAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Query adherence explanations for the given agent across a specified range
   *
   * `POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceExplanation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations-query
   */
  async postWorkforcemanagementAgentAdherenceExplanationsQuery(params: WorkforceManagement_postWorkforcemanagementAgentAdherenceExplanationsQueryParams, options?: RequestOptions): Promise<Schemas.AgentQueryAdherenceExplanationsResponse> {
    return this.http.request<Schemas.AgentQueryAdherenceExplanationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query",
      pathParams: { agentId: params.agentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an adherence explanation
   *
   * `GET /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceExplanation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
   */
  async getWorkforcemanagementAgentAdherenceExplanation(params: WorkforceManagement_getWorkforcemanagementAgentAdherenceExplanationParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationResponse> {
    return this.http.request<Schemas.AdherenceExplanationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}",
      pathParams: { agentId: params.agentId, explanationId: params.explanationId },
    });
  }

  /**
   * Update an adherence explanation
   *
   * `PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceExplanation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
   */
  async patchWorkforcemanagementAgentAdherenceExplanation(params: WorkforceManagement_patchWorkforcemanagementAgentAdherenceExplanationParams, options?: RequestOptions): Promise<Schemas.AdherenceExplanationAsyncResponse> {
    return this.http.request<Schemas.AdherenceExplanationAsyncResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}",
      pathParams: { agentId: params.agentId, explanationId: params.explanationId },
      body: params.body,
    });
  }

  /**
   * Update integrations for agent
   *
   * `PUT /api/v2/workforcemanagement/agents/{agentId}/integrations/hris`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-agents--agentId--integrations-hris
   */
  async putWorkforcemanagementAgentIntegrationsHris(params: WorkforceManagement_putWorkforcemanagementAgentIntegrationsHrisParams, options?: RequestOptions): Promise<Schemas.AgentIntegrationsResponse> {
    return this.http.request<Schemas.AgentIntegrationsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/workforcemanagement/agents/{agentId}/integrations/hris",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Get the management unit to which the agent belongs
   *
   * `GET /api/v2/workforcemanagement/agents/{agentId}/managementunit`
   * OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
   * Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--managementunit
   */
  async getWorkforcemanagementAgentManagementunit(params: WorkforceManagement_getWorkforcemanagementAgentManagementunitParams, options?: RequestOptions): Promise<Schemas.AgentManagementUnitReference> {
    return this.http.request<Schemas.AgentManagementUnitReference>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/agents/{agentId}/managementunit",
      pathParams: { agentId: params.agentId },
    });
  }

  /**
   * Update unavailable times for the requested agent
   *
   * Large requests will be partitioned into multiple internal processing batches. Validation will occur against each internal batch independently rather than against the final combined state represented by the entire request
   *
   * `PATCH /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:unavailableTimes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--unavailabletimes
   */
  async patchWorkforcemanagementAgentUnavailabletimes(params: WorkforceManagement_patchWorkforcemanagementAgentUnavailabletimesParams, options?: RequestOptions): Promise<Schemas.BulkUpdateAgentUnavailableTimesResponse> {
    return this.http.request<Schemas.BulkUpdateAgentUnavailableTimesResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Get agent unavailable times
   *
   * `POST /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:unavailableTimes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--unavailabletimes-query
   */
  async postWorkforcemanagementAgentUnavailabletimesQuery(params: WorkforceManagement_postWorkforcemanagementAgentUnavailabletimesQueryParams, options?: RequestOptions): Promise<Schemas.UnavailableTimeListing> {
    return this.http.request<Schemas.UnavailableTimeListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Fetch agent schedules for the logged in user's management unit
   *
   * `POST /api/v2/workforcemanagement/agentschedules/managementunits/mine`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentManagementUnitSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-managementunits-mine
   */
  async postWorkforcemanagementAgentschedulesManagementunitsMine(params: WorkforceManagement_postWorkforcemanagementAgentschedulesManagementunitsMineParams, options?: RequestOptions): Promise<Schemas.AgentMuQueryResponse> {
    return this.http.request<Schemas.AgentMuQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agentschedules/managementunits/mine",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get published schedule for the current user
   *
   * `POST /api/v2/workforcemanagement/agentschedules/mine`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-mine
   */
  async postWorkforcemanagementAgentschedulesMine(params: WorkforceManagement_postWorkforcemanagementAgentschedulesMineParams, options?: RequestOptions): Promise<Schemas.BuCurrentAgentScheduleSearchResponse> {
    return this.http.request<Schemas.BuCurrentAgentScheduleSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/agentschedules/mine",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Request a list of alternative shift offers for a given schedule
   *
   * `POST /api/v2/workforcemanagement/alternativeshifts/offers/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-jobs
   */
  async postWorkforcemanagementAlternativeshiftsOffersJobs(params: WorkforceManagement_postWorkforcemanagementAlternativeshiftsOffersJobsParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftAsyncResponse> {
    return this.http.request<Schemas.AlternativeShiftAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/alternativeshifts/offers/jobs",
      body: params.body,
    });
  }

  /**
   * Query the status of an alternative shift offers operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-jobs--jobId-
   */
  async getWorkforcemanagementAlternativeshiftsOffersJob(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsOffersJobParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftJobResponse> {
    return this.http.request<Schemas.AlternativeShiftJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Request a search of alternative shift offers for a given shift
   *
   * `POST /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs
   */
  async postWorkforcemanagementAlternativeshiftsOffersSearchJobs(params: WorkforceManagement_postWorkforcemanagementAlternativeshiftsOffersSearchJobsParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftAsyncResponse> {
    return this.http.request<Schemas.AlternativeShiftAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs",
      body: params.body,
    });
  }

  /**
   * Query the status of an alternative shift search offers operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs--jobId-
   */
  async getWorkforcemanagementAlternativeshiftsOffersSearchJob(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsOffersSearchJobParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftJobResponse> {
    return this.http.request<Schemas.AlternativeShiftJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get alternative shifts settings from the current logged in agent’s business unit
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-settings
   */
  async getWorkforcemanagementAlternativeshiftsSettings(options?: RequestOptions): Promise<Schemas.AlternativeShiftBuSettingsResponse> {
    return this.http.request<Schemas.AlternativeShiftBuSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/settings",
    });
  }

  /**
   * Get a list of my alternative shifts trades
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/trades`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades
   */
  async getWorkforcemanagementAlternativeshiftsTrades(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesParams = {}, options?: RequestOptions): Promise<Schemas.ListAlternativeShiftTradesResponse> {
    return this.http.request<Schemas.ListAlternativeShiftTradesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create my alternative shift trade using an existing offer's jobId
   *
   * `POST /api/v2/workforcemanagement/alternativeshifts/trades`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-trades
   */
  async postWorkforcemanagementAlternativeshiftsTrades(params: WorkforceManagement_postWorkforcemanagementAlternativeshiftsTradesParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftTradeResponse> {
    return this.http.request<Schemas.AlternativeShiftTradeResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades",
      body: params.body,
    });
  }

  /**
   * Query the status of an alternative shift trades operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-jobs--jobId-
   */
  async getWorkforcemanagementAlternativeshiftsTradesJob(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesJobParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftJobResponse> {
    return this.http.request<Schemas.AlternativeShiftJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Bulk update alternative shift trade states
   *
   * `PATCH /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:alternativeShift:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs
   */
  async patchWorkforcemanagementAlternativeshiftsTradesStateJobs(params: WorkforceManagement_patchWorkforcemanagementAlternativeshiftsTradesStateJobsParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftAsyncResponse> {
    return this.http.request<Schemas.AlternativeShiftAsyncResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs",
      body: params.body,
    });
  }

  /**
   * Query the status of an alternative shift trade state operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:alternativeShift:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs--jobId-
   */
  async getWorkforcemanagementAlternativeshiftsTradesStateJob(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradesStateJobParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftJobResponse> {
    return this.http.request<Schemas.AlternativeShiftJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get my alternative shift trade by trade ID
   *
   * `GET /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
   */
  async getWorkforcemanagementAlternativeshiftsTrade(params: WorkforceManagement_getWorkforcemanagementAlternativeshiftsTradeParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftTradeResponse> {
    return this.http.request<Schemas.AlternativeShiftTradeResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}",
      pathParams: { tradeId: params.tradeId },
    });
  }

  /**
   * Update my alternative shifts trade by trade ID
   *
   * `PATCH /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentAlternativeShift:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
   */
  async patchWorkforcemanagementAlternativeshiftsTrade(params: WorkforceManagement_patchWorkforcemanagementAlternativeshiftsTradeParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftTradeResponse> {
    return this.http.request<Schemas.AlternativeShiftTradeResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}",
      pathParams: { tradeId: params.tradeId },
      body: params.body,
    });
  }

  /**
   * Get business units
   *
   * `GET /api/v2/workforcemanagement/businessunits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits
   */
  async getWorkforcemanagementBusinessunits(params: WorkforceManagement_getWorkforcemanagementBusinessunitsParams = {}, options?: RequestOptions): Promise<Schemas.BusinessUnitListing> {
    return this.http.request<Schemas.BusinessUnitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a new business unit
   *
   * It may take a minute or two for a new business unit to be available for api operations
   *
   * `POST /api/v2/workforcemanagement/businessunits`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:businessUnit:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits
   */
  async postWorkforcemanagementBusinessunits(params: WorkforceManagement_postWorkforcemanagementBusinessunitsParams, options?: RequestOptions): Promise<Schemas.BusinessUnitResponse> {
    return this.http.request<Schemas.BusinessUnitResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get business units across divisions
   *
   * `GET /api/v2/workforcemanagement/businessunits/divisionviews`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:businessUnit:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits-divisionviews
   */
  async getWorkforcemanagementBusinessunitsDivisionviews(params: WorkforceManagement_getWorkforcemanagementBusinessunitsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.BusinessUnitListing> {
    return this.http.request<Schemas.BusinessUnitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get business unit
   *
   * Expanding "settings" will retrieve all settings.  All other expands will retrieve only the requested settings field(s).
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}`
   * OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
   * Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId-
   */
  async getWorkforcemanagementBusinessunit(params: WorkforceManagement_getWorkforcemanagementBusinessunitParams, options?: RequestOptions): Promise<Schemas.BusinessUnitResponse> {
    return this.http.request<Schemas.BusinessUnitResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): wfm:businessUnit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId-
   */
  async patchWorkforcemanagementBusinessunit(params: WorkforceManagement_patchWorkforcemanagementBusinessunitParams, options?: RequestOptions): Promise<Schemas.BusinessUnitResponse> {
    return this.http.request<Schemas.BusinessUnitResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete business unit
   *
   * A business unit cannot be deleted if it contains one or more management units
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:businessUnit:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId-
   */
  async deleteWorkforcemanagementBusinessunit(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Get activity codes
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
   */
  async getWorkforcemanagementBusinessunitActivitycodes(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivitycodesParams, options?: RequestOptions): Promise<Schemas.BusinessUnitActivityCodeListing> {
    return this.http.request<Schemas.BusinessUnitActivityCodeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new activity code
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityCode:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
   */
  async postWorkforcemanagementBusinessunitActivitycodes(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivitycodesParams, options?: RequestOptions): Promise<Schemas.BusinessUnitActivityCode> {
    return this.http.request<Schemas.BusinessUnitActivityCode>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Update multiple activity codes
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityCodes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes-bulk
   */
  async patchWorkforcemanagementBusinessunitActivitycodesBulk(params: WorkforceManagement_patchWorkforcemanagementBusinessunitActivitycodesBulkParams, options?: RequestOptions): Promise<Schemas.BulkUpdateActivityCodeResponse> {
    return this.http.request<Schemas.BulkUpdateActivityCodeResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get an activity code
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityCode:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
   */
  async getWorkforcemanagementBusinessunitActivitycode(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivitycodeParams, options?: RequestOptions): Promise<Schemas.BusinessUnitActivityCode> {
    return this.http.request<Schemas.BusinessUnitActivityCode>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, activityCodeId: params.activityCodeId },
    });
  }

  /**
   * Update an activity code
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityCode:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
   */
  async patchWorkforcemanagementBusinessunitActivitycode(params: WorkforceManagement_patchWorkforcemanagementBusinessunitActivitycodeParams, options?: RequestOptions): Promise<Schemas.BusinessUnitActivityCode> {
    return this.http.request<Schemas.BusinessUnitActivityCode>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, activityCodeId: params.activityCodeId },
      body: params.body,
    });
  }

  /**
   * Deletes an activity code
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityCode:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
   */
  async deleteWorkforcemanagementBusinessunitActivitycode(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitActivitycodeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, activityCodeId: params.activityCodeId },
    });
  }

  /**
   * Get activity plans
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
   */
  async getWorkforcemanagementBusinessunitActivityplans(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplansParams, options?: RequestOptions): Promise<Schemas.ActivityPlanListing> {
    return this.http.request<Schemas.ActivityPlanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an activity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
   */
  async postWorkforcemanagementBusinessunitActivityplans(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplansParams, options?: RequestOptions): Promise<Schemas.ActivityPlanResponse> {
    return this.http.request<Schemas.ActivityPlanResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Gets the latest job for all activity plans in the business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans-jobs
   */
  async getWorkforcemanagementBusinessunitActivityplansJobs(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplansJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobListing> {
    return this.http.request<Schemas.ActivityPlanJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Get an activity plan
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
   */
  async getWorkforcemanagementBusinessunitActivityplan(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanParams, options?: RequestOptions): Promise<Schemas.ActivityPlanResponse> {
    return this.http.request<Schemas.ActivityPlanResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
    });
  }

  /**
   * Update an activity plan
   *
   * If a job associated with the activity plan is in 'Processing' state the activity plan cannot be updated
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
   */
  async patchWorkforcemanagementBusinessunitActivityplan(params: WorkforceManagement_patchWorkforcemanagementBusinessunitActivityplanParams, options?: RequestOptions): Promise<Schemas.ActivityPlanResponse> {
    return this.http.request<Schemas.ActivityPlanResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
      body: params.body,
    });
  }

  /**
   * Delete an activity plan
   *
   * Triggers a job to delete the activity plan. No further changes to the activity plan can be made
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlanDeletionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanDeletionsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanDeletionsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
    });
  }

  /**
   * Gets an activity plan deletion job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanDeletionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanDeletionsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanDeletionsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, jobId: params.jobId },
    });
  }

  /**
   * Gets the latest job for an activity plan in the business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--jobs
   */
  async getWorkforcemanagementBusinessunitActivityplanJobs(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
    });
  }

  /**
   * Get all occurrences for an activity plan
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrences(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrencesParams, options?: RequestOptions): Promise<Schemas.ActivityPlanOccurrenceListing> {
    return this.http.request<Schemas.ActivityPlanOccurrenceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
    });
  }

  /**
   * Delete occurrences for the activity plan
   *
   * Triggers a job to delete occurrences of the activity plan. The activity plan cannot be updated until the job completes
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanOccurrencesDeletionJobResponse | Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanOccurrencesDeletionJobResponse | Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
      body: params.body,
    });
  }

  /**
   * Gets an occurrences deletion job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrencesDeletionsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, jobId: params.jobId },
    });
  }

  /**
   * Get a specific occurrence for the activity plan
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId-
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrence(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceParams, options?: RequestOptions): Promise<Schemas.ActivityPlanOccurrenceResponse> {
    return this.http.request<Schemas.ActivityPlanOccurrenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId },
    });
  }

  /**
   * Delete an occurrence for the activity plan
   *
   * Triggers a job to delete an occurrence of the activity plan. The activity plan cannot be updated until the job completes
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId },
    });
  }

  /**
   * Gets an occurrence deletion job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceDeletionsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId, jobId: params.jobId },
    });
  }

  /**
   * Triggers a job to delete sessions for the activity plan occurrence
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId },
      body: params.body,
    });
  }

  /**
   * Gets an activity plan sessions deletion job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionsDeletionsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId, jobId: params.jobId },
    });
  }

  /**
   * Triggers a job to delete users from a session in the activity plan occurrence
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId, sessionId: params.sessionId },
      body: params.body,
    });
  }

  /**
   * Gets a session users deletion job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanOccurrenceSessionUsersDeletionsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, occurrenceId: params.occurrenceId, sessionId: params.sessionId, jobId: params.jobId },
    });
  }

  /**
   * Run an activity plan manually
   *
   * Triggers a job running the activity plan. The activity plan cannot be updated until the job completes
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:activityPlanRunJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs
   */
  async postWorkforcemanagementBusinessunitActivityplanRunsJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitActivityplanRunsJobsParams, options?: RequestOptions): Promise<Schemas.ActivityPlanRunJobResponse> {
    return this.http.request<Schemas.ActivityPlanRunJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId },
    });
  }

  /**
   * Gets an activity plan run job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityPlanRunJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitActivityplanRunsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitActivityplanRunsJobParams, options?: RequestOptions): Promise<Schemas.ActivityPlanJobResponse> {
    return this.http.request<Schemas.ActivityPlanJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, activityPlanId: params.activityPlanId, jobId: params.jobId },
    });
  }

  /**
   * Get adherence adjustments in bulk by ID for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsBulk(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { adjustmentIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update adherence adjustments in bulk for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustments:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
   */
  async patchWorkforcemanagementBusinessunitAdherenceAdjustmentsBulk(params: WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Delete adherence adjustments in bulk for a business unit
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustments:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
   */
  async deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsBulk(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsBulkParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { adjustmentIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query adherence adjustments for a business unit. Results will be returned using cursor pagination
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query
   */
  async postWorkforcemanagementBusinessunitAdherenceAdjustmentsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryParams, options?: RequestOptions): Promise<Schemas.CursorAdherenceAdjustmentsListing> {
    return this.http.request<Schemas.CursorAdherenceAdjustmentsListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get query job history for the logged in user.
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobs(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobsParams, options?: RequestOptions): Promise<Schemas.BuAdherenceAdjustmentsQueryJobsReferenceListing> {
    return this.http.request<Schemas.BuAdherenceAdjustmentsQueryJobsReferenceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Creates an async query job for adherence adjustments in a business unit.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
   */
  async postWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobsParams, options?: RequestOptions): Promise<Schemas.BuAdherenceAdjustmentsQueryJob> {
    return this.http.request<Schemas.BuAdherenceAdjustmentsQueryJob>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Query the status of an async adherence adjustments query job. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsQueryJobParams, options?: RequestOptions): Promise<Schemas.BuAdherenceAdjustmentsQueryJob> {
    return this.http.request<Schemas.BuAdherenceAdjustmentsQueryJob>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Get adherence adjustment reason codes for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodes(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCodesListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCodesListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Create an adherence adjustment reason code for a business unit
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
   */
  async postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodes(params: WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCode> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCode>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get adherence adjustment reason codes in bulk by ID for a business unit. This API can return deleted reason codes.
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulk(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCodesListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCodesListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create adherence adjustment reason codes in bulk for a business unit
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
   */
  async postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulk(params: WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCodesListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCodesListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Update adherence adjustment reason codes in bulk for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
   */
  async patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulk(params: WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCodesListing> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCodesListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Delete adherence adjustment reason codes in bulk for a business unit
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
   */
  async deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulk(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodesBulkParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get an adherence adjustment reason code for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncode(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCode> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCode>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, reasonCodeId: params.reasonCodeId },
    });
  }

  /**
   * Update an adherence adjustment reason code for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
   */
  async patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncode(params: WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams, options?: RequestOptions): Promise<Schemas.AdherenceAdjustmentsReasonCode> {
    return this.http.request<Schemas.AdherenceAdjustmentsReasonCode>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, reasonCodeId: params.reasonCodeId },
      body: params.body,
    });
  }

  /**
   * Delete an adherence adjustment reason code for a business unit
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
   */
  async deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncode(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitAdherenceAdjustmentsReasoncodeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}",
      pathParams: { businessUnitId: params.businessUnitId, reasonCodeId: params.reasonCodeId },
    });
  }

  /**
   * Get adherence adjustments settings for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceAdjustmentsSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
   */
  async getWorkforcemanagementBusinessunitAdherenceAdjustmentsSettings(params: WorkforceManagement_getWorkforcemanagementBusinessunitAdherenceAdjustmentsSettingsParams, options?: RequestOptions): Promise<Schemas.BuAdherenceAdjustmentsSettings> {
    return this.http.request<Schemas.BuAdherenceAdjustmentsSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Update adherence adjustments settings for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:adherenceAdjustmentsSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
   */
  async patchWorkforcemanagementBusinessunitAdherenceAdjustmentsSettings(params: WorkforceManagement_patchWorkforcemanagementBusinessunitAdherenceAdjustmentsSettingsParams, options?: RequestOptions): Promise<Schemas.BuAdherenceAdjustmentsSettings> {
    return this.http.request<Schemas.BuAdherenceAdjustmentsSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Query adherence explanations across an entire business unit for the requested period
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:adherenceExplanation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-explanations-query
   */
  async postWorkforcemanagementBusinessunitAdherenceExplanationsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitAdherenceExplanationsQueryParams, options?: RequestOptions): Promise<Schemas.BuQueryAdherenceExplanationsResponse> {
    return this.http.request<Schemas.BuQueryAdherenceExplanationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Search published schedules
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--agentschedules-search
   */
  async postWorkforcemanagementBusinessunitAgentschedulesSearch(params: WorkforceManagement_postWorkforcemanagementBusinessunitAgentschedulesSearchParams, options?: RequestOptions): Promise<Schemas.BuAsyncAgentSchedulesSearchResponse> {
    return this.http.request<Schemas.BuAsyncAgentSchedulesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get alternative shifts settings for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:businessUnit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
   */
  async getWorkforcemanagementBusinessunitAlternativeshiftsSettings(params: WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsSettingsParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftBuSettingsResponse> {
    return this.http.request<Schemas.AlternativeShiftBuSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Update alternative shifts settings for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:businessUnit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
   */
  async patchWorkforcemanagementBusinessunitAlternativeshiftsSettings(params: WorkforceManagement_patchWorkforcemanagementBusinessunitAlternativeshiftsSettingsParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftBuSettingsResponse> {
    return this.http.request<Schemas.AlternativeShiftBuSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * List alternative shifts trades for a given management unit or agent
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:alternativeShift:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search
   */
  async postWorkforcemanagementBusinessunitAlternativeshiftsTradesSearch(params: WorkforceManagement_postWorkforcemanagementBusinessunitAlternativeshiftsTradesSearchParams, options?: RequestOptions): Promise<Schemas.BuListAlternativeShiftTradesResponse> {
    return this.http.request<Schemas.BuListAlternativeShiftTradesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query the status of an alternative shift search trade operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:alternativeShift:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitAlternativeshiftsTradesSearchJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsTradesSearchJobParams, options?: RequestOptions): Promise<Schemas.BuAlternativeShiftJobResponse> {
    return this.http.request<Schemas.BuAlternativeShiftJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Get an alternative shifts trade in a business unit for a given trade ID
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:alternativeShift:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades--tradeId-
   */
  async getWorkforcemanagementBusinessunitAlternativeshiftsTrade(params: WorkforceManagement_getWorkforcemanagementBusinessunitAlternativeshiftsTradeParams, options?: RequestOptions): Promise<Schemas.AlternativeShiftTradeResponse> {
    return this.http.request<Schemas.AlternativeShiftTradeResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}",
      pathParams: { businessUnitId: params.businessUnitId, tradeId: params.tradeId },
    });
  }

  /**
   * Get the latest long term staffing requirements for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:longTermStaffing:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId-
   */
  async getWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecast(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecastParams, options?: RequestOptions): Promise<Schemas.LongTermRequirementsResponse> {
    return this.http.request<Schemas.LongTermRequirementsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Force regenerate the latest long term staffing requirements for a business unit
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:longTermStaffing:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId--forceregenerate
   */
  async postWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecastForceregenerate(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanningLongtermrequirementsAutomaticbestmethodWeekForecastForceregenerateParams, options?: RequestOptions): Promise<Schemas.LongTermRequirementsResponse> {
    return this.http.request<Schemas.LongTermRequirementsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
    });
  }

  /**
   * Get list of capacity plans for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
   */
  async getWorkforcemanagementBusinessunitCapacityplans(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplansParams, options?: RequestOptions): Promise<Schemas.CapacityPlansListResponse> {
    return this.http.request<Schemas.CapacityPlansListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Create a new capacity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
   */
  async postWorkforcemanagementBusinessunitCapacityplans(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansParams, options?: RequestOptions): Promise<Schemas.CapacityPlanResponse> {
    return this.http.request<Schemas.CapacityPlanResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Delete capacity plans in a business unit
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-bulk-remove
   */
  async postWorkforcemanagementBusinessunitCapacityplansBulkRemove(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansBulkRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Creates signed upload URLs for importing hourly and daily forecasts for a capacity plan
   *
   * Returns two upload URLs, one for the hourly forecast and one for the daily forecast. Once both uploads are complete, call POST /capacityplans (new capacity plan) or PATCH /capacityplans/{capacityPlanId} (existing capacity plan) or POST /capacityplans/{capacityPlanId}/copy (copy capacity plan) with both upload keys in importedForecast
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlanForecast:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-forecast-uploadurls
   */
  async postWorkforcemanagementBusinessunitCapacityplansForecastUploadurls(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplansForecastUploadurlsParams, options?: RequestOptions): Promise<Schemas.CapacityPlanForecastImportUploadResponse> {
    return this.http.request<Schemas.CapacityPlanForecastImportUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get a capacity plan
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
   */
  async getWorkforcemanagementBusinessunitCapacityplan(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanParams, options?: RequestOptions): Promise<Schemas.CapacityPlanResponse> {
    return this.http.request<Schemas.CapacityPlanResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
    });
  }

  /**
   * Update a capacity plan configuration
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
   */
  async patchWorkforcemanagementBusinessunitCapacityplan(params: WorkforceManagement_patchWorkforcemanagementBusinessunitCapacityplanParams, options?: RequestOptions): Promise<Schemas.CapacityPlanResponse> {
    return this.http.request<Schemas.CapacityPlanResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      body: params.body,
    });
  }

  /**
   * Copy a capacity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--copy
   */
  async postWorkforcemanagementBusinessunitCapacityplanCopy(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanCopyParams, options?: RequestOptions): Promise<Schemas.CapacityPlanResponse> {
    return this.http.request<Schemas.CapacityPlanResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      body: params.body,
    });
  }

  /**
   * Get a capacity plan's forecast inputs
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlanForecastInputs:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--forecast
   */
  async getWorkforcemanagementBusinessunitCapacityplanForecast(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanForecastParams, options?: RequestOptions): Promise<Schemas.CapacityPlanForecastInputsResponse> {
    return this.http.request<Schemas.CapacityPlanForecastInputsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Regenerate requirements for capacity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--requirement-generate
   */
  async postWorkforcemanagementBusinessunitCapacityplanRequirementGenerate(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanRequirementGenerateParams, options?: RequestOptions): Promise<Schemas.CapacityPlanStaffingRequirementResult> {
    return this.http.request<Schemas.CapacityPlanStaffingRequirementResult>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
    });
  }

  /**
   * Get a capacity plan's staffing group allocations
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
   */
  async getWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocations(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationsParams, options?: RequestOptions): Promise<Schemas.CapacityPlanStaffingGroupAllocationsResponse> {
    return this.http.request<Schemas.CapacityPlanStaffingGroupAllocationsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create staffing group allocations for a capacity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
   */
  async postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocations(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationsParams, options?: RequestOptions): Promise<Schemas.CapacityPlanStaffingGroupMetricChangeResponse> {
    return this.http.request<Schemas.CapacityPlanStaffingGroupMetricChangeResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      body: params.body,
    });
  }

  /**
   * Delete staffing group allocations history created for a capacity plan before the given date
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:capacityPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory
   */
  async deleteWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistory(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistoryParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query staffing groups allocations history for a capacity plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory-query
   */
  async postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistoryQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitCapacityplanStaffinggroupallocationshistoryQueryParams, options?: RequestOptions): Promise<Schemas.CapacityPlanStaffingGroupMetricChangeHistoryListResponse> {
    return this.http.request<Schemas.CapacityPlanStaffingGroupMetricChangeHistoryListResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
      body: params.body,
    });
  }

  /**
   * Get a capacity plan's staffing requirements
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:capacityPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffingrequirements
   */
  async getWorkforcemanagementBusinessunitCapacityplanStaffingrequirements(params: WorkforceManagement_getWorkforcemanagementBusinessunitCapacityplanStaffingrequirementsParams, options?: RequestOptions): Promise<Schemas.CapacityPlanStaffingRequirementResult> {
    return this.http.request<Schemas.CapacityPlanStaffingRequirementResult>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements",
      pathParams: { businessUnitId: params.businessUnitId, capacityPlanId: params.capacityPlanId },
    });
  }

  /**
   * Gets the status of the given job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:decisionMetrics:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitDecisionmetricsJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitDecisionmetricsJobParams, options?: RequestOptions): Promise<Schemas.DecisionMetricsUpdateJobResponse> {
    return this.http.request<Schemas.DecisionMetricsUpdateJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Initiates the decision metrics update process
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:decisionMetrics:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update
   */
  async postWorkforcemanagementBusinessunitDecisionmetricsUpdate(params: WorkforceManagement_postWorkforcemanagementBusinessunitDecisionmetricsUpdateParams, options?: RequestOptions): Promise<Schemas.DecisionMetricsUpdateJobResponse> {
    return this.http.request<Schemas.DecisionMetricsUpdateJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Creates a signed upload URL for updating decision metrics
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:decisionMetrics:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update-uploadurl
   */
  async postWorkforcemanagementBusinessunitDecisionmetricsUpdateUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitDecisionmetricsUpdateUploadurlParams, options?: RequestOptions): Promise<Schemas.DecisionMetricsUploadResponse> {
    return this.http.request<Schemas.DecisionMetricsUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get intraday data for the given date for the requested planningGroupIds
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:intraday:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--intraday
   */
  async postWorkforcemanagementBusinessunitIntraday(params: WorkforceManagement_postWorkforcemanagementBusinessunitIntradayParams, options?: RequestOptions): Promise<Schemas.AsyncIntradayResponse> {
    return this.http.request<Schemas.AsyncIntradayResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get intraday planning groups for the given date
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:intraday:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--intraday-planninggroups
   */
  async getWorkforcemanagementBusinessunitIntradayPlanninggroups(params: WorkforceManagement_getWorkforcemanagementBusinessunitIntradayPlanninggroupsParams, options?: RequestOptions): Promise<Schemas.WfmIntradayPlanningGroupListing> {
    return this.http.request<Schemas.WfmIntradayPlanningGroupListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a session export job
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportForecast:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs
   */
  async postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJobsParams, options?: RequestOptions): Promise<Schemas.AggregatedSessionExportJobResponse> {
    return this.http.request<Schemas.AggregatedSessionExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get status of the session export job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportForecastJobParams, options?: RequestOptions): Promise<Schemas.AggregatedSessionExportJobStatus | Schemas.AggregatedSessionExportJobResponse> {
    return this.http.request<Schemas.AggregatedSessionExportJobStatus | Schemas.AggregatedSessionExportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Create a historical export job
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportHistorical:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs
   */
  async postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJobsParams, options?: RequestOptions): Promise<Schemas.AggregatedHistoricalExportJobResponse> {
    return this.http.request<Schemas.AggregatedHistoricalExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get status of the historical export job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportHistorical:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportHistoricalJobParams, options?: RequestOptions): Promise<Schemas.AggregatedHistoricalExportJobStatus | Schemas.AggregatedHistoricalExportJobResponse> {
    return this.http.request<Schemas.AggregatedHistoricalExportJobStatus | Schemas.AggregatedHistoricalExportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Create a snapshot export job
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportSnapshot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs
   */
  async postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJobsParams, options?: RequestOptions): Promise<Schemas.AggregatedSnapshotExportJobResponse> {
    return this.http.request<Schemas.AggregatedSnapshotExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get status of the snapshot export job
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:mainForecastExportSnapshot:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitMainforecastContinuousforecastSessionExportSnapshotJobParams, options?: RequestOptions): Promise<Schemas.AggregatedSnapshotExportJobStatus | Schemas.AggregatedSnapshotExportJobResponse> {
    return this.http.request<Schemas.AggregatedSnapshotExportJobStatus | Schemas.AggregatedSnapshotExportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Get all authorized management units in the business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--managementunits
   */
  async getWorkforcemanagementBusinessunitManagementunits(params: WorkforceManagement_getWorkforcemanagementBusinessunitManagementunitsParams, options?: RequestOptions): Promise<Schemas.ManagementUnitListing> {
    return this.http.request<Schemas.ManagementUnitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get minimum staffing settings for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:minimumStaffingSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
   */
  async getWorkforcemanagementBusinessunitMinimumstaffingSettings(params: WorkforceManagement_getWorkforcemanagementBusinessunitMinimumstaffingSettingsParams, options?: RequestOptions): Promise<Schemas.MinimumStaffingResponse> {
    return this.http.request<Schemas.MinimumStaffingResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Update minimum staffing settings for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:minimumStaffingSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
   */
  async patchWorkforcemanagementBusinessunitMinimumstaffingSettings(params: WorkforceManagement_patchWorkforcemanagementBusinessunitMinimumstaffingSettingsParams, options?: RequestOptions): Promise<Schemas.MinimumStaffingResponse> {
    return this.http.request<Schemas.MinimumStaffingResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Bulk add opportunities
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunities:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-add
   */
  async postWorkforcemanagementBusinessunitOpportunitiesBulkAdd(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkAddParams, options?: RequestOptions): Promise<Schemas.BulkAddOpportunitiesResponse> {
    return this.http.request<Schemas.BulkAddOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Bulk publish opportunities
   *
   * Published opportunities become available for agent enrollment when they open. Returns partial success if some opportunities cannot be published.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunities:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-publish
   */
  async postWorkforcemanagementBusinessunitOpportunitiesBulkPublish(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkPublishParams, options?: RequestOptions): Promise<Schemas.BulkPublishOpportunitiesResponse> {
    return this.http.request<Schemas.BulkPublishOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Bulk remove opportunities
   *
   * This operation is permanent and cannot be undone. Returns partial success if some opportunities cannot be removed.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunities:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-remove
   */
  async postWorkforcemanagementBusinessunitOpportunitiesBulkRemove(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkRemoveParams, options?: RequestOptions): Promise<Schemas.BulkRemoveOpportunitiesResponse> {
    return this.http.request<Schemas.BulkRemoveOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Bulk update opportunities status
   *
   * If status is Closed, pending enrollments are automatically denied; approved enrollments remain in schedules. Returns partial success if some opportunities cannot be updated.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunitiesStatuses:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-statuses-update
   */
  async postWorkforcemanagementBusinessunitOpportunitiesBulkStatusesUpdate(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesBulkStatusesUpdateParams, options?: RequestOptions): Promise<Schemas.BulkOpportunitiesStatusUpdateResponse> {
    return this.http.request<Schemas.BulkOpportunitiesStatusUpdateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Bulk update enrollment status
   *
   * Updates the status of enrollments (approve/deny). Returns partial success if some enrollments cannot be updated.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunitiesEnrollmentsStatuses:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-bulk-statuses-update
   */
  async postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsBulkStatusesUpdate(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsBulkStatusesUpdateParams, options?: RequestOptions): Promise<Schemas.BulkUpdateOpportunityEnrollmentsStatusResponse> {
    return this.http.request<Schemas.BulkUpdateOpportunityEnrollmentsStatusResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Query enrollments
   *
   * For more information about opportunities, use the expand parameter.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:opportunitiesEnrollmentsQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-query
   */
  async postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesEnrollmentsQueryParams, options?: RequestOptions): Promise<Schemas.QueryOpportunityEnrollmentsResponse> {
    return this.http.request<Schemas.QueryOpportunityEnrollmentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query opportunities by external activity IDs
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:opportunitiesExternalActivitiesQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-externalactivities-query
   */
  async postWorkforcemanagementBusinessunitOpportunitiesExternalactivitiesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesExternalactivitiesQueryParams, options?: RequestOptions): Promise<Schemas.QueryExternalActivityOpportunitiesResponse> {
    return this.http.request<Schemas.QueryExternalActivityOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Query opportunities within the specified date range
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:opportunitiesQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-query
   */
  async postWorkforcemanagementBusinessunitOpportunitiesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitOpportunitiesQueryParams, options?: RequestOptions): Promise<Schemas.QueryOpportunitiesResponse> {
    return this.http.request<Schemas.QueryOpportunitiesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get opportunity details
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:opportunity:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
   */
  async getWorkforcemanagementBusinessunitOpportunity(params: WorkforceManagement_getWorkforcemanagementBusinessunitOpportunityParams, options?: RequestOptions): Promise<Schemas.OpportunityResultWithAgentIds> {
    return this.http.request<Schemas.OpportunityResultWithAgentIds>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}",
      pathParams: { businessUnitId: params.businessUnitId, opportunityId: params.opportunityId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the opportunity
   *
   * Only opportunities with Draft status can be updated.
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:opportunity:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
   */
  async patchWorkforcemanagementBusinessunitOpportunity(params: WorkforceManagement_patchWorkforcemanagementBusinessunitOpportunityParams, options?: RequestOptions): Promise<Schemas.OpportunityResult> {
    return this.http.request<Schemas.OpportunityResult>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}",
      pathParams: { businessUnitId: params.businessUnitId, opportunityId: params.opportunityId },
      body: params.body,
    });
  }

  /**
   * Gets list of planning groups
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view, wfm:intraday:view, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
   */
  async getWorkforcemanagementBusinessunitPlanninggroups(params: WorkforceManagement_getWorkforcemanagementBusinessunitPlanninggroupsParams, options?: RequestOptions): Promise<Schemas.PlanningGroupList> {
    return this.http.request<Schemas.PlanningGroupList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Adds a new planning group
   *
   * If the request body contains queue references in route paths, routing:queue:view is required in each referenced queue's division.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): routing:queue:view, wfm:planningGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
   */
  async postWorkforcemanagementBusinessunitPlanninggroups(params: WorkforceManagement_postWorkforcemanagementBusinessunitPlanninggroupsParams, options?: RequestOptions): Promise<Schemas.PlanningGroup | Schemas.ServiceGoalTemplate> {
    return this.http.request<Schemas.PlanningGroup | Schemas.ServiceGoalTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get a planning group
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:planningGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
   */
  async getWorkforcemanagementBusinessunitPlanninggroup(params: WorkforceManagement_getWorkforcemanagementBusinessunitPlanninggroupParams, options?: RequestOptions): Promise<Schemas.PlanningGroup> {
    return this.http.request<Schemas.PlanningGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, planningGroupId: params.planningGroupId },
    });
  }

  /**
   * Updates the planning group
   *
   * If the request body contains queue references in route paths, routing:queue:view is required in each referenced queue's division.
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): routing:queue:view, wfm:planningGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
   */
  async patchWorkforcemanagementBusinessunitPlanninggroup(params: WorkforceManagement_patchWorkforcemanagementBusinessunitPlanninggroupParams, options?: RequestOptions): Promise<Schemas.PlanningGroup> {
    return this.http.request<Schemas.PlanningGroup>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, planningGroupId: params.planningGroupId },
      body: params.body,
    });
  }

  /**
   * Deletes the planning group
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:planningGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
   */
  async deleteWorkforcemanagementBusinessunitPlanninggroup(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitPlanninggroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, planningGroupId: params.planningGroupId },
    });
  }

  /**
   * Get list of schedule bids
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
   */
  async getWorkforcemanagementBusinessunitSchedulebids(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidsParams, options?: RequestOptions): Promise<Schemas.ScheduleBidListResponse> {
    return this.http.request<Schemas.ScheduleBidListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Create a new schedule bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBid:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
   */
  async postWorkforcemanagementBusinessunitSchedulebids(params: WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidsParams, options?: RequestOptions): Promise<Schemas.ScheduleBid> {
    return this.http.request<Schemas.ScheduleBid>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Fetch all the agents with effective schedule set for the given BU
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids-effectiveschedulesets
   */
  async postWorkforcemanagementBusinessunitSchedulebidsEffectiveschedulesets(params: WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidsEffectiveschedulesetsParams, options?: RequestOptions): Promise<Schemas.AgentsEffectiveScheduleSetResponse> {
    return this.http.request<Schemas.AgentsEffectiveScheduleSetResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get a schedule bid
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
   */
  async getWorkforcemanagementBusinessunitSchedulebid(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidParams, options?: RequestOptions): Promise<Schemas.ScheduleBid> {
    return this.http.request<Schemas.ScheduleBid>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Update a schedule bid
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBid:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
   */
  async patchWorkforcemanagementBusinessunitSchedulebid(params: WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidParams, options?: RequestOptions): Promise<Schemas.ScheduleBid> {
    return this.http.request<Schemas.ScheduleBid>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Delete a schedule bid
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBid:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
   */
  async deleteWorkforcemanagementBusinessunitSchedulebid(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulebidParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Copy a schedule bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBid:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--copy
   */
  async postWorkforcemanagementBusinessunitSchedulebidCopy(params: WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidCopyParams, options?: RequestOptions): Promise<Schemas.ScheduleBid> {
    return this.http.request<Schemas.ScheduleBid>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Add a bid group in a given schedule bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBidGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups
   */
  async postWorkforcemanagementBusinessunitSchedulebidGroups(params: WorkforceManagement_postWorkforcemanagementBusinessunitSchedulebidGroupsParams, options?: RequestOptions): Promise<Schemas.ScheduleBidGroupResponse> {
    return this.http.request<Schemas.ScheduleBidGroupResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Get summary of bid groups that belong to a schedule bid
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups-summary
   */
  async getWorkforcemanagementBusinessunitSchedulebidGroupsSummary(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupsSummaryParams, options?: RequestOptions): Promise<Schemas.ScheduleBidGroupSummaryList> {
    return this.http.request<Schemas.ScheduleBidGroupSummaryList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Get a schedule bid group
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
   */
  async getWorkforcemanagementBusinessunitSchedulebidGroup(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupParams, options?: RequestOptions): Promise<Schemas.ScheduleBidGroupResponse> {
    return this.http.request<Schemas.ScheduleBidGroupResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
    });
  }

  /**
   * Update a schedule bid group by bid group Id
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBidGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
   */
  async patchWorkforcemanagementBusinessunitSchedulebidGroup(params: WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidGroupParams, options?: RequestOptions): Promise<Schemas.ScheduleBidGroupResponse> {
    return this.http.request<Schemas.ScheduleBidGroupResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
      body: params.body,
    });
  }

  /**
   * Delete a schedule bid group by bid group Id
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBidGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
   */
  async deleteWorkforcemanagementBusinessunitSchedulebidGroup(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulebidGroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
    });
  }

  /**
   * Get agents schedule bid preferences for a bid group
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:scheduleBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
   */
  async getWorkforcemanagementBusinessunitSchedulebidGroupPreferences(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulebidGroupPreferencesParams, options?: RequestOptions): Promise<Schemas.AdminAgentScheduleBidPreferenceResponse> {
    return this.http.request<Schemas.AdminAgentScheduleBidPreferenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Overrides the assigned schedule bid for the specified agents
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:scheduleBidGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
   */
  async patchWorkforcemanagementBusinessunitSchedulebidGroupPreferences(params: WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulebidGroupPreferencesParams, options?: RequestOptions): Promise<Schemas.AdminAgentScheduleBidPreferenceResponse> {
    return this.http.request<Schemas.AdminAgentScheduleBidPreferenceResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
      body: params.body,
    });
  }

  /**
   * Get scheduler settings for a business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedulerSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
   */
  async getWorkforcemanagementBusinessunitSchedulerSettings(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulerSettingsParams, options?: RequestOptions): Promise<Schemas.BuSchedulerSettingsResponse> {
    return this.http.request<Schemas.BuSchedulerSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Update scheduler settings for a business unit
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedulerSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
   */
  async patchWorkforcemanagementBusinessunitSchedulerSettings(params: WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulerSettingsParams, options?: RequestOptions): Promise<Schemas.BuSchedulerSettingsResponse> {
    return this.http.request<Schemas.BuSchedulerSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get the list of scheduling runs
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs
   */
  async getWorkforcemanagementBusinessunitSchedulingRuns(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunsParams, options?: RequestOptions): Promise<Schemas.BuScheduleRunListing> {
    return this.http.request<Schemas.BuScheduleRunListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Get a scheduling run
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
   */
  async getWorkforcemanagementBusinessunitSchedulingRun(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunParams, options?: RequestOptions): Promise<Schemas.BuScheduleRun> {
    return this.http.request<Schemas.BuScheduleRun>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}",
      pathParams: { businessUnitId: params.businessUnitId, runId: params.runId },
    });
  }

  /**
   * Mark a schedule run as applied
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
   */
  async patchWorkforcemanagementBusinessunitSchedulingRun(params: WorkforceManagement_patchWorkforcemanagementBusinessunitSchedulingRunParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}",
      pathParams: { businessUnitId: params.businessUnitId, runId: params.runId },
      body: params.body,
    });
  }

  /**
   * Cancel a scheduling run
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
   */
  async deleteWorkforcemanagementBusinessunitSchedulingRun(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitSchedulingRunParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}",
      pathParams: { businessUnitId: params.businessUnitId, runId: params.runId },
    });
  }

  /**
   * Get the result of a rescheduling operation
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId--result
   */
  async getWorkforcemanagementBusinessunitSchedulingRunResult(params: WorkforceManagement_getWorkforcemanagementBusinessunitSchedulingRunResultParams, options?: RequestOptions): Promise<Schemas.BuRescheduleResult> {
    return this.http.request<Schemas.BuRescheduleResult>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result",
      pathParams: { businessUnitId: params.businessUnitId, runId: params.runId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { managementUnitIds: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets list of service goal templates
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:planningGroup:view, wfm:serviceGoalTemplate:view, wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
   */
  async getWorkforcemanagementBusinessunitServicegoaltemplates(params: WorkforceManagement_getWorkforcemanagementBusinessunitServicegoaltemplatesParams, options?: RequestOptions): Promise<Schemas.ServiceGoalTemplateList> {
    return this.http.request<Schemas.ServiceGoalTemplateList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Adds a new service goal template
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:serviceGoalTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
   */
  async postWorkforcemanagementBusinessunitServicegoaltemplates(params: WorkforceManagement_postWorkforcemanagementBusinessunitServicegoaltemplatesParams, options?: RequestOptions): Promise<Schemas.ServiceGoalTemplate> {
    return this.http.request<Schemas.ServiceGoalTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get a service goal template
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:serviceGoalTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
   */
  async getWorkforcemanagementBusinessunitServicegoaltemplate(params: WorkforceManagement_getWorkforcemanagementBusinessunitServicegoaltemplateParams, options?: RequestOptions): Promise<Schemas.ServiceGoalTemplate> {
    return this.http.request<Schemas.ServiceGoalTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}",
      pathParams: { businessUnitId: params.businessUnitId, serviceGoalTemplateId: params.serviceGoalTemplateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Updates a service goal template
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:serviceGoalTemplate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
   */
  async patchWorkforcemanagementBusinessunitServicegoaltemplate(params: WorkforceManagement_patchWorkforcemanagementBusinessunitServicegoaltemplateParams, options?: RequestOptions): Promise<Schemas.ServiceGoalTemplate> {
    return this.http.request<Schemas.ServiceGoalTemplate>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}",
      pathParams: { businessUnitId: params.businessUnitId, serviceGoalTemplateId: params.serviceGoalTemplateId },
      body: params.body,
    });
  }

  /**
   * Delete a service goal template
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:serviceGoalTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
   */
  async deleteWorkforcemanagementBusinessunitServicegoaltemplate(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitServicegoaltemplateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}",
      pathParams: { businessUnitId: params.businessUnitId, serviceGoalTemplateId: params.serviceGoalTemplateId },
    });
  }

  /**
   * Queries and evaluates against shift trade configuration shift trades in a management unit per week
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs
   */
  async postWorkforcemanagementBusinessunitShifttradingTradesEvaluateJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesEvaluateJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeEvaluateTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeEvaluateTradesBuJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View results of the evaluate shift trades in a management unit per week operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitShifttradingTradesEvaluateJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesEvaluateJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeEvaluateTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeEvaluateTradesBuJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Queries shift trades in a management unit per user
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs
   */
  async postWorkforcemanagementBusinessunitShifttradingTradesQueryJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesQueryJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryTradesBuJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View results of the query shift trades in a management unit per user operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitShifttradingTradesQueryJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesQueryJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryTradesBuJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Bulk update multiple trade states. Permits a supervisor to approve or deny multiple trades.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shiftTradeRequest:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs
   */
  async postWorkforcemanagementBusinessunitShifttradingTradesStateBulkJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingTradesStateBulkJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View results of bulk update trades states operation. Only the user who started the operation can query the status.
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitShifttradingTradesStateBulkJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingTradesStateBulkJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Start an async job to find potential shift trade matches for the current receiving user
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs
   */
  async postWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View result of potential shift trade matches for the current user. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingUnmatchedSearchJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Retrieves the summary of shift trades in a matched state per week
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs
   */
  async postWorkforcemanagementBusinessunitShifttradingWeeksSummaryJobs(params: WorkforceManagement_postWorkforcemanagementBusinessunitShifttradingWeeksSummaryJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryWeekSummariesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryWeekSummariesBuJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View results of the retrieve the summary of shift trades in a matched state per week operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitShifttradingWeeksSummaryJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitShifttradingWeeksSummaryJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryWeekSummariesBuJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryWeekSummariesBuJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, jobId: params.jobId },
    });
  }

  /**
   * Gets a list of staffing groups
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:staffingGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
   */
  async getWorkforcemanagementBusinessunitStaffinggroups(params: WorkforceManagement_getWorkforcemanagementBusinessunitStaffinggroupsParams, options?: RequestOptions): Promise<Schemas.StaffingGroupListing> {
    return this.http.request<Schemas.StaffingGroupListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a new staffing group
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:staffingGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
   */
  async postWorkforcemanagementBusinessunitStaffinggroups(params: WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsParams, options?: RequestOptions): Promise<Schemas.StaffingGroupResponse> {
    return this.http.request<Schemas.StaffingGroupResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a list of planning group to staffing groups list association
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:staffingGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-planninggroups-query
   */
  async postWorkforcemanagementBusinessunitStaffinggroupsPlanninggroupsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsPlanninggroupsQueryParams, options?: RequestOptions): Promise<Schemas.PlanningGroupToStaffingGroupsListing> {
    return this.http.request<Schemas.PlanningGroupToStaffingGroupsListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Gets staffing group associations for a list of user IDs
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:staffingGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-query
   */
  async postWorkforcemanagementBusinessunitStaffinggroupsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitStaffinggroupsQueryParams, options?: RequestOptions): Promise<Schemas.UserStaffingGroupListing> {
    return this.http.request<Schemas.UserStaffingGroupListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Gets a staffing group
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:staffingGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
   */
  async getWorkforcemanagementBusinessunitStaffinggroup(params: WorkforceManagement_getWorkforcemanagementBusinessunitStaffinggroupParams, options?: RequestOptions): Promise<Schemas.StaffingGroupResponse> {
    return this.http.request<Schemas.StaffingGroupResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, staffingGroupId: params.staffingGroupId },
    });
  }

  /**
   * Updates a staffing group
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:staffingGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
   */
  async patchWorkforcemanagementBusinessunitStaffinggroup(params: WorkforceManagement_patchWorkforcemanagementBusinessunitStaffinggroupParams, options?: RequestOptions): Promise<Schemas.StaffingGroupResponse> {
    return this.http.request<Schemas.StaffingGroupResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, staffingGroupId: params.staffingGroupId },
      body: params.body,
    });
  }

  /**
   * Deletes a staffing group
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:staffingGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
   */
  async deleteWorkforcemanagementBusinessunitStaffinggroup(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitStaffinggroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, staffingGroupId: params.staffingGroupId },
    });
  }

  /**
   * Gets a list of time-off limit objects
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
   */
  async getWorkforcemanagementBusinessunitTimeofflimits(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitsParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitListing> {
    return this.http.request<Schemas.BuTimeOffLimitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a new time-off limit object
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
   */
  async postWorkforcemanagementBusinessunitTimeofflimits(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitsParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitResponse> {
    return this.http.request<Schemas.BuTimeOffLimitResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Retrieves time-off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits-values-query
   */
  async postWorkforcemanagementBusinessunitTimeofflimitsValuesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitsValuesQueryParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitValuesResponse> {
    return this.http.request<Schemas.BuTimeOffLimitValuesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a time-off limit object
   *
   * Returns properties of time-off limit object, but not daily values
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
   */
  async getWorkforcemanagementBusinessunitTimeofflimit(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitResponse> {
    return this.http.request<Schemas.BuTimeOffLimitResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
    });
  }

  /**
   * Deletes a time-off limit object
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
   */
  async deleteWorkforcemanagementBusinessunitTimeofflimit(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitTimeofflimitParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
    });
  }

  /**
   * Converts existing time-off limit to another granularity.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:convertGranularity
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion
   */
  async postWorkforcemanagementBusinessunitTimeofflimitGranularityconversion(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitGranularityconversionParams, options?: RequestOptions): Promise<Schemas.BuConvertTimeOffLimitGranularityJobResponse> {
    return this.http.request<Schemas.BuConvertTimeOffLimitGranularityJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Query the list of convert time-off limit granularity job operation.
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:convertGranularity
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs
   */
  async getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJobs(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJobsParams, options?: RequestOptions): Promise<Schemas.BuConvertTimeOffGranularityLimitJobListing> {
    return this.http.request<Schemas.BuConvertTimeOffGranularityLimitJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query the convert time-off limit granularity job operation. Only the user who started the operation can query the status.
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:convertGranularity
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs--jobId-
   */
  async getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJob(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeofflimitGranularityconversionJobParams, options?: RequestOptions): Promise<Schemas.BuConvertTimeOffLimitGranularityJobResponse> {
    return this.http.request<Schemas.BuConvertTimeOffLimitGranularityJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId, jobId: params.jobId },
    });
  }

  /**
   * Sets daily values for a date range of time-off limit object
   *
   * Note that only limit daily values can be set through API, allocated and waitlisted values are read-only for time-off limit API
   *
   * `PUT /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values
   */
  async putWorkforcemanagementBusinessunitTimeofflimitValues(params: WorkforceManagement_putWorkforcemanagementBusinessunitTimeofflimitValuesParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitResponse> {
    return this.http.request<Schemas.BuTimeOffLimitResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Starts importing the uploaded time-off limit values
   *
   * Call after uploading the time-off limit values data to the url supplied by the /import/uploadurl route
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import
   */
  async postWorkforcemanagementBusinessunitTimeofflimitValuesImport(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesImportParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitResponse> {
    return this.http.request<Schemas.BuTimeOffLimitResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Creates a signed upload URL for importing values into time-off limit
   *
   * Once the upload is complete, call the /import route to start the import process
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import-uploadurl
   */
  async postWorkforcemanagementBusinessunitTimeofflimitValuesImportUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesImportUploadurlParams, options?: RequestOptions): Promise<Schemas.BuImportTimeOffLimitValuesUploadResponse> {
    return this.http.request<Schemas.BuImportTimeOffLimitValuesUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Retrieves time-off limit related values based on a given set of filters.
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-query
   */
  async postWorkforcemanagementBusinessunitTimeofflimitValuesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeofflimitValuesQueryParams, options?: RequestOptions): Promise<Schemas.BuTimeOffLimitValuesForGranularityResponse> {
    return this.http.request<Schemas.BuTimeOffLimitValuesForGranularityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query",
      pathParams: { businessUnitId: params.businessUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Gets a list of time-off plans
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
   */
  async getWorkforcemanagementBusinessunitTimeoffplans(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeoffplansParams, options?: RequestOptions): Promise<Schemas.BuTimeOffPlanListing> {
    return this.http.request<Schemas.BuTimeOffPlanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a new time-off plan
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
   */
  async postWorkforcemanagementBusinessunitTimeoffplans(params: WorkforceManagement_postWorkforcemanagementBusinessunitTimeoffplansParams, options?: RequestOptions): Promise<Schemas.BuTimeOffPlanResponse> {
    return this.http.request<Schemas.BuTimeOffPlanResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a time-off plan
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
   */
  async getWorkforcemanagementBusinessunitTimeoffplan(params: WorkforceManagement_getWorkforcemanagementBusinessunitTimeoffplanParams, options?: RequestOptions): Promise<Schemas.BuTimeOffPlanResponse> {
    return this.http.request<Schemas.BuTimeOffPlanResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffPlanId: params.timeOffPlanId },
    });
  }

  /**
   * Updates a time-off plan
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
   */
  async patchWorkforcemanagementBusinessunitTimeoffplan(params: WorkforceManagement_patchWorkforcemanagementBusinessunitTimeoffplanParams, options?: RequestOptions): Promise<Schemas.BuTimeOffPlanResponse> {
    return this.http.request<Schemas.BuTimeOffPlanResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffPlanId: params.timeOffPlanId },
      body: params.body,
    });
  }

  /**
   * Deletes a time-off plan
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
   */
  async deleteWorkforcemanagementBusinessunitTimeoffplan(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitTimeoffplanParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { businessUnitId: params.businessUnitId, timeOffPlanId: params.timeOffPlanId },
    });
  }

  /**
   * Get agent schedule generation unavailable times
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:unavailableTimes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-schedules-query
   */
  async postWorkforcemanagementBusinessunitUnavailabletimesSchedulesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitUnavailabletimesSchedulesQueryParams, options?: RequestOptions): Promise<Schemas.QueryAgentScheduleUnavailableTimesResponse> {
    return this.http.request<Schemas.QueryAgentScheduleUnavailableTimesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Query availability management units settings
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:managementUnit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-settings-query
   */
  async postWorkforcemanagementBusinessunitUnavailabletimesSettingsQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitUnavailabletimesSettingsQueryParams, options?: RequestOptions): Promise<Schemas.QueryAvailabilityManagementUnitsSettingsResponse> {
    return this.http.request<Schemas.QueryAvailabilityManagementUnitsSettingsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get users in the business unit
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/users`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--users
   */
  async getWorkforcemanagementBusinessunitUsers(params: WorkforceManagement_getWorkforcemanagementBusinessunitUsersParams, options?: RequestOptions): Promise<Schemas.BuUserListing> {
    return this.http.request<Schemas.BuUserListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/users",
      pathParams: { businessUnitId: params.businessUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { managementUnitIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get short term forecasts
   *
   * Use "recent" (without quotes) for the `weekDateId` path parameter to fetch all forecasts for up to +/- 26 weeks from the current date. Response will include any forecast which spans the specified week
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedule:generate, wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecasts(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastsParams, options?: RequestOptions): Promise<Schemas.BuShortTermForecastListing> {
    return this.http.request<Schemas.BuShortTermForecastListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId },
    });
  }

  /**
   * Generate a short term forecast
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shortTermForecast:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-generate
   */
  async postWorkforcemanagementBusinessunitWeekShorttermforecastsGenerate(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsGenerateParams, options?: RequestOptions): Promise<Schemas.AsyncForecastOperationResult> {
    return this.http.request<Schemas.AsyncForecastOperationResult>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Starts importing the uploaded short term forecast
   *
   * Call after uploading the forecast data to the url supplied by the /import/uploadurl route
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shortTermForecast:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import
   */
  async postWorkforcemanagementBusinessunitWeekShorttermforecastsImport(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsImportParams, options?: RequestOptions): Promise<Schemas.ImportForecastResponse> {
    return this.http.request<Schemas.ImportForecastResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId },
      body: params.body,
    });
  }

  /**
   * Creates a signed upload URL for importing a short term forecast
   *
   * Once the upload is complete, call the /import route to start the short term forecast import process
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shortTermForecast:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import-uploadurl
   */
  async postWorkforcemanagementBusinessunitWeekShorttermforecastsImportUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastsImportUploadurlParams, options?: RequestOptions): Promise<Schemas.ImportForecastUploadResponse> {
    return this.http.request<Schemas.ImportForecastUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId },
      body: params.body,
    });
  }

  /**
   * Get a short term forecast
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecast(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastParams, options?: RequestOptions): Promise<Schemas.BuShortTermForecast> {
    return this.http.request<Schemas.BuShortTermForecast>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Delete a short term forecast
   *
   * Must not be tied to any schedules
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shortTermForecast:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
   */
  async deleteWorkforcemanagementBusinessunitWeekShorttermforecast(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitWeekShorttermforecastParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
    });
  }

  /**
   * Copy a short term forecast
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shortTermForecast:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--copy
   */
  async postWorkforcemanagementBusinessunitWeekShorttermforecastCopy(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekShorttermforecastCopyParams, options?: RequestOptions): Promise<Schemas.AsyncForecastOperationResult> {
    return this.http.request<Schemas.AsyncForecastOperationResult>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the result of a short term forecast calculation
   *
   * Includes modifications unless you pass the doNotApplyModifications query parameter
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--data
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecastData(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastDataParams, options?: RequestOptions): Promise<Schemas.BuForecastResultResponse> {
    return this.http.request<Schemas.BuForecastResultResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gets the forecast generation results
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--generationresults
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecastGenerationresults(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastGenerationresultsParams, options?: RequestOptions): Promise<Schemas.BuForecastGenerationResult> {
    return this.http.request<Schemas.BuForecastGenerationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
    });
  }

  /**
   * Get the result of a long term forecast calculation
   *
   * Includes modifications unless you pass the doNotApplyModifications query parameter
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--longtermforecastdata
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecastLongtermforecastdata(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastLongtermforecastdataParams, options?: RequestOptions): Promise<Schemas.LongTermForecastResultResponse> {
    return this.http.request<Schemas.LongTermForecastResultResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gets the forecast planning group snapshot
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--planninggroups
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecastPlanninggroups(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastPlanninggroupsParams, options?: RequestOptions): Promise<Schemas.ForecastPlanningGroupsResponse> {
    return this.http.request<Schemas.ForecastPlanningGroupsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
    });
  }

  /**
   * Get the staffing requirement by planning group for a forecast
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:staffingRequirement:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--staffingrequirement
   */
  async getWorkforcemanagementBusinessunitWeekShorttermforecastStaffingrequirement(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekShorttermforecastStaffingrequirementParams, options?: RequestOptions): Promise<Schemas.BuForecastStaffingRequirementsResultResponse> {
    return this.http.request<Schemas.BuForecastStaffingRequirementsResultResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement",
      pathParams: { businessUnitId: params.businessUnitId, weekDateId: params.weekDateId, forecastId: params.forecastId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { weekNumbers: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the list of week schedules for the specified week
   *
   * Use "recent" (without quotes) for the `weekId` path parameter to fetch all schedules for up to +/- 26 weeks from the current date. Response will include any schedule which spans the specified week
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
   */
  async getWorkforcemanagementBusinessunitWeekSchedules(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulesParams, options?: RequestOptions): Promise<Schemas.BuScheduleListing> {
    return this.http.request<Schemas.BuScheduleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a blank schedule
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
   */
  async postWorkforcemanagementBusinessunitWeekSchedules(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesParams, options?: RequestOptions): Promise<Schemas.BuScheduleMetadata> {
    return this.http.request<Schemas.BuScheduleMetadata>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId },
      body: params.body,
    });
  }

  /**
   * Generate a schedule
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-generate
   */
  async postWorkforcemanagementBusinessunitWeekSchedulesGenerate(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesGenerateParams, options?: RequestOptions): Promise<Schemas.BuAsyncScheduleRunResponse> {
    return this.http.request<Schemas.BuAsyncScheduleRunResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId },
      body: params.body,
    });
  }

  /**
   * Starts processing a schedule import
   *
   * Call after uploading the schedule data to the url supplied by the /import/uploadurl route
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import
   */
  async postWorkforcemanagementBusinessunitWeekSchedulesImport(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesImportParams, options?: RequestOptions): Promise<Schemas.ScheduleUploadProcessingResponse> {
    return this.http.request<Schemas.ScheduleUploadProcessingResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId },
      body: params.body,
    });
  }

  /**
   * Creates a signed upload URL for importing a schedule
   *
   * Once the upload is complete, call the /import route to start the schedule import process
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import-uploadurl
   */
  async postWorkforcemanagementBusinessunitWeekSchedulesImportUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulesImportUploadurlParams, options?: RequestOptions): Promise<Schemas.ImportScheduleUploadResponse> {
    return this.http.request<Schemas.ImportScheduleUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId },
      body: params.body,
    });
  }

  /**
   * Get the metadata for the schedule, describing which management units and agents are in the scheduleSchedule data can then be loaded with the query route
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
   */
  async getWorkforcemanagementBusinessunitWeekSchedule(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleParams, options?: RequestOptions): Promise<Schemas.BuScheduleMetadata> {
    return this.http.request<Schemas.BuScheduleMetadata>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Delete a schedule
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
   */
  async deleteWorkforcemanagementBusinessunitWeekSchedule(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitWeekScheduleParams, options?: RequestOptions): Promise<Schemas.BuAsyncScheduleResponse | void> {
    return this.http.request<Schemas.BuAsyncScheduleResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
    });
  }

  /**
   * Loads agent schedule data from the schedule. Used in combination with the metadata route
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--agentschedules-query
   */
  async postWorkforcemanagementBusinessunitWeekScheduleAgentschedulesQuery(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleAgentschedulesQueryParams, options?: RequestOptions): Promise<Schemas.BuAsyncAgentSchedulesQueryResponse> {
    return this.http.request<Schemas.BuAsyncAgentSchedulesQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Copy a schedule
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--copy
   */
  async postWorkforcemanagementBusinessunitWeekScheduleCopy(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleCopyParams, options?: RequestOptions): Promise<Schemas.BuAsyncScheduleResponse> {
    return this.http.request<Schemas.BuAsyncScheduleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Get the generation results for a generated schedule
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--generationresults
   */
  async getWorkforcemanagementBusinessunitWeekScheduleGenerationresults(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleGenerationresultsParams, options?: RequestOptions): Promise<Schemas.ScheduleGenerationResult> {
    return this.http.request<Schemas.ScheduleGenerationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
    });
  }

  /**
   * Get the headcount forecast by planning group for the schedule
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--headcountforecast
   */
  async getWorkforcemanagementBusinessunitWeekScheduleHeadcountforecast(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleHeadcountforecastParams, options?: RequestOptions): Promise<Schemas.BuHeadcountForecastResponse> {
    return this.http.request<Schemas.BuHeadcountForecastResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Loads agent's schedule history.
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--history-agents--agentId-
   */
  async getWorkforcemanagementBusinessunitWeekScheduleHistoryAgent(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekScheduleHistoryAgentParams, options?: RequestOptions): Promise<Schemas.BuAgentScheduleHistoryResponse> {
    return this.http.request<Schemas.BuAgentScheduleHistoryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId, agentId: params.agentId },
    });
  }

  /**
   * Get the performance prediction for the associated schedule
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions
   */
  async getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictions(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsParams, options?: RequestOptions): Promise<Schemas.PerformancePredictionResponse> {
    return this.http.request<Schemas.PerformancePredictionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
    });
  }

  /**
   * Request a daily recalculation of the performance prediction for the associated schedule
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations
   */
  async postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculations(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationsParams, options?: RequestOptions): Promise<Schemas.PerformancePredictionRecalculationResponse> {
    return this.http.request<Schemas.PerformancePredictionRecalculationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Upload daily activity changes to be able to request a performance prediction recalculation
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations-uploadurl
   */
  async postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationsUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationsUploadurlParams, options?: RequestOptions): Promise<Schemas.PerformancePredictionRecalculationUploadResponse> {
    return this.http.request<Schemas.PerformancePredictionRecalculationUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Get recalculated performance prediction result
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations--recalculationId-
   */
  async getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculation(params: WorkforceManagement_getWorkforcemanagementBusinessunitWeekSchedulePerformancepredictionsRecalculationParams, options?: RequestOptions): Promise<Schemas.PerformancePredictionRecalculationResponse> {
    return this.http.request<Schemas.PerformancePredictionRecalculationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId, recalculationId: params.recalculationId },
    });
  }

  /**
   * Start a rescheduling run
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:generate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--reschedule
   */
  async postWorkforcemanagementBusinessunitWeekScheduleReschedule(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleRescheduleParams, options?: RequestOptions): Promise<Schemas.BuAsyncScheduleRunResponse> {
    return this.http.request<Schemas.BuAsyncScheduleRunResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Starts processing a schedule update
   *
   * Call after uploading the schedule data to the url supplied by the /update/uploadurl route
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update
   */
  async postWorkforcemanagementBusinessunitWeekScheduleUpdate(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleUpdateParams, options?: RequestOptions): Promise<Schemas.BuAsyncScheduleResponse> {
    return this.http.request<Schemas.BuAsyncScheduleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Creates a signed upload URL for updating a schedule
   *
   * Once the upload is complete, call the /{scheduleId}/update route to start the schedule update process
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update-uploadurl
   */
  async postWorkforcemanagementBusinessunitWeekScheduleUpdateUploadurl(params: WorkforceManagement_postWorkforcemanagementBusinessunitWeekScheduleUpdateUploadurlParams, options?: RequestOptions): Promise<Schemas.UpdateScheduleUploadResponse> {
    return this.http.request<Schemas.UpdateScheduleUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl",
      pathParams: { businessUnitId: params.businessUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Get list of work plan bids
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
   */
  async getWorkforcemanagementBusinessunitWorkplanbids(params: WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidsParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidListResponse> {
    return this.http.request<Schemas.WorkPlanBidListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids",
      pathParams: { businessUnitId: params.businessUnitId },
    });
  }

  /**
   * Create a new work plan bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
   */
  async postWorkforcemanagementBusinessunitWorkplanbids(params: WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidsParams, options?: RequestOptions): Promise<Schemas.WorkPlanBid> {
    return this.http.request<Schemas.WorkPlanBid>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids",
      pathParams: { businessUnitId: params.businessUnitId },
      body: params.body,
    });
  }

  /**
   * Get a work plan bid
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
   */
  async getWorkforcemanagementBusinessunitWorkplanbid(params: WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidParams, options?: RequestOptions): Promise<Schemas.WorkPlanBid> {
    return this.http.request<Schemas.WorkPlanBid>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Update work plan bid
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
   */
  async patchWorkforcemanagementBusinessunitWorkplanbid(params: WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidParams, options?: RequestOptions): Promise<Schemas.WorkPlanBid> {
    return this.http.request<Schemas.WorkPlanBid>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Delete a work plan bid
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
   */
  async deleteWorkforcemanagementBusinessunitWorkplanbid(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitWorkplanbidParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Copy a work plan bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--copy
   */
  async postWorkforcemanagementBusinessunitWorkplanbidCopy(params: WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidCopyParams, options?: RequestOptions): Promise<Schemas.WorkPlanBid> {
    return this.http.request<Schemas.WorkPlanBid>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Add a bid group in a given work plan bid
   *
   * `POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBidGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups
   */
  async postWorkforcemanagementBusinessunitWorkplanbidGroups(params: WorkforceManagement_postWorkforcemanagementBusinessunitWorkplanbidGroupsParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidGroupResponse> {
    return this.http.request<Schemas.WorkPlanBidGroupResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Get summary of bid groups that belong to a work plan bid
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups-summary
   */
  async getWorkforcemanagementBusinessunitWorkplanbidGroupsSummary(params: WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupsSummaryParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidGroupSummaryList> {
    return this.http.request<Schemas.WorkPlanBidGroupSummaryList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId },
    });
  }

  /**
   * Get a bid group by bid group Id
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
   */
  async getWorkforcemanagementBusinessunitWorkplanbidGroup(params: WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidGroupResponse> {
    return this.http.request<Schemas.WorkPlanBidGroupResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
    });
  }

  /**
   * Update a bid group by bid group Id
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBidGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
   */
  async patchWorkforcemanagementBusinessunitWorkplanbidGroup(params: WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidGroupParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidGroupResponse> {
    return this.http.request<Schemas.WorkPlanBidGroupResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
      body: params.body,
    });
  }

  /**
   * Delete a bid group by bid group Id
   *
   * `DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBidGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
   */
  async deleteWorkforcemanagementBusinessunitWorkplanbidGroup(params: WorkforceManagement_deleteWorkforcemanagementBusinessunitWorkplanbidGroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
    });
  }

  /**
   * Gets the work plan preferences of all the agents in the work plan bid group
   *
   * `GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBidGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
   */
  async getWorkforcemanagementBusinessunitWorkplanbidGroupPreferences(params: WorkforceManagement_getWorkforcemanagementBusinessunitWorkplanbidGroupPreferencesParams, options?: RequestOptions): Promise<Schemas.AdminAgentWorkPlanPreferenceResponse> {
    return this.http.request<Schemas.AdminAgentWorkPlanPreferenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
    });
  }

  /**
   * Overrides the assigned work plan for the specified agents
   *
   * `PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBidGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
   */
  async patchWorkforcemanagementBusinessunitWorkplanbidGroupPreferences(params: WorkforceManagement_patchWorkforcemanagementBusinessunitWorkplanbidGroupPreferencesParams, options?: RequestOptions): Promise<Schemas.AdminAgentWorkPlanPreferenceResponse> {
    return this.http.request<Schemas.AdminAgentWorkPlanPreferenceResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences",
      pathParams: { businessUnitId: params.businessUnitId, bidId: params.bidId, bidGroupId: params.bidGroupId },
      body: params.body,
    });
  }

  /**
   * Get ics formatted calendar based on shareable link
   *
   * `GET /api/v2/workforcemanagement/calendar/data/ics`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-data-ics
   */
  async getWorkforcemanagementCalendarDataIcs(params: WorkforceManagement_getWorkforcemanagementCalendarDataIcsParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/calendar/data/ics",
      query: params.query as Record<string, QueryParamValue> | undefined,
      accept: "text/calendar",
    });
  }

  /**
   * Get existing calendar link for the current user
   *
   * `GET /api/v2/workforcemanagement/calendar/url/ics`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-url-ics
   */
  async getWorkforcemanagementCalendarUrlIcs(options?: RequestOptions): Promise<Schemas.CalendarUrlResponse> {
    return this.http.request<Schemas.CalendarUrlResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/calendar/url/ics",
    });
  }

  /**
   * Create a newly generated calendar link for the current user; if the current user has previously generated one, the generated link will be returned
   *
   * `POST /api/v2/workforcemanagement/calendar/url/ics`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-calendar-url-ics
   */
  async postWorkforcemanagementCalendarUrlIcs(params: WorkforceManagement_postWorkforcemanagementCalendarUrlIcsParams = {}, options?: RequestOptions): Promise<Schemas.CalendarUrlResponse> {
    return this.http.request<Schemas.CalendarUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/calendar/url/ics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Disable generated calendar link for the current user
   *
   * `DELETE /api/v2/workforcemanagement/calendar/url/ics`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): wfm:agentSchedule:sync
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-calendar-url-ics
   */
  async deleteWorkforcemanagementCalendarUrlIcs(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/calendar/url/ics",
    });
  }

  /**
   * Retrieves all delete job status for historical data
   *
   * `GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
   */
  async getWorkforcemanagementHistoricaldataBulkRemoveJobs(options?: RequestOptions): Promise<Schemas.HistoricalImportOverallDeleteStatusResponse> {
    return this.http.request<Schemas.HistoricalImportOverallDeleteStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs",
    });
  }

  /**
   * Delete the list of the historical data import entries
   *
   * `POST /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
   */
  async postWorkforcemanagementHistoricaldataBulkRemoveJobs(params: WorkforceManagement_postWorkforcemanagementHistoricaldataBulkRemoveJobsParams, options?: RequestOptions): Promise<Schemas.HistoricalImportDeleteFilesJobResponse> {
    return this.http.request<Schemas.HistoricalImportDeleteFilesJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs",
      body: params.body,
    });
  }

  /**
   * Retrieves delete job status for historical data imports associated with the job id
   *
   * `GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs--jobId-
   */
  async getWorkforcemanagementHistoricaldataBulkRemoveJob(params: WorkforceManagement_getWorkforcemanagementHistoricaldataBulkRemoveJobParams, options?: RequestOptions): Promise<Schemas.HistoricalImportDeleteFilesJobResponse> {
    return this.http.request<Schemas.HistoricalImportDeleteFilesJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Retrieves status of the historical data imports of the organization
   *
   * `GET /api/v2/workforcemanagement/historicaldata/importstatus`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus
   */
  async getWorkforcemanagementHistoricaldataImportstatus(options?: RequestOptions): Promise<Schemas.HistoricalImportStatusListing> {
    return this.http.request<Schemas.HistoricalImportStatusListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/historicaldata/importstatus",
    });
  }

  /**
   * Retrieves status of the historical data imports associated with job id
   *
   * `GET /api/v2/workforcemanagement/historicaldata/importstatus/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus--jobId-
   */
  async getWorkforcemanagementHistoricaldataImportstatusJobId(params: WorkforceManagement_getWorkforcemanagementHistoricaldataImportstatusJobIdParams, options?: RequestOptions): Promise<Schemas.HistoricalImportStatusJobResponse> {
    return this.http.request<Schemas.HistoricalImportStatusJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/historicaldata/importstatus/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Trigger validation process for historical import
   *
   * `POST /api/v2/workforcemanagement/historicaldata/validate`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-validate
   */
  async postWorkforcemanagementHistoricaldataValidate(params: WorkforceManagement_postWorkforcemanagementHistoricaldataValidateParams, options?: RequestOptions): Promise<Schemas.ValidationServiceAsyncResponse> {
    return this.http.request<Schemas.ValidationServiceAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/historicaldata/validate",
      body: params.body,
    });
  }

  /**
   * Get integrations
   *
   * `GET /api/v2/workforcemanagement/integrations/hris`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris
   */
  async getWorkforcemanagementIntegrationsHris(options?: RequestOptions): Promise<Schemas.WfmIntegrationListing> {
    return this.http.request<Schemas.WfmIntegrationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/integrations/hris",
    });
  }

  /**
   * Query the results of time off types job
   *
   * `GET /api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris-timeofftypes-jobs--jobId-
   */
  async getWorkforcemanagementIntegrationsHrisTimeofftypesJob(params: WorkforceManagement_getWorkforcemanagementIntegrationsHrisTimeofftypesJobParams, options?: RequestOptions): Promise<Schemas.HrisTimeOffTypesJobResponse> {
    return this.http.request<Schemas.HrisTimeOffTypesJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get list of time off types configured in integration
   *
   * `POST /api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-integrations-hris--hrisIntegrationId--timeofftypes-jobs
   */
  async postWorkforcemanagementIntegrationsHriTimeofftypesJobs(params: WorkforceManagement_postWorkforcemanagementIntegrationsHriTimeofftypesJobsParams, options?: RequestOptions): Promise<Schemas.HrisTimeOffTypesResponse> {
    return this.http.request<Schemas.HrisTimeOffTypesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs",
      pathParams: { hrisIntegrationId: params.hrisIntegrationId },
    });
  }

  /**
   * Get management units
   *
   * `GET /api/v2/workforcemanagement/managementunits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits
   */
  async getWorkforcemanagementManagementunits(params: WorkforceManagement_getWorkforcemanagementManagementunitsParams = {}, options?: RequestOptions): Promise<Schemas.ManagementUnitListing> {
    return this.http.request<Schemas.ManagementUnitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a management unit
   *
   * It may take a minute or two for a new management unit to be available for api operations
   *
   * `POST /api/v2/workforcemanagement/managementunits`
   * OAuth Scopes: workforce-management
   * Permissions (ALL): wfm:managementUnit:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits
   */
  async postWorkforcemanagementManagementunits(params: WorkforceManagement_postWorkforcemanagementManagementunitsParams, options?: RequestOptions): Promise<Schemas.ManagementUnit> {
    return this.http.request<Schemas.ManagementUnit>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits",
      body: params.body,
    });
  }

  /**
   * Get management units across divisions
   *
   * `GET /api/v2/workforcemanagement/managementunits/divisionviews`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:managementUnit:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits-divisionviews
   */
  async getWorkforcemanagementManagementunitsDivisionviews(params: WorkforceManagement_getWorkforcemanagementManagementunitsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ManagementUnitListing> {
    return this.http.request<Schemas.ManagementUnitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get management unit
   *
   * settings.shortTermForecasting is deprecated and now lives on the business unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId-
   */
  async getWorkforcemanagementManagementunit(params: WorkforceManagement_getWorkforcemanagementManagementunitParams, options?: RequestOptions): Promise<Schemas.ManagementUnit> {
    return this.http.request<Schemas.ManagementUnit>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update the requested management unit
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:managementUnit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId-
   */
  async patchWorkforcemanagementManagementunit(params: WorkforceManagement_patchWorkforcemanagementManagementunitParams, options?: RequestOptions): Promise<Schemas.ManagementUnit> {
    return this.http.request<Schemas.ManagementUnit>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Delete management unit
   *
   * `DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:managementUnit:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId-
   */
  async deleteWorkforcemanagementManagementunit(params: WorkforceManagement_deleteWorkforcemanagementManagementunitParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Deprecated: Instead use /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes. Get the list of activity codes
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--activitycodes
   */
  async getWorkforcemanagementManagementunitActivitycodes(params: WorkforceManagement_getWorkforcemanagementManagementunitActivitycodesParams, options?: RequestOptions): Promise<Schemas.ActivityCodeContainer> {
    return this.http.request<Schemas.ActivityCodeContainer>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Get a list of user schedule adherence records for the requested management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:realtimeAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--adherence
   */
  async getWorkforcemanagementManagementunitAdherence(params: WorkforceManagement_getWorkforcemanagementManagementunitAdherenceParams, options?: RequestOptions): Promise<Schemas.UserScheduleAdherenceListing> {
    return this.http.request<Schemas.UserScheduleAdherenceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update agent configurations
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents
   */
  async patchWorkforcemanagementManagementunitAgents(params: WorkforceManagement_patchWorkforcemanagementManagementunitAgentsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Updates agent work plan configuration
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-bulk
   */
  async patchWorkforcemanagementManagementunitAgentsWorkplansBulk(params: WorkforceManagement_patchWorkforcemanagementManagementunitAgentsWorkplansBulkParams, options?: RequestOptions): Promise<Schemas.UpdateMuAgentWorkPlansBatchResponse> {
    return this.http.request<Schemas.UpdateMuAgentWorkPlansBatchResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Get agents work plans configuration
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-query
   */
  async postWorkforcemanagementManagementunitAgentsWorkplansQuery(params: WorkforceManagement_postWorkforcemanagementManagementunitAgentsWorkplansQueryParams, options?: RequestOptions): Promise<Schemas.AgentsWorkPlansResponse> {
    return this.http.request<Schemas.AgentsWorkPlansResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get data for agent in the management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId-
   */
  async getWorkforcemanagementManagementunitAgent(params: WorkforceManagement_getWorkforcemanagementManagementunitAgentParams, options?: RequestOptions): Promise<Schemas.WfmAgent> {
    return this.http.request<Schemas.WfmAgent>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}",
      pathParams: { managementUnitId: params.managementUnitId, agentId: params.agentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets all the shift trades for a given agent
   *
   * Deprecated. Use new route instead (/businessunits/{businessUnitId}/shifttrading/trades/query/jobs)
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId--shifttrades
   */
  async getWorkforcemanagementManagementunitAgentShifttrades(params: WorkforceManagement_getWorkforcemanagementManagementunitAgentShifttradesParams, options?: RequestOptions): Promise<Schemas.ShiftTradeListResponse> {
    return this.http.request<Schemas.ShiftTradeListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades",
      pathParams: { managementUnitId: params.managementUnitId, agentId: params.agentId },
    });
  }

  /**
   * Query published schedules for given given time range for set of users
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agentschedules-search
   */
  async postWorkforcemanagementManagementunitAgentschedulesSearch(params: WorkforceManagement_postWorkforcemanagementManagementunitAgentschedulesSearchParams, options?: RequestOptions): Promise<Schemas.BuAsyncAgentSchedulesSearchResponse> {
    return this.http.request<Schemas.BuAsyncAgentSchedulesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Gets the decision metrics of all user in given management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:decisionMetrics:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--decisionmetrics
   */
  async getWorkforcemanagementManagementunitDecisionmetrics(params: WorkforceManagement_getWorkforcemanagementManagementunitDecisionmetricsParams, options?: RequestOptions): Promise<Schemas.DecisionMetricsResponse> {
    return this.http.request<Schemas.DecisionMetricsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Request a historical adherence report
   *
   * The maximum supported range for historical adherence queries is 31 days, or 7 days with includeExceptions = true
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:historicalAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--historicaladherencequery
   */
  async postWorkforcemanagementManagementunitHistoricaladherencequery(params: WorkforceManagement_postWorkforcemanagementManagementunitHistoricaladherencequeryParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalAdherenceResponse> {
    return this.http.request<Schemas.WfmHistoricalAdherenceResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Move the requested management unit to a new business unit
   *
   * Returns status 200 if the management unit is already in the requested business unit
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/move`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:managementUnit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--move
   */
  async postWorkforcemanagementManagementunitMove(params: WorkforceManagement_postWorkforcemanagementManagementunitMoveParams, options?: RequestOptions): Promise<Schemas.MoveManagementUnitResponse> {
    return this.http.request<Schemas.MoveManagementUnitResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/move",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Query published schedules for given given time range for set of users
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--schedules-search
   */
  async postWorkforcemanagementManagementunitSchedulesSearch(params: WorkforceManagement_postWorkforcemanagementManagementunitSchedulesSearchParams, options?: RequestOptions): Promise<Schemas.UserScheduleContainer> {
    return this.http.request<Schemas.UserScheduleContainer>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Get admin self-scheduling settings for a management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:selfScheduleSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
   */
  async getWorkforcemanagementManagementunitSelfscheduleSettings(params: WorkforceManagement_getWorkforcemanagementManagementunitSelfscheduleSettingsParams, options?: RequestOptions): Promise<Schemas.SelfScheduleManagementUnitSettings> {
    return this.http.request<Schemas.SelfScheduleManagementUnitSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Update admin self-scheduling settings for a management unit
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:selfScheduleSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
   */
  async patchWorkforcemanagementManagementunitSelfscheduleSettings(params: WorkforceManagement_patchWorkforcemanagementManagementunitSelfscheduleSettingsParams, options?: RequestOptions): Promise<Schemas.SelfScheduleManagementUnitSettings> {
    return this.http.request<Schemas.SelfScheduleManagementUnitSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a summary of all shift trades in the matched state
   *
   * Deprecated. Use new route instead (/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs)
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-matched
   */
  async getWorkforcemanagementManagementunitShifttradesMatched(params: WorkforceManagement_getWorkforcemanagementManagementunitShifttradesMatchedParams, options?: RequestOptions): Promise<Schemas.ShiftTradeMatchesSummaryResponse> {
    return this.http.request<Schemas.ShiftTradeMatchesSummaryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Gets list of users available for whom you can send direct shift trade requests
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-users
   */
  async getWorkforcemanagementManagementunitShifttradesUsers(params: WorkforceManagement_getWorkforcemanagementManagementunitShifttradesUsersParams, options?: RequestOptions): Promise<Schemas.WfmUserEntityListing> {
    return this.http.request<Schemas.WfmUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Request a historical shrinkage report
   *
   * The maximum supported range for historical shrinkage queries is up to 32 days. Historical Shrinkage for a given date range can be queried in two modes - granular and aggregated. To see granular shrinkage information, provide granularity in the request body.
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shrinkage:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--shrinkage-jobs
   */
  async postWorkforcemanagementManagementunitShrinkageJobs(params: WorkforceManagement_postWorkforcemanagementManagementunitShrinkageJobsParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalShrinkageResponse> {
    return this.http.request<Schemas.WfmHistoricalShrinkageResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a list of time off limit objects under management unit.
   *
   * Currently only one time off limit object is allowed under management unit, so the list contains either 0 or 1 element. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits instead
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
   */
  async getWorkforcemanagementManagementunitTimeofflimits(params: WorkforceManagement_getWorkforcemanagementManagementunitTimeofflimitsParams, options?: RequestOptions): Promise<Schemas.TimeOffLimitListing> {
    return this.http.request<Schemas.TimeOffLimitListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Creates a new time off limit object under management unit.
   *
   * Only one limit object is allowed under management unit, so an attempt to create second object will fail. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits instead
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
   */
  async postWorkforcemanagementManagementunitTimeofflimits(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeofflimitsParams, options?: RequestOptions): Promise<Schemas.TimeOffLimit> {
    return this.http.request<Schemas.TimeOffLimit>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Retrieves time off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits-values-query
   */
  async postWorkforcemanagementManagementunitTimeofflimitsValuesQuery(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeofflimitsValuesQueryParams, options?: RequestOptions): Promise<Schemas.QueryTimeOffLimitValuesResponse> {
    return this.http.request<Schemas.QueryTimeOffLimitValuesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a time off limit object
   *
   * Returns properties of time off limit object, but not daily values. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId} instead
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffLimit:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
   */
  async getWorkforcemanagementManagementunitTimeofflimit(params: WorkforceManagement_getWorkforcemanagementManagementunitTimeofflimitParams, options?: RequestOptions): Promise<Schemas.TimeOffLimit> {
    return this.http.request<Schemas.TimeOffLimit>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffLimitId: params.timeOffLimitId },
    });
  }

  /**
   * Updates a time off limit object.
   *
   * Updates time off limit object properties, but not daily values. Deprecated: Updating defaultLimitMinutes is no longer supported
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
   */
  async patchWorkforcemanagementManagementunitTimeofflimit(params: WorkforceManagement_patchWorkforcemanagementManagementunitTimeofflimitParams, options?: RequestOptions): Promise<Schemas.TimeOffLimit> {
    return this.http.request<Schemas.TimeOffLimit>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Deletes a time off limit object. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId} instead
   *
   * `DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
   */
  async deleteWorkforcemanagementManagementunitTimeofflimit(params: WorkforceManagement_deleteWorkforcemanagementManagementunitTimeofflimitParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffLimitId: params.timeOffLimitId },
    });
  }

  /**
   * Sets daily values for a date range of time off limit object
   *
   * Note that only limit daily values can be set through API, allocated and waitlisted values are read-only for time off limit API. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values instead
   *
   * `PUT /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffLimit:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId--values
   */
  async putWorkforcemanagementManagementunitTimeofflimitValues(params: WorkforceManagement_putWorkforcemanagementManagementunitTimeofflimitValuesParams, options?: RequestOptions): Promise<Schemas.TimeOffLimit> {
    return this.http.request<Schemas.TimeOffLimit>({
      ...options,
      method: "PUT",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values",
      pathParams: { managementUnitId: params.managementUnitId, timeOffLimitId: params.timeOffLimitId },
      body: params.body,
    });
  }

  /**
   * Gets a list of time off plans. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffPlan:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
   */
  async getWorkforcemanagementManagementunitTimeoffplans(params: WorkforceManagement_getWorkforcemanagementManagementunitTimeoffplansParams, options?: RequestOptions): Promise<Schemas.TimeOffPlanListing> {
    return this.http.request<Schemas.TimeOffPlanListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Creates a new time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
   */
  async postWorkforcemanagementManagementunitTimeoffplans(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffplansParams, options?: RequestOptions): Promise<Schemas.TimeOffPlan> {
    return this.http.request<Schemas.TimeOffPlan>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Gets a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffPlan:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
   */
  async getWorkforcemanagementManagementunitTimeoffplan(params: WorkforceManagement_getWorkforcemanagementManagementunitTimeoffplanParams, options?: RequestOptions): Promise<Schemas.TimeOffPlan> {
    return this.http.request<Schemas.TimeOffPlan>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffPlanId: params.timeOffPlanId },
    });
  }

  /**
   * Updates a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
   */
  async patchWorkforcemanagementManagementunitTimeoffplan(params: WorkforceManagement_patchWorkforcemanagementManagementunitTimeoffplanParams, options?: RequestOptions): Promise<Schemas.TimeOffPlan> {
    return this.http.request<Schemas.TimeOffPlan>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffPlanId: params.timeOffPlanId },
      body: params.body,
    });
  }

  /**
   * Deletes a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead
   *
   * `DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffPlan:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
   */
  async deleteWorkforcemanagementManagementunitTimeoffplan(params: WorkforceManagement_deleteWorkforcemanagementManagementunitTimeoffplanParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, timeOffPlanId: params.timeOffPlanId },
    });
  }

  /**
   * Create a new time off request
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffRequest:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests
   */
  async postWorkforcemanagementManagementunitTimeoffrequests(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestList> {
    return this.http.request<Schemas.TimeOffRequestList>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Evaluate a list of time-off requests for auto-approval
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffRequest:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-evaluate-jobs
   */
  async postWorkforcemanagementManagementunitTimeoffrequestsEvaluateJobs(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsEvaluateJobsParams, options?: RequestOptions): Promise<Schemas.EvaluateTimeOffJobResponse> {
    return this.http.request<Schemas.EvaluateTimeOffJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Retrieves integration statuses for a list of time off requests
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-integrationstatus-query
   */
  async postWorkforcemanagementManagementunitTimeoffrequestsIntegrationstatusQuery(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsIntegrationstatusQueryParams, options?: RequestOptions): Promise<Schemas.UserTimeOffIntegrationStatusResponseListing> {
    return this.http.request<Schemas.UserTimeOffIntegrationStatusResponseListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Fetches time off requests matching the conditions specified in the request body
   *
   * Request body requires one of the following: statuses == [Pending] or date range to be specified and less than or equal to 33 days. All other fields are filters
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-query
   */
  async postWorkforcemanagementManagementunitTimeoffrequestsQuery(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsQueryParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestListing> {
    return this.http.request<Schemas.TimeOffRequestListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Retrieves daily waitlist position for a list of time off requests
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-waitlistpositions-query
   */
  async postWorkforcemanagementManagementunitTimeoffrequestsWaitlistpositionsQuery(params: WorkforceManagement_postWorkforcemanagementManagementunitTimeoffrequestsWaitlistpositionsQueryParams, options?: RequestOptions): Promise<Schemas.WaitlistPositionListing> {
    return this.http.request<Schemas.WaitlistPositionListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Set integration status for a time off request.
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffRequest:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests--timeOffRequestId--users--userId--integrationstatus
   */
  async patchWorkforcemanagementManagementunitTimeoffrequestUserIntegrationstatus(params: WorkforceManagement_patchWorkforcemanagementManagementunitTimeoffrequestUserIntegrationstatusParams, options?: RequestOptions): Promise<Schemas.UserTimeOffIntegrationStatusResponse> {
    return this.http.request<Schemas.UserTimeOffIntegrationStatusResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus",
      pathParams: { managementUnitId: params.managementUnitId, timeOffRequestId: params.timeOffRequestId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update management unit availability settings
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:managementUnit:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--unavailabletimes-settings
   */
  async patchWorkforcemanagementManagementunitUnavailabletimesSettings(params: WorkforceManagement_patchWorkforcemanagementManagementunitUnavailabletimesSettingsParams, options?: RequestOptions): Promise<Schemas.ManagementUnitAvailabilitySettingsResponse> {
    return this.http.request<Schemas.ManagementUnitAvailabilitySettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Get users in the management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view, wfm:historicalAdherence:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:view, wfm:staffingGroup:view, wfm:timeOffRequest:view, wfm:workPlan:view, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users
   */
  async getWorkforcemanagementManagementunitUsers(params: WorkforceManagement_getWorkforcemanagementManagementunitUsersParams, options?: RequestOptions): Promise<Schemas.WfmUserEntityListing> {
    return this.http.request<Schemas.WfmUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users",
      pathParams: { managementUnitId: params.managementUnitId },
    });
  }

  /**
   * Query time off balances for a given user for specified activity code and dates
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffbalance-jobs
   */
  async postWorkforcemanagementManagementunitUserTimeoffbalanceJobs(params: WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffbalanceJobsParams, options?: RequestOptions): Promise<Schemas.TimeOffBalancesResponse> {
    return this.http.request<Schemas.TimeOffBalancesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get a list of time off requests for a given user
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests
   */
  async getWorkforcemanagementManagementunitUserTimeoffrequests(params: WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestsParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestList> {
    return this.http.request<Schemas.TimeOffRequestList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId },
    });
  }

  /**
   * Estimates available time off for an agent
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests-estimate
   */
  async postWorkforcemanagementManagementunitUserTimeoffrequestsEstimate(params: WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffrequestsEstimateParams, options?: RequestOptions): Promise<Schemas.EstimateAvailableTimeOffResponse> {
    return this.http.request<Schemas.EstimateAvailableTimeOffResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a time off request
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
   */
  async getWorkforcemanagementManagementunitUserTimeoffrequest(params: WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestResponse> {
    return this.http.request<Schemas.TimeOffRequestResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId, timeOffRequestId: params.timeOffRequestId },
    });
  }

  /**
   * Update a time off request
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:timeOffRequest:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
   */
  async patchWorkforcemanagementManagementunitUserTimeoffrequest(params: WorkforceManagement_patchWorkforcemanagementManagementunitUserTimeoffrequestParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestResponse> {
    return this.http.request<Schemas.TimeOffRequestResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId, timeOffRequestId: params.timeOffRequestId },
      body: params.body,
    });
  }

  /**
   * Query time off balances for dates spanned by a given time off request
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeoffbalance-jobs
   */
  async postWorkforcemanagementManagementunitUserTimeoffrequestTimeoffbalanceJobs(params: WorkforceManagement_postWorkforcemanagementManagementunitUserTimeoffrequestTimeoffbalanceJobsParams, options?: RequestOptions): Promise<Schemas.TimeOffBalancesResponse> {
    return this.http.request<Schemas.TimeOffBalancesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId, timeOffRequestId: params.timeOffRequestId },
    });
  }

  /**
   * Retrieves time off limit, allocated and waitlisted values according to specific time off request
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ALL): wfm:timeOffLimit:view, wfm:timeOffRequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeofflimits
   */
  async getWorkforcemanagementManagementunitUserTimeoffrequestTimeofflimits(params: WorkforceManagement_getWorkforcemanagementManagementunitUserTimeoffrequestTimeofflimitsParams, options?: RequestOptions): Promise<Schemas.QueryTimeOffLimitValuesResponse> {
    return this.http.request<Schemas.QueryTimeOffLimitValuesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits",
      pathParams: { managementUnitId: params.managementUnitId, userId: params.userId, timeOffRequestId: params.timeOffRequestId },
    });
  }

  /**
   * Gets all the shift trades for a given week
   *
   * Deprecated. Use new route instead (/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs)
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
   */
  async getWorkforcemanagementManagementunitWeekShifttrades(params: WorkforceManagement_getWorkforcemanagementManagementunitWeekShifttradesParams, options?: RequestOptions): Promise<Schemas.WeekShiftTradeListResponse> {
    return this.http.request<Schemas.WeekShiftTradeListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Adds a shift trade
   *
   * Deprecated. Use new route instead (/shifttrading/trades/jobs)
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
   */
  async postWorkforcemanagementManagementunitWeekShifttrades(params: WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesParams, options?: RequestOptions): Promise<Schemas.ShiftTradeResponse> {
    return this.http.request<Schemas.ShiftTradeResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId },
      body: params.body,
    });
  }

  /**
   * Searches for potential shift trade matches for the current agent
   *
   * Deprecated. Use new route instead (/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs)
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-search
   */
  async postWorkforcemanagementManagementunitWeekShifttradesSearch(params: WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesSearchParams, options?: RequestOptions): Promise<Schemas.SearchShiftTradesResponse> {
    return this.http.request<Schemas.SearchShiftTradesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Updates the state of a batch of shift trades
   *
   * Admin functionality is not supported with "mine". Deprecated. Use new route instead (/businessunits/{buId}/shifttrading/trades/state/bulk/jobs)
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-state-bulk
   */
  async postWorkforcemanagementManagementunitWeekShifttradesStateBulk(params: WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradesStateBulkParams, options?: RequestOptions): Promise<Schemas.BulkUpdateShiftTradeStateResponse> {
    return this.http.request<Schemas.BulkUpdateShiftTradeStateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Updates a shift trade. This route can only be called by the initiating agent
   *
   * Deprecated. Use new route instead (/shifttrading/trades/{tradeId}/jobs)
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId-
   */
  async patchWorkforcemanagementManagementunitWeekShifttrade(params: WorkforceManagement_patchWorkforcemanagementManagementunitWeekShifttradeParams, options?: RequestOptions): Promise<Schemas.ShiftTradeResponse> {
    return this.http.request<Schemas.ShiftTradeResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId, tradeId: params.tradeId },
      body: params.body,
    });
  }

  /**
   * Matches a shift trade. This route can only be called by the receiving agent
   *
   * Deprecated. Use new route instead (/shifttrading/trades/{tradeId}/match/jobs)
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId--match
   */
  async postWorkforcemanagementManagementunitWeekShifttradeMatch(params: WorkforceManagement_postWorkforcemanagementManagementunitWeekShifttradeMatchParams, options?: RequestOptions): Promise<Schemas.MatchShiftTradeResponse> {
    return this.http.request<Schemas.MatchShiftTradeResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match",
      pathParams: { managementUnitId: params.managementUnitId, weekDateId: params.weekDateId, tradeId: params.tradeId },
      body: params.body,
    });
  }

  /**
   * Deprecated.  Use the equivalent business unit resource instead. Get the list of schedules in a week in management unit
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules
   */
  async getWorkforcemanagementManagementunitWeekSchedules(params: WorkforceManagement_getWorkforcemanagementManagementunitWeekSchedulesParams, options?: RequestOptions): Promise<Schemas.WeekScheduleListResponse> {
    return this.http.request<Schemas.WeekScheduleListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules",
      pathParams: { managementUnitId: params.managementUnitId, weekId: params.weekId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Deprecated.  Use the equivalent business unit resource instead. Get a week schedule
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules--scheduleId-
   */
  async getWorkforcemanagementManagementunitWeekSchedule(params: WorkforceManagement_getWorkforcemanagementManagementunitWeekScheduleParams, options?: RequestOptions): Promise<Schemas.WeekScheduleResponse> {
    return this.http.request<Schemas.WeekScheduleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}",
      pathParams: { managementUnitId: params.managementUnitId, weekId: params.weekId, scheduleId: params.scheduleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get work plan rotations
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
   */
  async getWorkforcemanagementManagementunitWorkplanrotations(params: WorkforceManagement_getWorkforcemanagementManagementunitWorkplanrotationsParams, options?: RequestOptions): Promise<Schemas.WorkPlanRotationListResponse> {
    return this.http.request<Schemas.WorkPlanRotationListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new work plan rotation
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanRotation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
   */
  async postWorkforcemanagementManagementunitWorkplanrotations(params: WorkforceManagement_postWorkforcemanagementManagementunitWorkplanrotationsParams, options?: RequestOptions): Promise<Schemas.WorkPlanRotationResponse> {
    return this.http.request<Schemas.WorkPlanRotationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations",
      pathParams: { managementUnitId: params.managementUnitId },
      body: params.body,
    });
  }

  /**
   * Get a work plan rotation
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
   */
  async getWorkforcemanagementManagementunitWorkplanrotation(params: WorkforceManagement_getWorkforcemanagementManagementunitWorkplanrotationParams, options?: RequestOptions): Promise<Schemas.WorkPlanRotationResponse> {
    return this.http.request<Schemas.WorkPlanRotationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanRotationId: params.workPlanRotationId },
    });
  }

  /**
   * Update a work plan rotation
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanRotation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
   */
  async patchWorkforcemanagementManagementunitWorkplanrotation(params: WorkforceManagement_patchWorkforcemanagementManagementunitWorkplanrotationParams, options?: RequestOptions): Promise<Schemas.WorkPlanRotationResponse> {
    return this.http.request<Schemas.WorkPlanRotationResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanRotationId: params.workPlanRotationId },
      body: params.body,
    });
  }

  /**
   * Delete a work plan rotation
   *
   * `DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanRotation:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
   */
  async deleteWorkforcemanagementManagementunitWorkplanrotation(params: WorkforceManagement_deleteWorkforcemanagementManagementunitWorkplanrotationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanRotationId: params.workPlanRotationId },
    });
  }

  /**
   * Create a copy of work plan rotation
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanRotation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId--copy
   */
  async postWorkforcemanagementManagementunitWorkplanrotationCopy(params: WorkforceManagement_postWorkforcemanagementManagementunitWorkplanrotationCopyParams, options?: RequestOptions): Promise<Schemas.WorkPlanRotationResponse> {
    return this.http.request<Schemas.WorkPlanRotationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy",
      pathParams: { managementUnitId: params.managementUnitId, workPlanRotationId: params.workPlanRotationId },
      body: params.body,
    });
  }

  /**
   * Get work plans
   *
   * "expand=details" is deprecated
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:workPlan:view, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
   */
  async getWorkforcemanagementManagementunitWorkplans(params: WorkforceManagement_getWorkforcemanagementManagementunitWorkplansParams, options?: RequestOptions): Promise<Schemas.WorkPlanListResponse> {
    return this.http.request<Schemas.WorkPlanListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", exclude: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new work plan
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
   */
  async postWorkforcemanagementManagementunitWorkplans(params: WorkforceManagement_postWorkforcemanagementManagementunitWorkplansParams, options?: RequestOptions): Promise<Schemas.WorkPlan> {
    return this.http.request<Schemas.WorkPlan>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans",
      pathParams: { managementUnitId: params.managementUnitId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a work plan
   *
   * `GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedule:edit, wfm:workPlan:view, wfm:workPlanRotation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
   */
  async getWorkforcemanagementManagementunitWorkplan(params: WorkforceManagement_getWorkforcemanagementManagementunitWorkplanParams, options?: RequestOptions): Promise<Schemas.WorkPlan> {
    return this.http.request<Schemas.WorkPlan>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanId: params.workPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { includeOnly: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a work plan
   *
   * `PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
   */
  async patchWorkforcemanagementManagementunitWorkplan(params: WorkforceManagement_patchWorkforcemanagementManagementunitWorkplanParams, options?: RequestOptions): Promise<Schemas.WorkPlan> {
    return this.http.request<Schemas.WorkPlan>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanId: params.workPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete a work plan
   *
   * `DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
   */
  async deleteWorkforcemanagementManagementunitWorkplan(params: WorkforceManagement_deleteWorkforcemanagementManagementunitWorkplanParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}",
      pathParams: { managementUnitId: params.managementUnitId, workPlanId: params.workPlanId },
    });
  }

  /**
   * Create a copy of work plan
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--copy
   */
  async postWorkforcemanagementManagementunitWorkplanCopy(params: WorkforceManagement_postWorkforcemanagementManagementunitWorkplanCopyParams, options?: RequestOptions): Promise<Schemas.WorkPlan> {
    return this.http.request<Schemas.WorkPlan>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy",
      pathParams: { managementUnitId: params.managementUnitId, workPlanId: params.workPlanId },
      body: params.body,
    });
  }

  /**
   * Validate Work Plan
   *
   * `POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlan:add, wfm:workPlan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--validate
   */
  async postWorkforcemanagementManagementunitWorkplanValidate(params: WorkforceManagement_postWorkforcemanagementManagementunitWorkplanValidateParams, options?: RequestOptions): Promise<Schemas.ValidateWorkPlanResponse> {
    return this.http.request<Schemas.ValidateWorkPlanResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate",
      pathParams: { managementUnitId: params.managementUnitId, workPlanId: params.workPlanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Get a list of notifications for the current user
   *
   * Notifications are only initially sent if you have the relevant Notify and Edit permissions
   *
   * `GET /api/v2/workforcemanagement/notifications`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-notifications
   */
  async getWorkforcemanagementNotifications(options?: RequestOptions): Promise<Schemas.NotificationsResponse> {
    return this.http.request<Schemas.NotificationsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/notifications",
    });
  }

  /**
   * Mark a list of notifications as read or unread
   *
   * `POST /api/v2/workforcemanagement/notifications/update`
   * OAuth Scopes: workforce-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-notifications-update
   */
  async postWorkforcemanagementNotificationsUpdate(params: WorkforceManagement_postWorkforcemanagementNotificationsUpdateParams, options?: RequestOptions): Promise<Schemas.UpdateNotificationsResponse> {
    return this.http.request<Schemas.UpdateNotificationsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/notifications/update",
      body: params.body,
    });
  }

  /**
   * Gets the list of schedule bids that belong to an agent. It will fetch an open bid or upcoming bid or a bid that is closed recently
   *
   * `GET /api/v2/workforcemanagement/schedulebids`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentScheduleBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids
   */
  async getWorkforcemanagementSchedulebids(options?: RequestOptions): Promise<Schemas.AgentScheduleBids> {
    return this.http.request<Schemas.AgentScheduleBids>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/schedulebids",
    });
  }

  /**
   * Gets an agent's schedule bidding preference
   *
   * `GET /api/v2/workforcemanagement/schedulebids/{bidId}/preference`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentScheduleBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--preference
   */
  async getWorkforcemanagementSchedulebidPreference(params: WorkforceManagement_getWorkforcemanagementSchedulebidPreferenceParams, options?: RequestOptions): Promise<Schemas.AgentScheduleBiddingPreferenceResponse> {
    return this.http.request<Schemas.AgentScheduleBiddingPreferenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/schedulebids/{bidId}/preference",
      pathParams: { bidId: params.bidId },
    });
  }

  /**
   * Update an agent's schedule set preference
   *
   * `PUT /api/v2/workforcemanagement/schedulebids/{bidId}/preference`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentScheduleBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-schedulebids--bidId--preference
   */
  async putWorkforcemanagementSchedulebidPreference(params: WorkforceManagement_putWorkforcemanagementSchedulebidPreferenceParams, options?: RequestOptions): Promise<Schemas.AgentScheduleBiddingPreferenceResponse> {
    return this.http.request<Schemas.AgentScheduleBiddingPreferenceResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/workforcemanagement/schedulebids/{bidId}/preference",
      pathParams: { bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Gets an agent's schedule sets for a bid
   *
   * `GET /api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentScheduleBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--schedulesets
   */
  async getWorkforcemanagementSchedulebidSchedulesets(params: WorkforceManagement_getWorkforcemanagementSchedulebidSchedulesetsParams, options?: RequestOptions): Promise<Schemas.AgentScheduleBidScheduleSetResponse> {
    return this.http.request<Schemas.AgentScheduleBidScheduleSetResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets",
      pathParams: { bidId: params.bidId },
    });
  }

  /**
   * Get published schedule for the current user
   *
   * `POST /api/v2/workforcemanagement/schedules`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentSchedule:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-schedules
   */
  async postWorkforcemanagementSchedules(params: WorkforceManagement_postWorkforcemanagementSchedulesParams = {}, options?: RequestOptions): Promise<Schemas.UserScheduleContainer> {
    return this.http.request<Schemas.UserScheduleContainer>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/schedules",
      body: params.body,
    });
  }

  /**
   * Get status of the scheduling job
   *
   * `GET /api/v2/workforcemanagement/schedulingjobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:schedulingrequest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulingjobs--jobId-
   */
  async getWorkforcemanagementSchedulingjob(params: WorkforceManagement_getWorkforcemanagementSchedulingjobParams, options?: RequestOptions): Promise<Schemas.SchedulingStatusResponse> {
    return this.http.request<Schemas.SchedulingStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/schedulingjobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Lookup a single agent activity move based on its identifier
   *
   * `GET /api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleActivityMove:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-activitymoves--activityMoveId-
   */
  async getWorkforcemanagementSelfscheduleActivitymove(params: WorkforceManagement_getWorkforcemanagementSelfscheduleActivitymoveParams, options?: RequestOptions): Promise<Schemas.SelfScheduleActivityMoveListItem> {
    return this.http.request<Schemas.SelfScheduleActivityMoveListItem>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}",
      pathParams: { activityMoveId: params.activityMoveId },
    });
  }

  /**
   * Agent starts an async job to edit a shift request by updating the start time of one or more activities.
   *
   * `POST /api/v2/workforcemanagement/selfschedule/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-jobs
   */
  async postWorkforcemanagementSelfscheduleJobs(params: WorkforceManagement_postWorkforcemanagementSelfscheduleJobsParams, options?: RequestOptions): Promise<Schemas.SelfScheduleJob> {
    return this.http.request<Schemas.SelfScheduleJob>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/selfschedule/jobs",
      body: params.body,
    });
  }

  /**
   * View result of create self-schedule activity move operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/selfschedule/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-jobs--jobId-
   */
  async getWorkforcemanagementSelfscheduleJob(params: WorkforceManagement_getWorkforcemanagementSelfscheduleJobParams, options?: RequestOptions): Promise<Schemas.SelfScheduleJob> {
    return this.http.request<Schemas.SelfScheduleJob>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/selfschedule/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Agent starts async job to search for best time for offers
   *
   * `POST /api/v2/workforcemanagement/selfschedule/offers/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleOffers:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-offers-jobs
   */
  async postWorkforcemanagementSelfscheduleOffersJobs(params: WorkforceManagement_postWorkforcemanagementSelfscheduleOffersJobsParams, options?: RequestOptions): Promise<Schemas.SelfScheduleOffersJob> {
    return this.http.request<Schemas.SelfScheduleOffersJob>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/selfschedule/offers/jobs",
      body: params.body,
    });
  }

  /**
   * View result of self-schedule search for best time for offer operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleOffers:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-offers-jobs--jobId-
   */
  async getWorkforcemanagementSelfscheduleOffersJob(params: WorkforceManagement_getWorkforcemanagementSelfscheduleOffersJobParams, options?: RequestOptions): Promise<Schemas.SelfScheduleOffersJob> {
    return this.http.request<Schemas.SelfScheduleOffersJob>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query self-schedule activity moves for agent
   *
   * `GET /api/v2/workforcemanagement/selfschedule/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-query
   */
  async getWorkforcemanagementSelfscheduleQuery(options?: RequestOptions): Promise<Schemas.SelfScheduleQuery> {
    return this.http.request<Schemas.SelfScheduleQuery>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/selfschedule/query",
    });
  }

  /**
   * Agent gets the self-schedule management unit settings.
   *
   * `GET /api/v2/workforcemanagement/selfschedule/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSelfScheduleSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-settings
   */
  async getWorkforcemanagementSelfscheduleSettings(options?: RequestOptions): Promise<Schemas.SelfScheduleAgentManagementUnitSettings> {
    return this.http.request<Schemas.SelfScheduleAgentManagementUnitSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/selfschedule/settings",
    });
  }

  /**
   * Gets all of my shift trades
   *
   * Deprecated. Use new route instead (/shifttrading/trades/mine/query/jobs)
   *
   * `GET /api/v2/workforcemanagement/shifttrades`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrades
   */
  async getWorkforcemanagementShifttrades(options?: RequestOptions): Promise<Schemas.ShiftTradeListResponse> {
    return this.http.request<Schemas.ShiftTradeListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrades",
    });
  }

  /**
   * Add a shift trade job
   *
   * `POST /api/v2/workforcemanagement/shifttrading/trades/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-jobs
   */
  async postWorkforcemanagementShifttradingTradesJobs(params: WorkforceManagement_postWorkforcemanagementShifttradingTradesJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeAddTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeAddTradeJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/shifttrading/trades/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View result of create trade operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-jobs--jobId-
   */
  async getWorkforcemanagementShifttradingTradesJob(params: WorkforceManagement_getWorkforcemanagementShifttradingTradesJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeAddTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeAddTradeJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Retrieve all my shift trades where I am either the initiating or receiving user
   *
   * `POST /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs
   */
  async postWorkforcemanagementShifttradingTradesMineQueryJobs(params: WorkforceManagement_postWorkforcemanagementShifttradingTradesMineQueryJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryAgentTradesJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryAgentTradesJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View results of retrieve all my shift trade operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs--jobId-
   */
  async getWorkforcemanagementShifttradingTradesMineQueryJob(params: WorkforceManagement_getWorkforcemanagementShifttradingTradesMineQueryJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeQueryAgentTradesJobResponse> {
    return this.http.request<Schemas.ShiftTradeQueryAgentTradesJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Updates a shift trade. This route can only be called by the initiating user
   *
   * `POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs
   */
  async postWorkforcemanagementShifttradingTradeJobs(params: WorkforceManagement_postWorkforcemanagementShifttradingTradeJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeUpdateTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeUpdateTradeJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs",
      pathParams: { tradeId: params.tradeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View result of update trade operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs--jobId-
   */
  async getWorkforcemanagementShifttradingTradeJob(params: WorkforceManagement_getWorkforcemanagementShifttradingTradeJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeUpdateTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeUpdateTradeJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}",
      pathParams: { tradeId: params.tradeId, jobId: params.jobId },
    });
  }

  /**
   * Matches a shift trade. This route can only be called by the receiving user
   *
   * `POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs
   */
  async postWorkforcemanagementShifttradingTradeMatchJobs(params: WorkforceManagement_postWorkforcemanagementShifttradingTradeMatchJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeMatchTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeMatchTradeJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs",
      pathParams: { tradeId: params.tradeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View result of match shift trade operation. Only the receiving user who started the operation can query the status.
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs--jobId-
   */
  async getWorkforcemanagementShifttradingTradeMatchJob(params: WorkforceManagement_getWorkforcemanagementShifttradingTradeMatchJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeMatchTradeJobResponse> {
    return this.http.request<Schemas.ShiftTradeMatchTradeJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}",
      pathParams: { tradeId: params.tradeId, jobId: params.jobId },
    });
  }

  /**
   * Update trade state by a user
   *
   * `POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs
   */
  async postWorkforcemanagementShifttradingTradeStateJobs(params: WorkforceManagement_postWorkforcemanagementShifttradingTradeStateJobsParams, options?: RequestOptions): Promise<Schemas.ShiftTradeUpdateTradeStateJobResponse> {
    return this.http.request<Schemas.ShiftTradeUpdateTradeStateJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs",
      pathParams: { tradeId: params.tradeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * View result of update trade state operation. Only the user who started the operation can query the status.
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentShiftTradeRequest:participate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs--jobId-
   */
  async getWorkforcemanagementShifttradingTradeStateJob(params: WorkforceManagement_getWorkforcemanagementShifttradingTradeStateJobParams, options?: RequestOptions): Promise<Schemas.ShiftTradeUpdateTradeStateJobResponse> {
    return this.http.request<Schemas.ShiftTradeUpdateTradeStateJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}",
      pathParams: { tradeId: params.tradeId, jobId: params.jobId },
    });
  }

  /**
   * Request to fetch the status of the historical shrinkage query
   *
   * `GET /api/v2/workforcemanagement/shrinkage/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shrinkage-jobs--jobId-
   */
  async getWorkforcemanagementShrinkageJob(params: WorkforceManagement_getWorkforcemanagementShrinkageJobParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalShrinkageResponse> {
    return this.http.request<Schemas.WfmHistoricalShrinkageResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/shrinkage/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a list of user schedule adherence records for the requested team
   *
   * `GET /api/v2/workforcemanagement/teams/{teamId}/adherence`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:realtimeAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-teams--teamId--adherence
   */
  async getWorkforcemanagementTeamAdherence(params: WorkforceManagement_getWorkforcemanagementTeamAdherenceParams, options?: RequestOptions): Promise<Schemas.UserScheduleAdherenceListing> {
    return this.http.request<Schemas.UserScheduleAdherenceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/teams/{teamId}/adherence",
      pathParams: { teamId: params.teamId },
    });
  }

  /**
   * Request a teams historical adherence report
   *
   * The maximum supported range for historical adherence queries is 31 days, or 7 days with includeExceptions = true
   *
   * `POST /api/v2/workforcemanagement/teams/{teamId}/adherence/historical`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:historicalAdherence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--adherence-historical
   */
  async postWorkforcemanagementTeamAdherenceHistorical(params: WorkforceManagement_postWorkforcemanagementTeamAdherenceHistoricalParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalAdherenceResponse> {
    return this.http.request<Schemas.WfmHistoricalAdherenceResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/teams/{teamId}/adherence/historical",
      pathParams: { teamId: params.teamId },
      body: params.body,
    });
  }

  /**
   * Request a historical shrinkage report
   *
   * The maximum supported range for historical shrinkage queries is up to 32 days
   *
   * `POST /api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:shrinkage:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--shrinkage-jobs
   */
  async postWorkforcemanagementTeamShrinkageJobs(params: WorkforceManagement_postWorkforcemanagementTeamShrinkageJobsParams, options?: RequestOptions): Promise<Schemas.WfmHistoricalShrinkageResponse> {
    return this.http.request<Schemas.WfmHistoricalShrinkageResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs",
      pathParams: { teamId: params.teamId },
      body: params.body,
    });
  }

  /**
   * Query time off balances for the current user for specified activity code and dates
   *
   * `POST /api/v2/workforcemanagement/timeoffbalance/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffbalance-jobs
   */
  async postWorkforcemanagementTimeoffbalanceJobs(params: WorkforceManagement_postWorkforcemanagementTimeoffbalanceJobsParams, options?: RequestOptions): Promise<Schemas.TimeOffBalancesResponse> {
    return this.http.request<Schemas.TimeOffBalancesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/timeoffbalance/jobs",
      body: params.body,
    });
  }

  /**
   * Query the results of time off types job
   *
   * `GET /api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffbalance-jobs--jobId-
   */
  async getWorkforcemanagementTimeoffbalanceJob(params: WorkforceManagement_getWorkforcemanagementTimeoffbalanceJobParams, options?: RequestOptions): Promise<Schemas.TimeOffBalanceJobResponse> {
    return this.http.request<Schemas.TimeOffBalanceJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Queries available time off for the current user
   *
   * `POST /api/v2/workforcemanagement/timeofflimits/available/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeofflimits-available-query
   */
  async postWorkforcemanagementTimeofflimitsAvailableQuery(params: WorkforceManagement_postWorkforcemanagementTimeofflimitsAvailableQueryParams, options?: RequestOptions): Promise<Schemas.AvailableTimeOffResponse> {
    return this.http.request<Schemas.AvailableTimeOffResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/timeofflimits/available/query",
      body: params.body,
    });
  }

  /**
   * Get a list of time off requests for the current user
   *
   * `GET /api/v2/workforcemanagement/timeoffrequests`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests
   */
  async getWorkforcemanagementTimeoffrequests(options?: RequestOptions): Promise<Schemas.TimeOffRequestList> {
    return this.http.request<Schemas.TimeOffRequestList>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/timeoffrequests",
    });
  }

  /**
   * Create a time off request for the current user
   *
   * `POST /api/v2/workforcemanagement/timeoffrequests`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests
   */
  async postWorkforcemanagementTimeoffrequests(params: WorkforceManagement_postWorkforcemanagementTimeoffrequestsParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestResponse> {
    return this.http.request<Schemas.TimeOffRequestResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/timeoffrequests",
      body: params.body,
    });
  }

  /**
   * Estimates available time off for current user
   *
   * `POST /api/v2/workforcemanagement/timeoffrequests/estimate`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-estimate
   */
  async postWorkforcemanagementTimeoffrequestsEstimate(params: WorkforceManagement_postWorkforcemanagementTimeoffrequestsEstimateParams, options?: RequestOptions): Promise<Schemas.EstimateAvailableTimeOffResponse> {
    return this.http.request<Schemas.EstimateAvailableTimeOffResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/timeoffrequests/estimate",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query the status of time-off request evaluation job operation. Only the user who started the operation can query the status
   *
   * Job details are only retained if the initial request returned a 202 ACCEPTED response
   *
   * `GET /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId-
   */
  async getWorkforcemanagementTimeoffrequestsEvaluateJob(params: WorkforceManagement_getWorkforcemanagementTimeoffrequestsEvaluateJobParams, options?: RequestOptions): Promise<Schemas.EvaluateTimeOffResponse> {
    return this.http.request<Schemas.EvaluateTimeOffResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Update status of time-off request evaluation job operation
   *
   * This endpoint acknowledges the cancellation request, but does not wait for the job to stop. A successful response only indicates that the cancellation has been requested. The job may continue running until it reaches a cancellation point and terminates
   *
   * `PATCH /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status`
   * OAuth Scopes: workforce-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId--status
   */
  async patchWorkforcemanagementTimeoffrequestsEvaluateJobStatus(params: WorkforceManagement_patchWorkforcemanagementTimeoffrequestsEvaluateJobStatusParams, options?: RequestOptions): Promise<Schemas.EvaluateTimeOffJobResponse> {
    return this.http.request<Schemas.EvaluateTimeOffJobResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status",
      pathParams: { jobId: params.jobId },
      body: params.body,
    });
  }

  /**
   * Retrieves integration statuses for a list of current user time off requests
   *
   * `POST /api/v2/workforcemanagement/timeoffrequests/integrationstatus/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-integrationstatus-query
   */
  async postWorkforcemanagementTimeoffrequestsIntegrationstatusQuery(params: WorkforceManagement_postWorkforcemanagementTimeoffrequestsIntegrationstatusQueryParams, options?: RequestOptions): Promise<Schemas.TimeOffIntegrationStatusResponseListing> {
    return this.http.request<Schemas.TimeOffIntegrationStatusResponseListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/timeoffrequests/integrationstatus/query",
      body: params.body,
    });
  }

  /**
   * Get a time off request for the current user
   *
   * `GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
   */
  async getWorkforcemanagementTimeoffrequest(params: WorkforceManagement_getWorkforcemanagementTimeoffrequestParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestResponse> {
    return this.http.request<Schemas.TimeOffRequestResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}",
      pathParams: { timeOffRequestId: params.timeOffRequestId },
    });
  }

  /**
   * Update a time off request for the current user
   *
   * `PATCH /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
   */
  async patchWorkforcemanagementTimeoffrequest(params: WorkforceManagement_patchWorkforcemanagementTimeoffrequestParams, options?: RequestOptions): Promise<Schemas.TimeOffRequestResponse> {
    return this.http.request<Schemas.TimeOffRequestResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}",
      pathParams: { timeOffRequestId: params.timeOffRequestId },
      body: params.body,
    });
  }

  /**
   * Get the daily waitlist positions of a time off request for the current user
   *
   * `GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentTimeOffRequest:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId--waitlistpositions
   */
  async getWorkforcemanagementTimeoffrequestWaitlistpositions(params: WorkforceManagement_getWorkforcemanagementTimeoffrequestWaitlistpositionsParams, options?: RequestOptions): Promise<Schemas.WaitlistPositionListing> {
    return this.http.request<Schemas.WaitlistPositionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions",
      pathParams: { timeOffRequestId: params.timeOffRequestId },
    });
  }

  /**
   * Update agent unavailable times
   *
   * `PATCH /api/v2/workforcemanagement/unavailabletimes`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentUnavailableTimes:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-unavailabletimes
   */
  async patchWorkforcemanagementUnavailabletimes(params: WorkforceManagement_patchWorkforcemanagementUnavailabletimesParams, options?: RequestOptions): Promise<Schemas.UnavailableTimeListing> {
    return this.http.request<Schemas.UnavailableTimeListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/unavailabletimes",
      body: params.body,
    });
  }

  /**
   * Get agent unavailable times
   *
   * `POST /api/v2/workforcemanagement/unavailabletimes/query`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentUnavailableTimes:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-query
   */
  async postWorkforcemanagementUnavailabletimesQuery(params: WorkforceManagement_postWorkforcemanagementUnavailabletimesQueryParams, options?: RequestOptions): Promise<Schemas.UnavailableTimeListing> {
    return this.http.request<Schemas.UnavailableTimeListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/unavailabletimes/query",
      body: params.body,
    });
  }

  /**
   * Get availability management unit's settings for agent
   *
   * `GET /api/v2/workforcemanagement/unavailabletimes/settings`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentUnavailableTimes:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-settings
   */
  async getWorkforcemanagementUnavailabletimesSettings(options?: RequestOptions): Promise<Schemas.ManagementUnitAvailabilitySettingsResponse> {
    return this.http.request<Schemas.ManagementUnitAvailabilitySettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/unavailabletimes/settings",
    });
  }

  /**
   * Validates proposed changes to an agent's unavailable time spans against scheduling rules and constraints for a specific week
   *
   * `POST /api/v2/workforcemanagement/unavailabletimes/validation/jobs`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentUnavailableTimes:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-validation-jobs
   */
  async postWorkforcemanagementUnavailabletimesValidationJobs(params: WorkforceManagement_postWorkforcemanagementUnavailabletimesValidationJobsParams, options?: RequestOptions): Promise<Schemas.ValidateAgentUnavailableTimesResponse> {
    return this.http.request<Schemas.ValidateAgentUnavailableTimesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/unavailabletimes/validation/jobs",
      body: params.body,
    });
  }

  /**
   * Query agent unavailable times validation job
   *
   * `GET /api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentUnavailableTimes:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-validation-jobs--jobId-
   */
  async getWorkforcemanagementUnavailabletimesValidationJob(params: WorkforceManagement_getWorkforcemanagementUnavailabletimesValidationJobParams, options?: RequestOptions): Promise<Schemas.QueryAgentUnavailableTimesValidationJobResponse> {
    return this.http.request<Schemas.QueryAgentUnavailableTimesValidationJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a list of UserScheduleAdherence records for the requested users
   *
   * `POST /api/v2/workforcemanagement/users/activity`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): analytics:userObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-users-activity
   */
  async postWorkforcemanagementUsersActivity(params: WorkforceManagement_postWorkforcemanagementUsersActivityParams, options?: RequestOptions): Promise<Schemas.UserActivityListing> {
    return this.http.request<Schemas.UserActivityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/workforcemanagement/users/activity",
      body: params.body,
    });
  }

  /**
   * Update bulk work plan bid ranks on users. Max 50 users can be updated at a time.
   *
   * `PATCH /api/v2/workforcemanagement/users/workplanbidranks/bulk`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users-workplanbidranks-bulk
   */
  async patchWorkforcemanagementUsersWorkplanbidranksBulk(params: WorkforceManagement_patchWorkforcemanagementUsersWorkplanbidranksBulkParams, options?: RequestOptions): Promise<Schemas.EntityListing> {
    return this.http.request<Schemas.EntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/users/workplanbidranks/bulk",
      body: params.body,
    });
  }

  /**
   * Get work plan bid ranks for a user
   *
   * `GET /api/v2/workforcemanagement/users/{userId}/workplanbidranks`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:workPlanBid:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-users--userId--workplanbidranks
   */
  async getWorkforcemanagementUserWorkplanbidranks(params: WorkforceManagement_getWorkforcemanagementUserWorkplanbidranksParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidRanks> {
    return this.http.request<Schemas.WorkPlanBidRanks>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/users/{userId}/workplanbidranks",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update work plan bid ranks for a user
   *
   * `PATCH /api/v2/workforcemanagement/users/{userId}/workplanbidranks`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:workPlanBid:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users--userId--workplanbidranks
   */
  async patchWorkforcemanagementUserWorkplanbidranks(params: WorkforceManagement_patchWorkforcemanagementUserWorkplanbidranksParams, options?: RequestOptions): Promise<Schemas.WorkPlanBidRanks> {
    return this.http.request<Schemas.WorkPlanBidRanks>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/users/{userId}/workplanbidranks",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Gets the list of work plan bids that belong to an agent
   *
   * `GET /api/v2/workforcemanagement/workplanbids`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentWorkPlanBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids
   */
  async getWorkforcemanagementWorkplanbids(options?: RequestOptions): Promise<Schemas.AgentWorkPlanBids> {
    return this.http.request<Schemas.AgentWorkPlanBids>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/workplanbids",
    });
  }

  /**
   * Gets an agent's work plan bidding preference
   *
   * `GET /api/v2/workforcemanagement/workplanbids/{bidId}/preferences`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentWorkPlanBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--preferences
   */
  async getWorkforcemanagementWorkplanbidPreferences(params: WorkforceManagement_getWorkforcemanagementWorkplanbidPreferencesParams, options?: RequestOptions): Promise<Schemas.AgentWorkPlanBiddingPreferenceResponse> {
    return this.http.request<Schemas.AgentWorkPlanBiddingPreferenceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/workplanbids/{bidId}/preferences",
      pathParams: { bidId: params.bidId },
    });
  }

  /**
   * Update an agent's work plan bidding preference
   *
   * `PATCH /api/v2/workforcemanagement/workplanbids/{bidId}/preferences`
   * OAuth Scopes: workforce-management
   * Permissions (ANY): wfm:agentWorkPlanBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-workplanbids--bidId--preferences
   */
  async patchWorkforcemanagementWorkplanbidPreferences(params: WorkforceManagement_patchWorkforcemanagementWorkplanbidPreferencesParams, options?: RequestOptions): Promise<Schemas.AgentWorkPlanBiddingPreferenceResponse> {
    return this.http.request<Schemas.AgentWorkPlanBiddingPreferenceResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/workforcemanagement/workplanbids/{bidId}/preferences",
      pathParams: { bidId: params.bidId },
      body: params.body,
    });
  }

  /**
   * Gets an agent's work plans for a bid
   *
   * `GET /api/v2/workforcemanagement/workplanbids/{bidId}/workplans`
   * OAuth Scopes: workforce-management, workforce-management:readonly
   * Permissions (ANY): wfm:agentWorkPlanBid:submit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--workplans
   */
  async getWorkforcemanagementWorkplanbidWorkplans(params: WorkforceManagement_getWorkforcemanagementWorkplanbidWorkplansParams, options?: RequestOptions): Promise<Schemas.AgentWorkPlanListResponse> {
    return this.http.request<Schemas.AgentWorkPlanListResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/workforcemanagement/workplanbids/{bidId}/workplans",
      pathParams: { bidId: params.bidId },
    });
  }

}
