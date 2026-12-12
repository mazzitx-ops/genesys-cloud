/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Gamification (gamification)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Gamification_postEmployeeperformanceExternalmetricsDataParams {
  /** The External Metric Data to be added */
  body?: Schemas.ExternalMetricDataWriteRequest;
}

export interface Gamification_getEmployeeperformanceExternalmetricsDefinitionsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Gamification_postEmployeeperformanceExternalmetricsDefinitionsParams {
  /** The External Metric Definition to be created */
  body?: Schemas.ExternalMetricDefinitionCreateRequest;
}

export interface Gamification_getEmployeeperformanceExternalmetricsDefinitionParams {
  /** Specifies the External Metric Definition ID */
  metricId: string;
}

export interface Gamification_patchEmployeeperformanceExternalmetricsDefinitionParams {
  /** Specifies the metric definition ID */
  metricId: string;
  /** The External Metric Definition parameters to be updated */
  body: Schemas.ExternalMetricDefinitionUpdateRequest;
}

export interface Gamification_deleteEmployeeperformanceExternalmetricsDefinitionParams {
  /** Specifies the External Metric Definition ID */
  metricId: string;
}

export interface Gamification_getGamificationContestsParams {
  query?: {
    pageNumber?: number;
    pageSize?: number;
    /** Start date for the query. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateStart?: string;
    /** End date for the query. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateEnd?: string;
    status?: ("Upcoming" | "Ongoing" | "Pending" | "RecentlyCompleted" | "Completed" | "Cancelled")[];
    sortBy?: "title" | "dateStart" | "dateEnd" | "dateFinalized" | "status" | "profile" | "participantCount";
    sortOrder?: "asc" | "desc";
  };
}

export interface Gamification_postGamificationContestsParams {
  /** Create Contest */
  body: Schemas.ContestsCreateRequest;
}

export interface Gamification_getGamificationContestsMeParams {
  query?: {
    pageNumber?: number;
    pageSize?: number;
    /** Start date for the query. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateStart?: string;
    /** End date for the query. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateEnd?: string;
    status?: ("Upcoming" | "Ongoing" | "Pending" | "RecentlyCompleted" | "Completed" | "Cancelled")[];
    sortBy?: "title" | "dateStart" | "dateEnd" | "dateFinalized" | "status" | "profile" | "participantCount";
    sortOrder?: "asc" | "desc";
    view?: "participant" | "creator";
  };
}

export interface Gamification_postGamificationContestsUploadsPrizeimagesParams {
  /** query */
  body: Schemas.GamificationContestPrizeImageUploadUrlRequest;
}

export interface Gamification_getGamificationContestParams {
  /** The ID of the contest */
  contestId: string;
}

export interface Gamification_putGamificationContestParams {
  /** The ID of the contest */
  contestId: string;
  /** Contest */
  body: Schemas.ContestsCreateRequest;
}

export interface Gamification_patchGamificationContestParams {
  /** The ID of the contest */
  contestId: string;
  /** Finalize Contest */
  body: Schemas.ContestsFinalizeRequest;
}

export interface Gamification_deleteGamificationContestParams {
  /** The ID of the contest */
  contestId: string;
}

export interface Gamification_getGamificationContestAgentsScoresParams {
  /** The ID of the contest */
  contestId: string;
  query?: {
    pageNumber?: number;
    pageSize?: number;
    /** Target querying workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
    /** Desired response results */
    returnsView?: "All" | "TopAndBottom";
  };
}

export interface Gamification_getGamificationContestAgentsScoresMeParams {
  /** The ID of the contest */
  contestId: string;
  query?: {
    pageNumber?: number;
    pageSize?: number;
    /** Target querying workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
    /** Desired response results (Supervisor Only) */
    returnsView?: "All" | "TopAndBottom";
  };
}

export interface Gamification_getGamificationContestAgentsScoresTrendsParams {
  /** The ID of the contest */
  contestId: string;
}

export interface Gamification_getGamificationContestAgentsScoresTrendsMeParams {
  /** The ID of the contest */
  contestId: string;
}

export interface Gamification_getGamificationContestPrizeimageParams {
  /** The ID of the contest */
  contestId: string;
  /** The ID of the prize image */
  prizeImageId: string;
}

export interface Gamification_getGamificationInsightsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort key */
    sortKey?: "percentOfGoal" | "percentOfGoalChange" | "overallPercentOfGoal" | "overallPercentOfGoalChange" | "value" | "valueChange";
    /** Sort Metric Id */
    sortMetricId?: string;
    /** Sort order */
    sortOrder?: "asc" | "desc";
    /** A list of up to 100 comma-separated user Ids */
    userIds?: string;
    /** The reportsTo used by ABAC policies. */
    reportsTo?: string;
  };
}

export interface Gamification_getGamificationInsightsDetailsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
  };
}

export interface Gamification_getGamificationInsightsGroupsTrendsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Daily" | "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The end work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodEndWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** The end work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodEndWorkday: string;
  };
}

export interface Gamification_getGamificationInsightsGroupsTrendsAllParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Daily" | "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The end work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodEndWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** The end work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodEndWorkday: string;
  };
}

export interface Gamification_getGamificationInsightsManagersParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Gamification_getGamificationInsightsMembersParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** The reportsTo used by ABAC policies. */
    reportsTo?: string;
  };
}

export interface Gamification_getGamificationInsightsRankingsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** Sort key */
    sortKey: "percentOfGoal" | "percentOfGoalChange" | "overallPercentOfGoal" | "overallPercentOfGoalChange" | "value" | "valueChange";
    /** Sort Metric Id */
    sortMetricId?: string;
    /** The number of top and bottom users to return before ties */
    sectionSize?: number;
    /** A list of up to 100 comma-separated user Ids */
    userIds?: string;
    /** The reportsTo used by ABAC policies. */
    reportsTo?: string;
  };
}

export interface Gamification_getGamificationInsightsTrendsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Daily" | "Weekly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The end work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodEndWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** The end work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodEndWorkday: string;
  };
}

