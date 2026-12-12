"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Gamification (gamification) — 78 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class GamificationApi:
    """Synchronous Gamification API (78 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_employeeperformance_externalmetrics_data(
        self,
        *,
        body: _schemas.ExternalMetricDataWriteRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDataWriteResponse:
        """Write External Metric Data

        POST /api/v2/employeeperformance/externalmetrics/data
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricData:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-data
        """
        return self._http.request(
            method='POST',
            path='/api/v2/employeeperformance/externalmetrics/data',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_employeeperformance_externalmetrics_definitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinitionListing:
        """Get a list of External Metric Definitions of an organization, sorted by name in ascending order

        GET /api/v2/employeeperformance/externalmetrics/definitions
        OAuth Scopes: employee-performance, employee-performance:readonly
        Permissions (ANY): employeePerformance:externalMetricDefinition:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/employeeperformance/externalmetrics/definitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_employeeperformance_externalmetrics_definitions(
        self,
        *,
        body: _schemas.ExternalMetricDefinitionCreateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Create External Metric Definition

        POST /api/v2/employeeperformance/externalmetrics/definitions
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-definitions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/employeeperformance/externalmetrics/definitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Get an External Metric Definition

        GET /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance, employee-performance:readonly
        Permissions (ANY): employeePerformance:externalMetricDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        body: _schemas.ExternalMetricDefinitionUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Update External Metric Definition

        PATCH /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an External Metric Definition

        DELETE /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetContestsEssentialsListing:
        """Get a List of Contests (Admin)

        GET /api/v2/gamification/contests
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:viewAll
        Query params: pageNumber, pageSize, dateStart, dateEnd, status, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests',
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_contests(
        self,
        *,
        body: _schemas.ContestsCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Creates a Contest

        POST /api/v2/gamification/contests
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/contests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contests_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetContestsEssentialsListing:
        """Get a List of Contests (Agent/Supervisor)

        GET /api/v2/gamification/contests/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ALL): gamification:contest:view
        Query params: pageNumber, pageSize, dateStart, dateEnd, status, sortBy, sortOrder, view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/me',
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_contests_uploads_prizeimages(
        self,
        *,
        body: _schemas.GamificationContestPrizeImageUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload a prize image for gamification contests

        POST /api/v2/gamification/contests/uploads/prizeimages
        OAuth Scopes: gamification
        Permissions (ALL): gamification:contestPrizeImage:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/contests/uploads/prizeimages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Get a Contest by Id

        GET /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    def put_gamification_contest(
        self,
        *,
        contest_id: str,
        body: _schemas.ContestsCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Update a Contest by Id

        PUT /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:edit, gamification:contest:editAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-contests--contestId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_gamification_contest(
        self,
        *,
        contest_id: str,
        body: _schemas.ContestsFinalizeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Finalize a Contest by Id

        PATCH /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contestStatus:edit, gamification:contestStatus:editAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-gamification-contests--contestId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_gamification_contest(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Contest by Id

        DELETE /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:delete, gamification:contest:deleteAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-gamification-contests--contestId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest_agents_scores(
        self,
        *,
        contest_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentsPagedList:
        """Get Contest Scores (Admin)

        GET /api/v2/gamification/contests/{contestId}/agents/scores
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:viewAll
        Query params: pageNumber, pageSize, workday, returnsView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores',
            path_params={'contestId': contest_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest_agents_scores_me(
        self,
        *,
        contest_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentsPagedList:
        """Get Contest Scores for the requesting Agent/Supervisor

        GET /api/v2/gamification/contests/{contestId}/agents/scores/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ALL): gamification:contest:view
        Query params: pageNumber, pageSize, workday, returnsView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/me',
            path_params={'contestId': contest_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest_agents_scores_trends(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresGroupTrendList:
        """Get a Contest Score Trend (Average Trend)

        GET /api/v2/gamification/contests/{contestId}/agents/scores/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/trends',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest_agents_scores_trends_me(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentTrendList:
        """Get a Contest Score Trend for the requesting Agent

        GET /api/v2/gamification/contests/{contestId}/agents/scores/trends/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/trends/me',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_contest_prizeimage(
        self,
        *,
        contest_id: str,
        prize_image_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PrizeImages:
        """Get a Contest Prize Image by Id

        GET /api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view, gamification:contest:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--prizeimages--prizeImageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}',
            path_params={'contestId': contest_id, 'prizeImageId': prize_image_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsSummary:
        """Get insights summary

        GET /api/v2/gamification/insights
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday, pageSize, pageNumber, sortKey, sortMetricId, sortOrder, userIds, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsDetails:
        """Get insights details for the current user

        GET /api/v2/gamification/insights/details
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/details',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_groups_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsTrend:
        """Get insights overall trend for the current user

        GET /api/v2/gamification/insights/groups/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/groups/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_groups_trends_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsTrend:
        """Get insights overall trend

        GET /api/v2/gamification/insights/groups/trends/all
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/groups/trends/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_managers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsAgents:
        """Query managers in a profile during a period of time

        GET /api/v2/gamification/insights/managers
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, startWorkday, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-managers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/managers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_members(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsAgents:
        """Query users in a profile during a period of time

        GET /api/v2/gamification/insights/members
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, startWorkday, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/members',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_rankings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsRankings:
        """Get insights rankings

        GET /api/v2/gamification/insights/rankings
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday, sortKey, sortMetricId, sectionSize, userIds, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-rankings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/rankings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserInsightsTrend:
        """Get insights user trend for the current user

        GET /api/v2/gamification/insights/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_user_details(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsDetails:
        """Get insights details for the user

        GET /api/v2/gamification/insights/users/{userId}/details
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/users/{userId}/details',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_insights_user_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserInsightsTrend:
        """Get insights user trend for the user

        GET /api/v2/gamification/insights/users/{userId}/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/users/{userId}/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_leaderboard(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Leaderboard:
        """Leaderboard of the requesting user's division or performance profile

        GET /api/v2/gamification/leaderboard
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view
        Query params: startWorkday, endWorkday, metricId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_leaderboard_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Leaderboard:
        """Leaderboard by filter type

        GET /api/v2/gamification/leaderboard/all
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, metricId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_leaderboard_all_bestpoints(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OverallBestPoints:
        """Best Points by division or performance profile

        GET /api/v2/gamification/leaderboard/all/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll
        Query params: filterType, filterId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all-bestpoints
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/all/bestpoints',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_leaderboard_bestpoints(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OverallBestPoints:
        """Best Points of the requesting user's current performance profile or division

        GET /api/v2/gamification/leaderboard/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-bestpoints
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/bestpoints',
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_metricdefinitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricDefinitionsResponse:
        """All metric definitions

        GET /api/v2/gamification/metricdefinitions
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/metricdefinitions',
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_metricdefinition(
        self,
        *,
        metric_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricDefinition:
        """Metric definition by id

        GET /api/v2/gamification/metricdefinitions/{metricDefinitionId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions--metricDefinitionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/metricdefinitions/{metricDefinitionId}',
            path_params={'metricDefinitionId': metric_definition_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profiles(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetProfilesResponse:
        """All performance profiles

        GET /api/v2/gamification/profiles
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles',
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profiles(
        self,
        *,
        body: _schemas.CreatePerformanceProfile | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Create a new custom performance profile

        POST /api/v2/gamification/profiles
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Query params: copyMetrics
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profiles_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile of the requesting user

        GET /api/v2/gamification/profiles/users/me
        OAuth Scopes: gamification, gamification:readonly
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/users/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profiles_users_me_query(
        self,
        *,
        body: _schemas.UserProfilesInDateRangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfilesInDateRange:
        """Query performance profiles in date range for the current user

        POST /api/v2/gamification/profiles/users/me/query
        OAuth Scopes: gamification, gamification:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users-me-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/users/me/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profiles_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile of a user

        GET /api/v2/gamification/profiles/users/{userId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profiles_user_query(
        self,
        *,
        user_id: str,
        body: _schemas.UserProfilesInDateRangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfilesInDateRange:
        """Query performance profiles in date range for a user

        POST /api/v2/gamification/profiles/users/{userId}/query
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:agentProfileMembership:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users--userId--query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/users/{userId}/query',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profile(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile by id

        GET /api/v2/gamification/profiles/{profileId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    def put_gamification_profile(
        self,
        *,
        profile_id: str,
        body: _schemas.PerformanceProfile | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Updates a performance profile

        PUT /api/v2/gamification/profiles/{profileId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/gamification/profiles/{profileId}',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_activate(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Activate a performance profile

        POST /api/v2/gamification/profiles/{profileId}/activate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--activate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/activate',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_deactivate(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Deactivate a performance profile

        POST /api/v2/gamification/profiles/{profileId}/deactivate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--deactivate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/deactivate',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profile_members(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MemberListing:
        """Members of a given performance profile

        GET /api/v2/gamification/profiles/{profileId}/members
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/members',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_members(
        self,
        *,
        profile_id: str,
        body: _schemas.AssignUsers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assignment:
        """Assign members to a given performance profile

        POST /api/v2/gamification/profiles/{profileId}/members
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/members',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_members_validate(
        self,
        *,
        profile_id: str,
        body: _schemas.ValidateAssignUsers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignmentValidation:
        """Validate member assignment

        POST /api/v2/gamification/profiles/{profileId}/members/validate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/members/validate',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profile_metrics(
        self,
        *,
        profile_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricResponse:
        """All gamified metrics for a given performance profile

        GET /api/v2/gamification/profiles/{profileId}/metrics
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: expand, workday, metricIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics',
            path_params={'profileId': profile_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_metrics(
        self,
        *,
        profile_id: str,
        body: _schemas.CreateMetric | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Creates a gamified metric with a given metric definition and metric objective under in a performance profile

        POST /api/v2/gamification/profiles/{profileId}/metrics
        OAuth Scopes: gamification
        Permissions (ALL): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--metrics
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/metrics',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profile_metrics_objectivedetails(
        self,
        *,
        profile_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricsResponse:
        """All metrics for a given performance profile with objective details such as order and maxPoints

        GET /api/v2/gamification/profiles/{profileId}/metrics/objectivedetails
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics-objectivedetails
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics/objectivedetails',
            path_params={'profileId': profile_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_profile_metric(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Performance profile gamified metric by id

        GET /api/v2/gamification/profiles/{profileId}/metrics/{metricId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics--metricId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics/{metricId}',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_gamification_profile_metric(
        self,
        *,
        profile_id: str,
        metric_id: str,
        body: _schemas.CreateMetric | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Updates a metric in performance profile

        PUT /api/v2/gamification/profiles/{profileId}/metrics/{metricId}
        OAuth Scopes: gamification
        Permissions (ALL): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId--metrics--metricId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/gamification/profiles/{profileId}/metrics/{metricId}',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_gamification_profile_metric_link(
        self,
        *,
        source_profile_id: str,
        source_metric_id: str,
        body: _schemas.TargetPerformanceProfile | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Creates a linked metric

        POST /api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--sourceProfileId--metrics--sourceMetricId--link
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link',
            path_params={'sourceProfileId': source_profile_id, 'sourceMetricId': source_metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayMetricListing:
        """Workday performance metrics of the requesting user

        GET /api/v2/gamification/scorecards
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_attendance(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttendanceStatusListing:
        """Attendance status metrics of the requesting user

        GET /api/v2/gamification/scorecards/attendance
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: startWorkday, endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-attendance
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/attendance',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_bestpoints(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserBestPoints:
        """Best points of the requesting user

        GET /api/v2/gamification/scorecards/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-bestpoints
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/bestpoints',
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_points_alltime(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AllTimePoints:
        """All-time points of the requesting user

        GET /api/v2/gamification/scorecards/points/alltime
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-alltime
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/alltime',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_points_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAveragePoints:
        """Average points of the requesting user's division or performance profile

        GET /api/v2/gamification/scorecards/points/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-average
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_points_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayPointsTrend:
        """Points trends of the requesting user

        GET /api/v2/gamification/scorecards/points/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: startWorkday, endWorkday, dayOfWeek
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_profile_metric_users_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of a division or a performance profile

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users-values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_profile_metric_user_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of a user

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users--userId--values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id, 'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_profile_metric_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of the requesting user

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: filterType, startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_users_points_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAveragePoints:
        """Workday average points by target group

        GET /api/v2/gamification/scorecards/users/points/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-points-average
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/points/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_users_values_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAverageValues:
        """Workday average values by target group

        GET /api/v2/gamification/scorecards/users/values/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, workday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-average
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/values/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_users_values_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trend by target group

        GET /api/v2/gamification/scorecards/users/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/values/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayMetricListing:
        """Workday performance metrics for a user

        GET /api/v2/gamification/scorecards/users/{userId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: workday, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user_attendance(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttendanceStatusListing:
        """Attendance status metrics for a user

        GET /api/v2/gamification/scorecards/users/{userId}/attendance
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--attendance
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/attendance',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user_bestpoints(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserBestPoints:
        """Best points of a user

        GET /api/v2/gamification/scorecards/users/{userId}/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--bestpoints
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/bestpoints',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user_points_alltime(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AllTimePoints:
        """All-time points for a user

        GET /api/v2/gamification/scorecards/users/{userId}/points/alltime
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-alltime
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/points/alltime',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user_points_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayPointsTrend:
        """Points trend for a user

        GET /api/v2/gamification/scorecards/users/{userId}/points/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, dayOfWeek
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/points/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_user_values_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trends of a user

        GET /api/v2/gamification/scorecards/users/{userId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/values/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_values_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAverageValues:
        """Average values of the requesting user's division or performance profile

        GET /api/v2/gamification/scorecards/values/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-average
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/values/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_scorecards_values_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trends of the requesting user or group

        GET /api/v2/gamification/scorecards/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: filterType, referenceWorkday, startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-trends
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/values/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_status(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GamificationStatus:
        """Gamification activation status

        GET /api/v2/gamification/status
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:update, gamification:profile:view, gamification:scorecard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/status',
            headers=headers,
            timeout=timeout,
        )

    def put_gamification_status(
        self,
        *,
        body: _schemas.GamificationStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GamificationStatus:
        """Update gamification activation status

        PUT /api/v2/gamification/status
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-status
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/gamification/status',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_templates(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetTemplatesResponse:
        """All objective templates

        GET /api/v2/gamification/templates
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/templates',
            headers=headers,
            timeout=timeout,
        )

    def get_gamification_template(
        self,
        *,
        template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ObjectiveTemplate:
        """Objective template by id

        GET /api/v2/gamification/templates/{templateId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates--templateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gamification/templates/{templateId}',
            path_params={'templateId': template_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncGamificationApi:
    """Asynchronous Gamification API (78 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_employeeperformance_externalmetrics_data(
        self,
        *,
        body: _schemas.ExternalMetricDataWriteRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDataWriteResponse:
        """Write External Metric Data

        POST /api/v2/employeeperformance/externalmetrics/data
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricData:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-data
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/employeeperformance/externalmetrics/data',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_employeeperformance_externalmetrics_definitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinitionListing:
        """Get a list of External Metric Definitions of an organization, sorted by name in ascending order

        GET /api/v2/employeeperformance/externalmetrics/definitions
        OAuth Scopes: employee-performance, employee-performance:readonly
        Permissions (ANY): employeePerformance:externalMetricDefinition:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/employeeperformance/externalmetrics/definitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_employeeperformance_externalmetrics_definitions(
        self,
        *,
        body: _schemas.ExternalMetricDefinitionCreateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Create External Metric Definition

        POST /api/v2/employeeperformance/externalmetrics/definitions
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeperformance-externalmetrics-definitions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/employeeperformance/externalmetrics/definitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Get an External Metric Definition

        GET /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance, employee-performance:readonly
        Permissions (ANY): employeePerformance:externalMetricDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        body: _schemas.ExternalMetricDefinitionUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalMetricDefinition:
        """Update External Metric Definition

        PATCH /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_employeeperformance_externalmetrics_definition(
        self,
        *,
        metric_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an External Metric Definition

        DELETE /api/v2/employeeperformance/externalmetrics/definitions/{metricId}
        OAuth Scopes: employee-performance
        Permissions (ANY): employeePerformance:externalMetricDefinition:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeperformance-externalmetrics-definitions--metricId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/employeeperformance/externalmetrics/definitions/{metricId}',
            path_params={'metricId': metric_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetContestsEssentialsListing:
        """Get a List of Contests (Admin)

        GET /api/v2/gamification/contests
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:viewAll
        Query params: pageNumber, pageSize, dateStart, dateEnd, status, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests',
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_contests(
        self,
        *,
        body: _schemas.ContestsCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Creates a Contest

        POST /api/v2/gamification/contests
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/contests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contests_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetContestsEssentialsListing:
        """Get a List of Contests (Agent/Supervisor)

        GET /api/v2/gamification/contests/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ALL): gamification:contest:view
        Query params: pageNumber, pageSize, dateStart, dateEnd, status, sortBy, sortOrder, view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/me',
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_contests_uploads_prizeimages(
        self,
        *,
        body: _schemas.GamificationContestPrizeImageUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload a prize image for gamification contests

        POST /api/v2/gamification/contests/uploads/prizeimages
        OAuth Scopes: gamification
        Permissions (ALL): gamification:contestPrizeImage:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/contests/uploads/prizeimages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Get a Contest by Id

        GET /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_gamification_contest(
        self,
        *,
        contest_id: str,
        body: _schemas.ContestsCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Update a Contest by Id

        PUT /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:edit, gamification:contest:editAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-contests--contestId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_gamification_contest(
        self,
        *,
        contest_id: str,
        body: _schemas.ContestsFinalizeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestsResponse:
        """Finalize a Contest by Id

        PATCH /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contestStatus:edit, gamification:contestStatus:editAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-gamification-contests--contestId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_gamification_contest(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Contest by Id

        DELETE /api/v2/gamification/contests/{contestId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:contest:delete, gamification:contest:deleteAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-gamification-contests--contestId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/gamification/contests/{contestId}',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest_agents_scores(
        self,
        *,
        contest_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentsPagedList:
        """Get Contest Scores (Admin)

        GET /api/v2/gamification/contests/{contestId}/agents/scores
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:viewAll
        Query params: pageNumber, pageSize, workday, returnsView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores',
            path_params={'contestId': contest_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest_agents_scores_me(
        self,
        *,
        contest_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentsPagedList:
        """Get Contest Scores for the requesting Agent/Supervisor

        GET /api/v2/gamification/contests/{contestId}/agents/scores/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ALL): gamification:contest:view
        Query params: pageNumber, pageSize, workday, returnsView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/me',
            path_params={'contestId': contest_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest_agents_scores_trends(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresGroupTrendList:
        """Get a Contest Score Trend (Average Trend)

        GET /api/v2/gamification/contests/{contestId}/agents/scores/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/trends',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest_agents_scores_trends_me(
        self,
        *,
        contest_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContestScoresAgentTrendList:
        """Get a Contest Score Trend for the requesting Agent

        GET /api/v2/gamification/contests/{contestId}/agents/scores/trends/me
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--agents-scores-trends-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/agents/scores/trends/me',
            path_params={'contestId': contest_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_contest_prizeimage(
        self,
        *,
        contest_id: str,
        prize_image_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PrizeImages:
        """Get a Contest Prize Image by Id

        GET /api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:contest:view, gamification:contest:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-contests--contestId--prizeimages--prizeImageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/contests/{contestId}/prizeimages/{prizeImageId}',
            path_params={'contestId': contest_id, 'prizeImageId': prize_image_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsSummary:
        """Get insights summary

        GET /api/v2/gamification/insights
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday, pageSize, pageNumber, sortKey, sortMetricId, sortOrder, userIds, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsDetails:
        """Get insights details for the current user

        GET /api/v2/gamification/insights/details
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/details',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_groups_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsTrend:
        """Get insights overall trend for the current user

        GET /api/v2/gamification/insights/groups/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/groups/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_groups_trends_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsTrend:
        """Get insights overall trend

        GET /api/v2/gamification/insights/groups/trends/all
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-groups-trends-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/groups/trends/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_managers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsAgents:
        """Query managers in a profile during a period of time

        GET /api/v2/gamification/insights/managers
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, startWorkday, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-managers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/managers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_members(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsAgents:
        """Query users in a profile during a period of time

        GET /api/v2/gamification/insights/members
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, startWorkday, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/members',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_rankings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsRankings:
        """Get insights rankings

        GET /api/v2/gamification/insights/rankings
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday, sortKey, sortMetricId, sectionSize, userIds, reportsTo
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-rankings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/rankings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserInsightsTrend:
        """Get insights user trend for the current user

        GET /api/v2/gamification/insights/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:view
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_user_details(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InsightsDetails:
        """Get insights details for the user

        GET /api/v2/gamification/insights/users/{userId}/details
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, primaryPeriodStartWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/users/{userId}/details',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_insights_user_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserInsightsTrend:
        """Get insights user trend for the user

        GET /api/v2/gamification/insights/users/{userId}/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:insights:viewAll
        Query params: filterType, filterId, granularity, comparativePeriodStartWorkday, comparativePeriodEndWorkday, primaryPeriodStartWorkday, primaryPeriodEndWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-insights-users--userId--trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/insights/users/{userId}/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_leaderboard(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Leaderboard:
        """Leaderboard of the requesting user's division or performance profile

        GET /api/v2/gamification/leaderboard
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view
        Query params: startWorkday, endWorkday, metricId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_leaderboard_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Leaderboard:
        """Leaderboard by filter type

        GET /api/v2/gamification/leaderboard/all
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, metricId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_leaderboard_all_bestpoints(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OverallBestPoints:
        """Best Points by division or performance profile

        GET /api/v2/gamification/leaderboard/all/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll
        Query params: filterType, filterId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-all-bestpoints
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/all/bestpoints',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_leaderboard_bestpoints(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OverallBestPoints:
        """Best Points of the requesting user's current performance profile or division

        GET /api/v2/gamification/leaderboard/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-leaderboard-bestpoints
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/leaderboard/bestpoints',
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_metricdefinitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricDefinitionsResponse:
        """All metric definitions

        GET /api/v2/gamification/metricdefinitions
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/metricdefinitions',
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_metricdefinition(
        self,
        *,
        metric_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricDefinition:
        """Metric definition by id

        GET /api/v2/gamification/metricdefinitions/{metricDefinitionId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-metricdefinitions--metricDefinitionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/metricdefinitions/{metricDefinitionId}',
            path_params={'metricDefinitionId': metric_definition_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profiles(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetProfilesResponse:
        """All performance profiles

        GET /api/v2/gamification/profiles
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles',
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profiles(
        self,
        *,
        body: _schemas.CreatePerformanceProfile | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Create a new custom performance profile

        POST /api/v2/gamification/profiles
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Query params: copyMetrics
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profiles_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile of the requesting user

        GET /api/v2/gamification/profiles/users/me
        OAuth Scopes: gamification, gamification:readonly
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/users/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profiles_users_me_query(
        self,
        *,
        body: _schemas.UserProfilesInDateRangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfilesInDateRange:
        """Query performance profiles in date range for the current user

        POST /api/v2/gamification/profiles/users/me/query
        OAuth Scopes: gamification, gamification:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users-me-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/users/me/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profiles_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile of a user

        GET /api/v2/gamification/profiles/users/{userId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profiles_user_query(
        self,
        *,
        user_id: str,
        body: _schemas.UserProfilesInDateRangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserProfilesInDateRange:
        """Query performance profiles in date range for a user

        POST /api/v2/gamification/profiles/users/{userId}/query
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:agentProfileMembership:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles-users--userId--query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/users/{userId}/query',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profile(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Performance profile by id

        GET /api/v2/gamification/profiles/{profileId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:viewAll, gamification:profile:view, gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_gamification_profile(
        self,
        *,
        profile_id: str,
        body: _schemas.PerformanceProfile | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Updates a performance profile

        PUT /api/v2/gamification/profiles/{profileId}
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/gamification/profiles/{profileId}',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_activate(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Activate a performance profile

        POST /api/v2/gamification/profiles/{profileId}/activate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--activate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/activate',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_deactivate(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformanceProfile:
        """Deactivate a performance profile

        POST /api/v2/gamification/profiles/{profileId}/deactivate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--deactivate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/deactivate',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profile_members(
        self,
        *,
        profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MemberListing:
        """Members of a given performance profile

        GET /api/v2/gamification/profiles/{profileId}/members
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/members',
            path_params={'profileId': profile_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_members(
        self,
        *,
        profile_id: str,
        body: _schemas.AssignUsers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assignment:
        """Assign members to a given performance profile

        POST /api/v2/gamification/profiles/{profileId}/members
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/members',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_members_validate(
        self,
        *,
        profile_id: str,
        body: _schemas.ValidateAssignUsers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignmentValidation:
        """Validate member assignment

        POST /api/v2/gamification/profiles/{profileId}/members/validate
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--members-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/members/validate',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profile_metrics(
        self,
        *,
        profile_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricResponse:
        """All gamified metrics for a given performance profile

        GET /api/v2/gamification/profiles/{profileId}/metrics
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: expand, workday, metricIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics',
            path_params={'profileId': profile_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_metrics(
        self,
        *,
        profile_id: str,
        body: _schemas.CreateMetric | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Creates a gamified metric with a given metric definition and metric objective under in a performance profile

        POST /api/v2/gamification/profiles/{profileId}/metrics
        OAuth Scopes: gamification
        Permissions (ALL): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--profileId--metrics
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{profileId}/metrics',
            path_params={'profileId': profile_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profile_metrics_objectivedetails(
        self,
        *,
        profile_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetMetricsResponse:
        """All metrics for a given performance profile with objective details such as order and maxPoints

        GET /api/v2/gamification/profiles/{profileId}/metrics/objectivedetails
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics-objectivedetails
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics/objectivedetails',
            path_params={'profileId': profile_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_profile_metric(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Performance profile gamified metric by id

        GET /api/v2/gamification/profiles/{profileId}/metrics/{metricId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:leaderboard:view, gamification:profile:view, gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-profiles--profileId--metrics--metricId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/profiles/{profileId}/metrics/{metricId}',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_gamification_profile_metric(
        self,
        *,
        profile_id: str,
        metric_id: str,
        body: _schemas.CreateMetric | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Updates a metric in performance profile

        PUT /api/v2/gamification/profiles/{profileId}/metrics/{metricId}
        OAuth Scopes: gamification
        Permissions (ALL): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-profiles--profileId--metrics--metricId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/gamification/profiles/{profileId}/metrics/{metricId}',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_gamification_profile_metric_link(
        self,
        *,
        source_profile_id: str,
        source_metric_id: str,
        body: _schemas.TargetPerformanceProfile | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Metric:
        """Creates a linked metric

        POST /api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-profiles--sourceProfileId--metrics--sourceMetricId--link
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/profiles/{sourceProfileId}/metrics/{sourceMetricId}/link',
            path_params={'sourceProfileId': source_profile_id, 'sourceMetricId': source_metric_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayMetricListing:
        """Workday performance metrics of the requesting user

        GET /api/v2/gamification/scorecards
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_attendance(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttendanceStatusListing:
        """Attendance status metrics of the requesting user

        GET /api/v2/gamification/scorecards/attendance
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: startWorkday, endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-attendance
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/attendance',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_bestpoints(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserBestPoints:
        """Best points of the requesting user

        GET /api/v2/gamification/scorecards/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-bestpoints
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/bestpoints',
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_points_alltime(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AllTimePoints:
        """All-time points of the requesting user

        GET /api/v2/gamification/scorecards/points/alltime
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-alltime
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/alltime',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_points_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAveragePoints:
        """Average points of the requesting user's division or performance profile

        GET /api/v2/gamification/scorecards/points/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-average
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_points_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayPointsTrend:
        """Points trends of the requesting user

        GET /api/v2/gamification/scorecards/points/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: startWorkday, endWorkday, dayOfWeek
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-points-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/points/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_profile_metric_users_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of a division or a performance profile

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users-values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_profile_metric_user_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of a user

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--users--userId--values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/users/{userId}/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id, 'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_profile_metric_values_trends(
        self,
        *,
        profile_id: str,
        metric_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MetricValueTrendAverage:
        """Average performance values trends by metric of the requesting user

        GET /api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: filterType, startWorkday, endWorkday, referenceWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-profiles--profileId--metrics--metricId--values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/profiles/{profileId}/metrics/{metricId}/values/trends',
            path_params={'profileId': profile_id, 'metricId': metric_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_users_points_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAveragePoints:
        """Workday average points by target group

        GET /api/v2/gamification/scorecards/users/points/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, workday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-points-average
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/points/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_users_values_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAverageValues:
        """Workday average values by target group

        GET /api/v2/gamification/scorecards/users/values/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, workday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-average
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/values/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_users_values_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trend by target group

        GET /api/v2/gamification/scorecards/users/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: filterType, filterId, startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users-values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/values/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayMetricListing:
        """Workday performance metrics for a user

        GET /api/v2/gamification/scorecards/users/{userId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: workday, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user_attendance(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttendanceStatusListing:
        """Attendance status metrics for a user

        GET /api/v2/gamification/scorecards/users/{userId}/attendance
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--attendance
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/attendance',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user_bestpoints(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserBestPoints:
        """Best points of a user

        GET /api/v2/gamification/scorecards/users/{userId}/bestpoints
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--bestpoints
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/bestpoints',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user_points_alltime(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AllTimePoints:
        """All-time points for a user

        GET /api/v2/gamification/scorecards/users/{userId}/points/alltime
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: endWorkday
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-alltime
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/points/alltime',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user_points_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayPointsTrend:
        """Points trend for a user

        GET /api/v2/gamification/scorecards/users/{userId}/points/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, dayOfWeek
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--points-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/points/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_user_values_trends(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trends of a user

        GET /api/v2/gamification/scorecards/users/{userId}/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:viewAll
        Query params: startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-users--userId--values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/users/{userId}/values/trends',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_values_average(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SingleWorkdayAverageValues:
        """Average values of the requesting user's division or performance profile

        GET /api/v2/gamification/scorecards/values/average
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: workday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-average
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/values/average',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_scorecards_values_trends(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkdayValuesTrend:
        """Values trends of the requesting user or group

        GET /api/v2/gamification/scorecards/values/trends
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:scorecard:view
        Query params: filterType, referenceWorkday, startWorkday, endWorkday, timeZone
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-scorecards-values-trends
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/scorecards/values/trends',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_status(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GamificationStatus:
        """Gamification activation status

        GET /api/v2/gamification/status
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:update, gamification:profile:view, gamification:scorecard:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/status',
            headers=headers,
            timeout=timeout,
        )

    async def put_gamification_status(
        self,
        *,
        body: _schemas.GamificationStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GamificationStatus:
        """Update gamification activation status

        PUT /api/v2/gamification/status
        OAuth Scopes: gamification
        Permissions (ANY): gamification:profile:update
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-gamification-status
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/gamification/status',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_templates(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetTemplatesResponse:
        """All objective templates

        GET /api/v2/gamification/templates
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/templates',
            headers=headers,
            timeout=timeout,
        )

    async def get_gamification_template(
        self,
        *,
        template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ObjectiveTemplate:
        """Objective template by id

        GET /api/v2/gamification/templates/{templateId}
        OAuth Scopes: gamification, gamification:readonly
        Permissions (ANY): gamification:profile:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gamification-templates--templateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gamification/templates/{templateId}',
            path_params={'templateId': template_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['GamificationApi', 'AsyncGamificationApi']