export interface Gamification_getGamificationInsightsUserDetailsParams {
  /** The ID of a user. */
  userId: string;
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Weekly" | "Monthly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
  };
}

export interface Gamification_getGamificationInsightsUserTrendsParams {
  /** The ID of a user. */
  userId: string;
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Granularity */
    granularity: "Daily" | "Weekly";
    /** The start work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodStartWorkday: string;
    /** The end work day of comparative period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    comparativePeriodEndWorkday: string;
    /** The start work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodStartWorkday: string;
    /** The end work day of primary period. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    primaryPeriodEndWorkday: string;
  };
}

export interface Gamification_getGamificationLeaderboardParams {
  query: {
    /** Start workday to retrieve for the leaderboard. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday to retrieve for the leaderboard. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Metric Id for which the leaderboard is to be generated. The total points is used if nothing is given. */
    metricId?: string;
  };
}

export interface Gamification_getGamificationLeaderboardAllParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. For example, division or performance profile Id */
    filterId: string;
    /** Start workday to retrieve for the leaderboard. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday to retrieve for the leaderboard. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Metric Id for which the leaderboard is to be generated. The total points is used if nothing is given. */
    metricId?: string;
  };
}

export interface Gamification_getGamificationLeaderboardAllBestpointsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. For example, division or performance profile Id */
    filterId: string;
  };
}

export interface Gamification_getGamificationMetricdefinitionParams {
  /** metric definition id */
  metricDefinitionId: string;
}

export interface Gamification_postGamificationProfilesParams {
  /** performanceProfile */
  body: Schemas.CreatePerformanceProfile;
  query?: {
    /** Flag to copy metrics. If set to false, there will be no metrics associated with the new profile. If set to true or is absent (the default behavior), all metrics from the default profile will be copied over into the new profile. */
    copyMetrics?: boolean;
  };
}

export interface Gamification_getGamificationProfilesUsersMeParams {
  query?: {
    /** Target querying workday. If not provided, then queries the current performance profile. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
  };
}

export interface Gamification_postGamificationProfilesUsersMeQueryParams {
  /** The date range of work day. */
  body: Schemas.UserProfilesInDateRangeRequest;
}

export interface Gamification_getGamificationProfilesUserParams {
  userId: string;
  query?: {
    /** Target querying workday. If not provided, then queries the current performance profile. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
  };
}

export interface Gamification_postGamificationProfilesUserQueryParams {
  /** The ID of a user. */
  userId: string;
  /** The date range of work day. */
  body: Schemas.UserProfilesInDateRangeRequest;
}

export interface Gamification_getGamificationProfileParams {
  /** performanceProfileId */
  profileId: string;
}

export interface Gamification_putGamificationProfileParams {
  /** performanceProfileId */
  profileId: string;
  /** performanceProfile */
  body?: Schemas.PerformanceProfile;
}

export interface Gamification_postGamificationProfileActivateParams {
  /** performanceProfileId */
  profileId: string;
}

export interface Gamification_postGamificationProfileDeactivateParams {
  /** performanceProfileId */
  profileId: string;
}

export interface Gamification_getGamificationProfileMembersParams {
  /** Profile Id */
  profileId: string;
}

export interface Gamification_postGamificationProfileMembersParams {
  /** Profile Id */
  profileId: string;
  /** assignUsers */
  body: Schemas.AssignUsers;
}

export interface Gamification_postGamificationProfileMembersValidateParams {
  /** Profile Id */
  profileId: string;
  /** memberAssignments */
  body: Schemas.ValidateAssignUsers;
}

export interface Gamification_getGamificationProfileMetricsParams {
  /** Performance Profile Id */
  profileId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "objective"[];
    /** The objective query workday. If not specified, then it retrieves the current objective. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
    /** List of metric ids to filter the response (Optional, comma-separated). */
    metricIds?: string;
  };
}

export interface Gamification_postGamificationProfileMetricsParams {
  /** Performance Profile Id */
  profileId: string;
  /** Metric */
  body: Schemas.CreateMetric;
}

export interface Gamification_getGamificationProfileMetricsObjectivedetailsParams {
  /** Performance Profile Id */
  profileId: string;
  query?: {
    /** The objective query workday. If not specified, then it retrieves the current objective. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
  };
}

export interface Gamification_getGamificationProfileMetricParams {
  /** Performance Profile Id */
  profileId: string;
  /** Metric Id */
  metricId: string;
  query?: {
    /** The objective query workday. If not specified, then it retrieves the current objective. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday?: string;
  };
}

export interface Gamification_putGamificationProfileMetricParams {
  /** Performance Profile Id */
  profileId: string;
  /** Metric Id */
  metricId: string;
  /** Metric */
  body: Schemas.CreateMetric;
}

export interface Gamification_postGamificationProfileMetricLinkParams {
  /** Source Performance Profile Id */
  sourceProfileId: string;
  /** Source Metric Id */
  sourceMetricId: string;
  /** linkedMetric */
  body: Schemas.TargetPerformanceProfile;
}

export interface Gamification_getGamificationScorecardsParams {
  query: {
    /** Target querying workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
    /** Which fields, if any, to expand. */
    expand?: "objective"[];
  };
}

export interface Gamification_getGamificationScorecardsAttendanceParams {
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
  };
}

export interface Gamification_getGamificationScorecardsPointsAlltimeParams {
  query: {
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
  };
}

export interface Gamification_getGamificationScorecardsPointsAverageParams {
  query: {
    /** The target workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
  };
}

export interface Gamification_getGamificationScorecardsPointsTrendsParams {
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Optional filter to specify which day of weeks to be included in the response */
    dayOfWeek?: "Sunday" | "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday" | "Saturday";
  };
}

export interface Gamification_getGamificationScorecardsProfileMetricUsersValuesTrendsParams {
  /** performanceProfileId */
  profileId: string;
  /** metricId */
  metricId: string;
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. Only required when filterType is Division. */
    filterId?: string;
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Reference workday for the trend. Used to determine the associated metric definition. If not set, then the value of endWorkday is used. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    referenceWorkday?: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsProfileMetricUserValuesTrendsParams {
  /** performanceProfileId */
  profileId: string;
  /** metricId */
  metricId: string;
  userId: string;
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Reference workday for the trend. Used to determine the associated metric definition. If not set, then the value of endWorkday is used. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    referenceWorkday?: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsProfileMetricValuesTrendsParams {
  /** performanceProfileId */
  profileId: string;
  /** metricId */
  metricId: string;
  query: {
    /** Filter type for the query request. If not set, returns the values trends of the requesting user */
    filterType?: "PerformanceProfile" | "Division";
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Reference workday for the trend. Used to determine the associated metric definition. If not set, then the value of endWorkday is used. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    referenceWorkday?: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsUsersPointsAverageParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** The target workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
  };
}

export interface Gamification_getGamificationScorecardsUsersValuesAverageParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. For example, division Id */
    filterId: string;
    /** The target workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsUsersValuesTrendsParams {
  query: {
    /** Filter type for the query request. */
    filterType: "PerformanceProfile" | "Division";
    /** ID for the filter type. */
    filterId: string;
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsUserParams {
  userId: string;
  query: {
    /** Target querying workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
    /** Which fields, if any, to expand. */
    expand?: "objective"[];
  };
}

export interface Gamification_getGamificationScorecardsUserAttendanceParams {
  userId: string;
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
  };
}

export interface Gamification_getGamificationScorecardsUserBestpointsParams {
  userId: string;
}

export interface Gamification_getGamificationScorecardsUserPointsAlltimeParams {
  userId: string;
  query: {
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
  };
}

export interface Gamification_getGamificationScorecardsUserPointsTrendsParams {
  userId: string;
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Optional filter to specify which day of weeks to be included in the response */
    dayOfWeek?: "Sunday" | "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday" | "Saturday";
  };
}

export interface Gamification_getGamificationScorecardsUserValuesTrendsParams {
  userId: string;
  query: {
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsValuesAverageParams {
  query: {
    /** The target workday. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    workday: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_getGamificationScorecardsValuesTrendsParams {
  query: {
    /** Filter type for the query request. If not set, then the request is for the requesting user. */
    filterType?: "PerformanceProfile" | "Division";
    /** Reference workday for the trend. Used to determine the profile of the user as of this date. If not set, then the user's current profile will be used. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    referenceWorkday?: string;
    /** Start workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    startWorkday: string;
    /** End workday of querying workdays range. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    endWorkday: string;
    /** Timezone for the workday. Defaults to UTC */
    timeZone?: string;
  };
}

export interface Gamification_putGamificationStatusParams {
  /** Gamification status */
  body: Schemas.GamificationStatus;
}

export interface Gamification_getGamificationTemplateParams {
  /** template id */
  templateId: string;
}

/**
 * Gamification API (78 operations).
 * Gamification, Scorecard, and leaderboard
 * @see https://developer.genesys.cloud/useragentman/gamification/
 */
export class GamificationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Write External Metric Data
   *
   * `POST /api/v2/employeeperformance/externalmetrics/data`
   * OAuth Scopes: employee-performance
   * Permissions (ANY): employeePerformance:externalMetricData:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-data
   */
  async postEmployeeperformanceExternalmetricsData(params: Gamification_postEmployeeperformanceExternalmetricsDataParams = {}, options?: RequestOptions): Promise<Schemas.ExternalMetricDataWriteResponse> {
    return this.http.request<Schemas.ExternalMetricDataWriteResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/employeeperformance/externalmetrics/data",
      body: params.body,
    });
  }

  /**
   * Get a list of External Metric Definitions of an organization, sorted by name in ascending order
   *
   * `GET /api/v2/employeeperformance/externalmetrics/definitions`
   * OAuth Scopes: employee-performance, employee-performance:readonly
   * Permissions (ANY): employeePerformance:externalMetricDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions
   */
  async getEmployeeperformanceExternalmetricsDefinitions(params: Gamification_getEmployeeperformanceExternalmetricsDefinitionsParams = {}, options?: RequestOptions): Promise<Schemas.ExternalMetricDefinitionListing> {
    return this.http.request<Schemas.ExternalMetricDefinitionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/employeeperformance/externalmetrics/definitions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create External Metric Definition
   *
   * `POST /api/v2/employeeperformance/externalmetrics/definitions`
   * OAuth Scopes: employee-performance
   * Permissions (ANY): employeePerformance:externalMetricDefinition:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-definitions
   */
  async postEmployeeperformanceExternalmetricsDefinitions(params: Gamification_postEmployeeperformanceExternalmetricsDefinitionsParams = {}, options?: RequestOptions): Promise<Schemas.ExternalMetricDefinition> {
    return this.http.request<Schemas.ExternalMetricDefinition>({
      ...options,
      method: "POST",
      path: "/api/v2/employeeperformance/externalmetrics/definitions",
      body: params.body,
    });
  }

  /**
   * Get an External Metric Definition
   *
   * `GET /api/v2/employeeperformance/externalmetrics/definitions/{metricId}`
   * OAuth Scopes: employee-performance, employee-performance:readonly
   * Permissions (ANY): employeePerformance:externalMetricDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions--metricId-
   */
  async getEmployeeperformanceExternalmetricsDefinition(params: Gamification_getEmployeeperformanceExternalmetricsDefinitionParams, options?: RequestOptions): Promise<Schemas.ExternalMetricDefinition> {
    return this.http.request<Schemas.ExternalMetricDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/employeeperformance/externalmetrics/definitions/{metricId}",
      pathParams: { metricId: params.metricId },
    });
  }

  /**
   * Update External Metric Definition
   *
   * `PATCH /api/v2/employeeperformance/externalmetrics/definitions/{metricId}`
   * OAuth Scopes: employee-performance
   * Permissions (ANY): employeePerformance:externalMetricDefinition:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeperformance-externalmetrics-definitions--metricId-
   */
  async patchEmployeeperformanceExternalmetricsDefinition(params: Gamification_patchEmployeeperformanceExternalmetricsDefinitionParams, options?: RequestOptions): Promise<Schemas.ExternalMetricDefinition> {
    return this.http.request<Schemas.ExternalMetricDefinition>({
      ...options,
      method: "PATCH",
      path: "/api/v2/employeeperformance/externalmetrics/definitions/{metricId}",
      pathParams: { metricId: params.metricId },
      body: params.body,
    });
  }

  /**
   * Delete an External Metric Definition
   *
   * `DELETE /api/v2/employeeperformance/externalmetrics/definitions/{metricId}`
   * OAuth Scopes: employee-performance
   * Permissions (ANY): employeePerformance:externalMetricDefinition:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeperformance-externalmetrics-definitions--metricId-
   */
  async deleteEmployeeperformanceExternalmetricsDefinition(params: Gamification_deleteEmployeeperformanceExternalmetricsDefinitionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/employeeperformance/externalmetrics/definitions/{metricId}",
      pathParams: { metricId: params.metricId },
    });
  }

  /**
   * Get a List of Contests (Admin)
   *
   * `GET /api/v2/gamification/contests`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests
   */
  async getGamificationContests(params: Gamification_getGamificationContestsParams = {}, options?: RequestOptions): Promise<Schemas.GetContestsEssentialsListing> {
    return this.http.request<Schemas.GetContestsEssentialsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { status: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a Contest
   *
   * `POST /api/v2/gamification/contests`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:contest:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests
   */
  async postGamificationContests(params: Gamification_postGamificationContestsParams, options?: RequestOptions): Promise<Schemas.ContestsResponse> {
    return this.http.request<Schemas.ContestsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/contests",
      body: params.body,
    });
  }

  /**
   * Get a List of Contests (Agent/Supervisor)
   *
   * `GET /api/v2/gamification/contests/me`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ALL): gamification:contest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests-me
   */
  async getGamificationContestsMe(params: Gamification_getGamificationContestsMeParams = {}, options?: RequestOptions): Promise<Schemas.GetContestsEssentialsListing> {
    return this.http.request<Schemas.GetContestsEssentialsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { status: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Generates pre-signed URL to upload a prize image for gamification contests
   *
   * `POST /api/v2/gamification/contests/uploads/prizeimages`
   * OAuth Scopes: gamification
   * Permissions (ALL): gamification:contestPrizeImage:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
   */
  async postGamificationContestsUploadsPrizeimages(params: Gamification_postGamificationContestsUploadsPrizeimagesParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/contests/uploads/prizeimages",
      body: params.body,
    });
  }

  /**
   * Get a Contest by Id
   *
   * `GET /api/v2/gamification/contests/{contestId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId-
   */
  async getGamificationContest(params: Gamification_getGamificationContestParams, options?: RequestOptions): Promise<Schemas.ContestsResponse> {
    return this.http.request<Schemas.ContestsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}",
      pathParams: { contestId: params.contestId },
    });
  }

  /**
   * Update a Contest by Id
   *
   * `PUT /api/v2/gamification/contests/{contestId}`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:contest:edit, gamification:contest:editAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-contests--contestId-
   */
  async putGamificationContest(params: Gamification_putGamificationContestParams, options?: RequestOptions): Promise<Schemas.ContestsResponse> {
    return this.http.request<Schemas.ContestsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/gamification/contests/{contestId}",
      pathParams: { contestId: params.contestId },
      body: params.body,
    });
  }

  /**
   * Finalize a Contest by Id
   *
   * `PATCH /api/v2/gamification/contests/{contestId}`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:contestStatus:edit, gamification:contestStatus:editAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-gamification-contests--contestId-
   */
  async patchGamificationContest(params: Gamification_patchGamificationContestParams, options?: RequestOptions): Promise<Schemas.ContestsResponse> {
    return this.http.request<Schemas.ContestsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/gamification/contests/{contestId}",
      pathParams: { contestId: params.contestId },
      body: params.body,
    });
  }

  /**
   * Delete a Contest by Id
   *
   * `DELETE /api/v2/gamification/contests/{contestId}`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:contest:delete, gamification:contest:deleteAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-gamification-contests--contestId-
   */
  async deleteGamificationContest(params: Gamification_deleteGamificationContestParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/gamification/contests/{contestId}",
      pathParams: { contestId: params.contestId },
    });
  }

  /**
   * Get Contest Scores (Admin)
   *
   * `GET /api/v2/gamification/contests/{contestId}/agents/scores`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores
   */
  async getGamificationContestAgentsScores(params: Gamification_getGamificationContestAgentsScoresParams, options?: RequestOptions): Promise<Schemas.ContestScoresAgentsPagedList> {
    return this.http.request<Schemas.ContestScoresAgentsPagedList>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}/agents/scores",
      pathParams: { contestId: params.contestId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Contest Scores for the requesting Agent/Supervisor
   *
   * `GET /api/v2/gamification/contests/{contestId}/agents/scores/me`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ALL): gamification:contest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-me
   */
  async getGamificationContestAgentsScoresMe(params: Gamification_getGamificationContestAgentsScoresMeParams, options?: RequestOptions): Promise<Schemas.ContestScoresAgentsPagedList> {
    return this.http.request<Schemas.ContestScoresAgentsPagedList>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}/agents/scores/me",
      pathParams: { contestId: params.contestId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Contest Score Trend (Average Trend)
   *
   * `GET /api/v2/gamification/contests/{contestId}/agents/scores/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends
   */
  async getGamificationContestAgentsScoresTrends(params: Gamification_getGamificationContestAgentsScoresTrendsParams, options?: RequestOptions): Promise<Schemas.ContestScoresGroupTrendList> {
    return this.http.request<Schemas.ContestScoresGroupTrendList>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}/agents/scores/trends",
      pathParams: { contestId: params.contestId },
    });
  }

  /**
   * Get a Contest Score Trend for the requesting Agent
   *
   * `GET /api/v2/gamification/contests/{contestId}/agents/scores/trends/me`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends-me
   */
  async getGamificationContestAgentsScoresTrendsMe(params: Gamification_getGamificationContestAgentsScoresTrendsMeParams, options?: RequestOptions): Promise<Schemas.ContestScoresAgentTrendList> {
    return this.http.request<Schemas.ContestScoresAgentTrendList>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}/agents/scores/trends/me",
      pathParams: { contestId: params.contestId },
    });
  }

  /**
   * Get a Contest Prize Image by Id
   *
   * `GET /api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:contest:view, gamification:contest:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--prizeimages--prizeImageId-
   */
  async getGamificationContestPrizeimage(params: Gamification_getGamificationContestPrizeimageParams, options?: RequestOptions): Promise<Schemas.PrizeImages> {
    return this.http.request<Schemas.PrizeImages>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}",
      pathParams: { contestId: params.contestId, prizeImageId: params.prizeImageId },
    });
  }

  /**
   * Get insights summary
   *
   * `GET /api/v2/gamification/insights`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights
   */
  async getGamificationInsights(params: Gamification_getGamificationInsightsParams, options?: RequestOptions): Promise<Schemas.InsightsSummary> {
    return this.http.request<Schemas.InsightsSummary>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights details for the current user
   *
   * `GET /api/v2/gamification/insights/details`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-details
   */
  async getGamificationInsightsDetails(params: Gamification_getGamificationInsightsDetailsParams, options?: RequestOptions): Promise<Schemas.InsightsDetails> {
    return this.http.request<Schemas.InsightsDetails>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/details",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights overall trend for the current user
   *
   * `GET /api/v2/gamification/insights/groups/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends
   */
  async getGamificationInsightsGroupsTrends(params: Gamification_getGamificationInsightsGroupsTrendsParams, options?: RequestOptions): Promise<Schemas.InsightsTrend> {
    return this.http.request<Schemas.InsightsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/groups/trends",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights overall trend
   *
   * `GET /api/v2/gamification/insights/groups/trends/all`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends-all
   */
  async getGamificationInsightsGroupsTrendsAll(params: Gamification_getGamificationInsightsGroupsTrendsAllParams, options?: RequestOptions): Promise<Schemas.InsightsTrend> {
    return this.http.request<Schemas.InsightsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/groups/trends/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query managers in a profile during a period of time
   *
   * `GET /api/v2/gamification/insights/managers`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-managers
   */
  async getGamificationInsightsManagers(params: Gamification_getGamificationInsightsManagersParams, options?: RequestOptions): Promise<Schemas.InsightsAgents> {
    return this.http.request<Schemas.InsightsAgents>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/managers",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query users in a profile during a period of time
   *
   * `GET /api/v2/gamification/insights/members`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-members
   */
  async getGamificationInsightsMembers(params: Gamification_getGamificationInsightsMembersParams, options?: RequestOptions): Promise<Schemas.InsightsAgents> {
    return this.http.request<Schemas.InsightsAgents>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/members",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights rankings
   *
   * `GET /api/v2/gamification/insights/rankings`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-rankings
   */
  async getGamificationInsightsRankings(params: Gamification_getGamificationInsightsRankingsParams, options?: RequestOptions): Promise<Schemas.InsightsRankings> {
    return this.http.request<Schemas.InsightsRankings>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/rankings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights user trend for the current user
   *
   * `GET /api/v2/gamification/insights/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-trends
   */
  async getGamificationInsightsTrends(params: Gamification_getGamificationInsightsTrendsParams, options?: RequestOptions): Promise<Schemas.UserInsightsTrend> {
    return this.http.request<Schemas.UserInsightsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/trends",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights details for the user
   *
   * `GET /api/v2/gamification/insights/users/{userId}/details`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--details
   */
  async getGamificationInsightsUserDetails(params: Gamification_getGamificationInsightsUserDetailsParams, options?: RequestOptions): Promise<Schemas.InsightsDetails> {
    return this.http.request<Schemas.InsightsDetails>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/users/{userId}/details",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get insights user trend for the user
   *
   * `GET /api/v2/gamification/insights/users/{userId}/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:insights:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--trends
   */
  async getGamificationInsightsUserTrends(params: Gamification_getGamificationInsightsUserTrendsParams, options?: RequestOptions): Promise<Schemas.UserInsightsTrend> {
    return this.http.request<Schemas.UserInsightsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/insights/users/{userId}/trends",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Leaderboard of the requesting user's division or performance profile
   *
   * `GET /api/v2/gamification/leaderboard`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard
   */
  async getGamificationLeaderboard(params: Gamification_getGamificationLeaderboardParams, options?: RequestOptions): Promise<Schemas.Leaderboard> {
    return this.http.request<Schemas.Leaderboard>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/leaderboard",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Leaderboard by filter type
   *
   * `GET /api/v2/gamification/leaderboard/all`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all
   */
  async getGamificationLeaderboardAll(params: Gamification_getGamificationLeaderboardAllParams, options?: RequestOptions): Promise<Schemas.Leaderboard> {
    return this.http.request<Schemas.Leaderboard>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/leaderboard/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Best Points by division or performance profile
   *
   * `GET /api/v2/gamification/leaderboard/all/bestpoints`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all-bestpoints
   */
  async getGamificationLeaderboardAllBestpoints(params: Gamification_getGamificationLeaderboardAllBestpointsParams, options?: RequestOptions): Promise<Schemas.OverallBestPoints> {
    return this.http.request<Schemas.OverallBestPoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/leaderboard/all/bestpoints",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Best Points of the requesting user's current performance profile or division
   *
   * `GET /api/v2/gamification/leaderboard/bestpoints`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-bestpoints
   */
  async getGamificationLeaderboardBestpoints(options?: RequestOptions): Promise<Schemas.OverallBestPoints> {
    return this.http.request<Schemas.OverallBestPoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/leaderboard/bestpoints",
    });
  }

  /**
   * All metric definitions
   *
   * Retrieves the metric definitions and their corresponding default objectives used to create a gamified metric
   *
   * `GET /api/v2/gamification/metricdefinitions`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions
   */
  async getGamificationMetricdefinitions(options?: RequestOptions): Promise<Schemas.GetMetricDefinitionsResponse> {
    return this.http.request<Schemas.GetMetricDefinitionsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/metricdefinitions",
    });
  }

  /**
   * Metric definition by id
   *
   * `GET /api/v2/gamification/metricdefinitions/{metricDefinitionId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions--metricDefinitionId-
   */
  async getGamificationMetricdefinition(params: Gamification_getGamificationMetricdefinitionParams, options?: RequestOptions): Promise<Schemas.MetricDefinition> {
    return this.http.request<Schemas.MetricDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/metricdefinitions/{metricDefinitionId}",
      pathParams: { metricDefinitionId: params.metricDefinitionId },
    });
  }

  /**
   * All performance profiles
   *
   * `GET /api/v2/gamification/profiles`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles
   */
  async getGamificationProfiles(options?: RequestOptions): Promise<Schemas.GetProfilesResponse> {
    return this.http.request<Schemas.GetProfilesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles",
    });
  }

  /**
   * Create a new custom performance profile
   *
   * `POST /api/v2/gamification/profiles`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles
   */
  async postGamificationProfiles(params: Gamification_postGamificationProfilesParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Performance profile of the requesting user
   *
   * `GET /api/v2/gamification/profiles/users/me`
   * OAuth Scopes: gamification, gamification:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users-me
   */
  async getGamificationProfilesUsersMe(params: Gamification_getGamificationProfilesUsersMeParams = {}, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/users/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query performance profiles in date range for the current user
   *
   * `POST /api/v2/gamification/profiles/users/me/query`
   * OAuth Scopes: gamification, gamification:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users-me-query
   */
  async postGamificationProfilesUsersMeQuery(params: Gamification_postGamificationProfilesUsersMeQueryParams, options?: RequestOptions): Promise<Schemas.UserProfilesInDateRange> {
    return this.http.request<Schemas.UserProfilesInDateRange>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/users/me/query",
      body: params.body,
    });
  }

  /**
   * Performance profile of a user
   *
   * `GET /api/v2/gamification/profiles/users/{userId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users--userId-
   */
  async getGamificationProfilesUser(params: Gamification_getGamificationProfilesUserParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/users/{userId}",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query performance profiles in date range for a user
   *
   * `POST /api/v2/gamification/profiles/users/{userId}/query`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:agentProfileMembership:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users--userId--query
   */
  async postGamificationProfilesUserQuery(params: Gamification_postGamificationProfilesUserQueryParams, options?: RequestOptions): Promise<Schemas.UserProfilesInDateRange> {
    return this.http.request<Schemas.UserProfilesInDateRange>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/users/{userId}/query",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Performance profile by id
   *
   * `GET /api/v2/gamification/profiles/{profileId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId-
   */
  async getGamificationProfile(params: Gamification_getGamificationProfileParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/{profileId}",
      pathParams: { profileId: params.profileId },
    });
  }

  /**
   * Updates a performance profile
   *
   * `PUT /api/v2/gamification/profiles/{profileId}`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId-
   */
  async putGamificationProfile(params: Gamification_putGamificationProfileParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "PUT",
      path: "/api/v2/gamification/profiles/{profileId}",
      pathParams: { profileId: params.profileId },
      body: params.body,
    });
  }

  /**
   * Activate a performance profile
   *
   * `POST /api/v2/gamification/profiles/{profileId}/activate`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--activate
   */
  async postGamificationProfileActivate(params: Gamification_postGamificationProfileActivateParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{profileId}/activate",
      pathParams: { profileId: params.profileId },
    });
  }

  /**
   * Deactivate a performance profile
   *
   * `POST /api/v2/gamification/profiles/{profileId}/deactivate`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--deactivate
   */
  async postGamificationProfileDeactivate(params: Gamification_postGamificationProfileDeactivateParams, options?: RequestOptions): Promise<Schemas.PerformanceProfile> {
    return this.http.request<Schemas.PerformanceProfile>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{profileId}/deactivate",
      pathParams: { profileId: params.profileId },
    });
  }

  /**
   * Members of a given performance profile
   *
   * `GET /api/v2/gamification/profiles/{profileId}/members`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--members
   */
  async getGamificationProfileMembers(params: Gamification_getGamificationProfileMembersParams, options?: RequestOptions): Promise<Schemas.MemberListing> {
    return this.http.request<Schemas.MemberListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/{profileId}/members",
      pathParams: { profileId: params.profileId },
    });
  }

  /**
   * Assign members to a given performance profile
   *
   * `POST /api/v2/gamification/profiles/{profileId}/members`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members
   */
  async postGamificationProfileMembers(params: Gamification_postGamificationProfileMembersParams, options?: RequestOptions): Promise<Schemas.Assignment> {
    return this.http.request<Schemas.Assignment>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{profileId}/members",
      pathParams: { profileId: params.profileId },
      body: params.body,
    });
  }

  /**
   * Validate member assignment
   *
   * `POST /api/v2/gamification/profiles/{profileId}/members/validate`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members-validate
   */
  async postGamificationProfileMembersValidate(params: Gamification_postGamificationProfileMembersValidateParams, options?: RequestOptions): Promise<Schemas.AssignmentValidation> {
    return this.http.request<Schemas.AssignmentValidation>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{profileId}/members/validate",
      pathParams: { profileId: params.profileId },
      body: params.body,
    });
  }

  /**
   * All gamified metrics for a given performance profile
   *
   * `GET /api/v2/gamification/profiles/{profileId}/metrics`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics
   */
  async getGamificationProfileMetrics(params: Gamification_getGamificationProfileMetricsParams, options?: RequestOptions): Promise<Schemas.GetMetricResponse> {
    return this.http.request<Schemas.GetMetricResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/{profileId}/metrics",
      pathParams: { profileId: params.profileId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a gamified metric with a given metric definition and metric objective under in a performance profile
   *
   * `POST /api/v2/gamification/profiles/{profileId}/metrics`
   * OAuth Scopes: gamification
   * Permissions (ALL): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--metrics
   */
  async postGamificationProfileMetrics(params: Gamification_postGamificationProfileMetricsParams, options?: RequestOptions): Promise<Schemas.Metric> {
    return this.http.request<Schemas.Metric>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{profileId}/metrics",
      pathParams: { profileId: params.profileId },
      body: params.body,
    });
  }

  /**
   * All metrics for a given performance profile with objective details such as order and maxPoints
   *
   * `GET /api/v2/gamification/profiles/{profileId}/metrics/objectivedetails`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics-objectivedetails
   */
  async getGamificationProfileMetricsObjectivedetails(params: Gamification_getGamificationProfileMetricsObjectivedetailsParams, options?: RequestOptions): Promise<Schemas.GetMetricsResponse> {
    return this.http.request<Schemas.GetMetricsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/{profileId}/metrics/objectivedetails",
      pathParams: { profileId: params.profileId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Performance profile gamified metric by id
   *
   * `GET /api/v2/gamification/profiles/{profileId}/metrics/{metricId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics--metricId-
   */
  async getGamificationProfileMetric(params: Gamification_getGamificationProfileMetricParams, options?: RequestOptions): Promise<Schemas.Metric> {
    return this.http.request<Schemas.Metric>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/profiles/{profileId}/metrics/{metricId}",
      pathParams: { profileId: params.profileId, metricId: params.metricId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Updates a metric in performance profile
   *
   * `PUT /api/v2/gamification/profiles/{profileId}/metrics/{metricId}`
   * OAuth Scopes: gamification
   * Permissions (ALL): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId--metrics--metricId-
   */
  async putGamificationProfileMetric(params: Gamification_putGamificationProfileMetricParams, options?: RequestOptions): Promise<Schemas.Metric> {
    return this.http.request<Schemas.Metric>({
      ...options,
      method: "PUT",
      path: "/api/v2/gamification/profiles/{profileId}/metrics/{metricId}",
      pathParams: { profileId: params.profileId, metricId: params.metricId },
      body: params.body,
    });
  }

  /**
   * Creates a linked metric
   *
   * `POST /api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--sourceProfileId--metrics--sourceMetricId--link
   */
  async postGamificationProfileMetricLink(params: Gamification_postGamificationProfileMetricLinkParams, options?: RequestOptions): Promise<Schemas.Metric> {
    return this.http.request<Schemas.Metric>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link",
      pathParams: { sourceProfileId: params.sourceProfileId, sourceMetricId: params.sourceMetricId },
      body: params.body,
    });
  }

  /**
   * Workday performance metrics of the requesting user
   *
   * `GET /api/v2/gamification/scorecards`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards
   */
  async getGamificationScorecards(params: Gamification_getGamificationScorecardsParams, options?: RequestOptions): Promise<Schemas.WorkdayMetricListing> {
    return this.http.request<Schemas.WorkdayMetricListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Attendance status metrics of the requesting user
   *
   * `GET /api/v2/gamification/scorecards/attendance`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-attendance
   */
  async getGamificationScorecardsAttendance(params: Gamification_getGamificationScorecardsAttendanceParams, options?: RequestOptions): Promise<Schemas.AttendanceStatusListing> {
    return this.http.request<Schemas.AttendanceStatusListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/attendance",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Best points of the requesting user
   *
   * `GET /api/v2/gamification/scorecards/bestpoints`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-bestpoints
   */
  async getGamificationScorecardsBestpoints(options?: RequestOptions): Promise<Schemas.UserBestPoints> {
    return this.http.request<Schemas.UserBestPoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/bestpoints",
    });
  }

  /**
   * All-time points of the requesting user
   *
   * `GET /api/v2/gamification/scorecards/points/alltime`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-alltime
   */
  async getGamificationScorecardsPointsAlltime(params: Gamification_getGamificationScorecardsPointsAlltimeParams, options?: RequestOptions): Promise<Schemas.AllTimePoints> {
    return this.http.request<Schemas.AllTimePoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/points/alltime",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Average points of the requesting user's division or performance profile
   *
   * `GET /api/v2/gamification/scorecards/points/average`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-average
   */
  async getGamificationScorecardsPointsAverage(params: Gamification_getGamificationScorecardsPointsAverageParams, options?: RequestOptions): Promise<Schemas.SingleWorkdayAveragePoints> {
    return this.http.request<Schemas.SingleWorkdayAveragePoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/points/average",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Points trends of the requesting user
   *
   * `GET /api/v2/gamification/scorecards/points/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-trends
   */
  async getGamificationScorecardsPointsTrends(params: Gamification_getGamificationScorecardsPointsTrendsParams, options?: RequestOptions): Promise<Schemas.WorkdayPointsTrend> {
    return this.http.request<Schemas.WorkdayPointsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/points/trends",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Average performance values trends by metric of a division or a performance profile
   *
   * `GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users-values-trends
   */
  async getGamificationScorecardsProfileMetricUsersValuesTrends(params: Gamification_getGamificationScorecardsProfileMetricUsersValuesTrendsParams, options?: RequestOptions): Promise<Schemas.MetricValueTrendAverage> {
    return this.http.request<Schemas.MetricValueTrendAverage>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends",
      pathParams: { profileId: params.profileId, metricId: params.metricId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Average performance values trends by metric of a user
   *
   * `GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users--userId--values-trends
   */
  async getGamificationScorecardsProfileMetricUserValuesTrends(params: Gamification_getGamificationScorecardsProfileMetricUserValuesTrendsParams, options?: RequestOptions): Promise<Schemas.MetricValueTrendAverage> {
    return this.http.request<Schemas.MetricValueTrendAverage>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends",
      pathParams: { profileId: params.profileId, metricId: params.metricId, userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Average performance values trends by metric of the requesting user
   *
   * `GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--values-trends
   */
  async getGamificationScorecardsProfileMetricValuesTrends(params: Gamification_getGamificationScorecardsProfileMetricValuesTrendsParams, options?: RequestOptions): Promise<Schemas.MetricValueTrendAverage> {
    return this.http.request<Schemas.MetricValueTrendAverage>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends",
      pathParams: { profileId: params.profileId, metricId: params.metricId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Workday average points by target group
   *
   * `GET /api/v2/gamification/scorecards/users/points/average`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-points-average
   */
  async getGamificationScorecardsUsersPointsAverage(params: Gamification_getGamificationScorecardsUsersPointsAverageParams, options?: RequestOptions): Promise<Schemas.SingleWorkdayAveragePoints> {
    return this.http.request<Schemas.SingleWorkdayAveragePoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/points/average",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Workday average values by target group
   *
   * `GET /api/v2/gamification/scorecards/users/values/average`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-average
   */
  async getGamificationScorecardsUsersValuesAverage(params: Gamification_getGamificationScorecardsUsersValuesAverageParams, options?: RequestOptions): Promise<Schemas.SingleWorkdayAverageValues> {
    return this.http.request<Schemas.SingleWorkdayAverageValues>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/values/average",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Values trend by target group
   *
   * `GET /api/v2/gamification/scorecards/users/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-trends
   */
  async getGamificationScorecardsUsersValuesTrends(params: Gamification_getGamificationScorecardsUsersValuesTrendsParams, options?: RequestOptions): Promise<Schemas.WorkdayValuesTrend> {
    return this.http.request<Schemas.WorkdayValuesTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/values/trends",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Workday performance metrics for a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId-
   */
  async getGamificationScorecardsUser(params: Gamification_getGamificationScorecardsUserParams, options?: RequestOptions): Promise<Schemas.WorkdayMetricListing> {
    return this.http.request<Schemas.WorkdayMetricListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Attendance status metrics for a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}/attendance`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--attendance
   */
  async getGamificationScorecardsUserAttendance(params: Gamification_getGamificationScorecardsUserAttendanceParams, options?: RequestOptions): Promise<Schemas.AttendanceStatusListing> {
    return this.http.request<Schemas.AttendanceStatusListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}/attendance",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Best points of a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}/bestpoints`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--bestpoints
   */
  async getGamificationScorecardsUserBestpoints(params: Gamification_getGamificationScorecardsUserBestpointsParams, options?: RequestOptions): Promise<Schemas.UserBestPoints> {
    return this.http.request<Schemas.UserBestPoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}/bestpoints",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * All-time points for a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}/points/alltime`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-alltime
   */
  async getGamificationScorecardsUserPointsAlltime(params: Gamification_getGamificationScorecardsUserPointsAlltimeParams, options?: RequestOptions): Promise<Schemas.AllTimePoints> {
    return this.http.request<Schemas.AllTimePoints>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}/points/alltime",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Points trend for a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}/points/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-trends
   */
  async getGamificationScorecardsUserPointsTrends(params: Gamification_getGamificationScorecardsUserPointsTrendsParams, options?: RequestOptions): Promise<Schemas.WorkdayPointsTrend> {
    return this.http.request<Schemas.WorkdayPointsTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}/points/trends",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Values trends of a user
   *
   * `GET /api/v2/gamification/scorecards/users/{userId}/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--values-trends
   */
  async getGamificationScorecardsUserValuesTrends(params: Gamification_getGamificationScorecardsUserValuesTrendsParams, options?: RequestOptions): Promise<Schemas.WorkdayValuesTrend> {
    return this.http.request<Schemas.WorkdayValuesTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/users/{userId}/values/trends",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Average values of the requesting user's division or performance profile
   *
   * `GET /api/v2/gamification/scorecards/values/average`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-average
   */
  async getGamificationScorecardsValuesAverage(params: Gamification_getGamificationScorecardsValuesAverageParams, options?: RequestOptions): Promise<Schemas.SingleWorkdayAverageValues> {
    return this.http.request<Schemas.SingleWorkdayAverageValues>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/values/average",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Values trends of the requesting user or group
   *
   * `GET /api/v2/gamification/scorecards/values/trends`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-trends
   */
  async getGamificationScorecardsValuesTrends(params: Gamification_getGamificationScorecardsValuesTrendsParams, options?: RequestOptions): Promise<Schemas.WorkdayValuesTrend> {
    return this.http.request<Schemas.WorkdayValuesTrend>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/scorecards/values/trends",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gamification activation status
   *
   * `GET /api/v2/gamification/status`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:update, gamification:profile:view, gamification:scorecard:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-status
   */
  async getGamificationStatus(options?: RequestOptions): Promise<Schemas.GamificationStatus> {
    return this.http.request<Schemas.GamificationStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/status",
    });
  }

  /**
   * Update gamification activation status
   *
   * `PUT /api/v2/gamification/status`
   * OAuth Scopes: gamification
   * Permissions (ANY): gamification:profile:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-status
   */
  async putGamificationStatus(params: Gamification_putGamificationStatusParams, options?: RequestOptions): Promise<Schemas.GamificationStatus> {
    return this.http.request<Schemas.GamificationStatus>({
      ...options,
      method: "PUT",
      path: "/api/v2/gamification/status",
      body: params.body,
    });
  }

  /**
   * All objective templates
   *
   * `GET /api/v2/gamification/templates`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates
   */
  async getGamificationTemplates(options?: RequestOptions): Promise<Schemas.GetTemplatesResponse> {
    return this.http.request<Schemas.GetTemplatesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/templates",
    });
  }

  /**
   * Objective template by id
   *
   * `GET /api/v2/gamification/templates/{templateId}`
   * OAuth Scopes: gamification, gamification:readonly
   * Permissions (ANY): gamification:profile:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates--templateId-
   */
  async getGamificationTemplate(params: Gamification_getGamificationTemplateParams, options?: RequestOptions): Promise<Schemas.ObjectiveTemplate> {
    return this.http.request<Schemas.ObjectiveTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/gamification/templates/{templateId}",
      pathParams: { templateId: params.templateId },
    });
  }

}
