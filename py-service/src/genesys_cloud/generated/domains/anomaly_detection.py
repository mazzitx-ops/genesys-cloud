"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Anomaly Detection (anomaly-detection) — 12 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AnomalyDetectionApi:
    """Synchronous Anomaly Detection API (12 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_signals_anomalydetection_queue_anomalies_exports_jobs(
        self,
        *,
        body: _schemas.AnomalyFilterRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyExportJob:
        """Create a queue anomaly export job

        POST /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyExportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_queue_anomalies_exports_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyExportJob:
        """Get status of the queue anomaly export job

        GET /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyExportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_signals_anomalydetection_queue_anomalies_query(
        self,
        *,
        body: _schemas.AnomalyQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyQueryListing:
        """Query for queue anomalies

        POST /api/v2/signals/anomalydetection/queue/anomalies/query
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_signals_anomalydetection_queue_anomalies_summary(
        self,
        *,
        body: _schemas.AnomalySummaryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalySummaryResponse:
        """Get summary of queue anomalies

        POST /api/v2/signals/anomalydetection/queue/anomalies/summary
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalySummary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-summary
        """
        return self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/summary',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_queue_anomaly(
        self,
        *,
        anomaly_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyResponse:
        """Get a queue anomaly by ID

        GET /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomaly:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}',
            path_params={'anomalyId': anomaly_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_signals_anomalydetection_queue_anomaly(
        self,
        *,
        anomaly_id: str,
        body: _schemas.QueueAnomalyUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyResponse:
        """Update a queue anomaly by ID

        PATCH /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}
        OAuth Scopes: signals
        Permissions (ANY): signals:queueAnomaly:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}',
            path_params={'anomalyId': anomaly_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_queues_available(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionAvailableQueueListing:
        """Get queues available for anomaly detection monitoring

        GET /api/v2/signals/anomalydetection/queues/available
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionAvailableQueues:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-available
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/available',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_queues_monitored(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionMonitoredQueueListing:
        """Get the list of queues currently enabled for anomaly detection monitoring

        GET /api/v2/signals/anomalydetection/queues/monitored
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionMonitoredQueues:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-monitored
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/monitored',
            headers=headers,
            timeout=timeout,
        )

    def patch_signals_anomalydetection_queues_monitored(
        self,
        *,
        body: _schemas.AnomalyDetectionMonitoredQueuesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionMonitoredQueueListing:
        """Add or remove queues from anomaly detection monitoring

        PATCH /api/v2/signals/anomalydetection/queues/monitored
        OAuth Scopes: signals
        Permissions (ANY): signals:anomalyDetectionMonitoredQueues:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queues-monitored
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/signals/anomalydetection/queues/monitored',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_queue_analysis(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionQueueAnalysisResponse:
        """Get forecasted bounds and analysis for the specified queue

        GET /api/v2/signals/anomalydetection/queues/{queueId}/analysis
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnalysis:view
        Query params: metrics, mediaTypes, startTime, endTime
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues--queueId--analysis
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/{queueId}/analysis',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'metrics': 'multi', 'mediaTypes': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_signals_anomalydetection_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionSettingsResponse:
        """Get organization specific anomaly settings

        GET /api/v2/signals/anomalydetection/settings
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_signals_anomalydetection_settings(
        self,
        *,
        body: _schemas.AnomalyDetectionSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionSettingsResponse:
        """Update organization specific anomaly settings

        PUT /api/v2/signals/anomalydetection/settings
        OAuth Scopes: signals
        Permissions (ANY): signals:anomalyDetectionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-signals-anomalydetection-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/signals/anomalydetection/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncAnomalyDetectionApi:
    """Asynchronous Anomaly Detection API (12 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_signals_anomalydetection_queue_anomalies_exports_jobs(
        self,
        *,
        body: _schemas.AnomalyFilterRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyExportJob:
        """Create a queue anomaly export job

        POST /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyExportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_queue_anomalies_exports_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyExportJob:
        """Get status of the queue anomaly export job

        GET /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyExportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_signals_anomalydetection_queue_anomalies_query(
        self,
        *,
        body: _schemas.AnomalyQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyQueryListing:
        """Query for queue anomalies

        POST /api/v2/signals/anomalydetection/queue/anomalies/query
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalyQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_signals_anomalydetection_queue_anomalies_summary(
        self,
        *,
        body: _schemas.AnomalySummaryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalySummaryResponse:
        """Get summary of queue anomalies

        POST /api/v2/signals/anomalydetection/queue/anomalies/summary
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomalySummary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-summary
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/signals/anomalydetection/queue/anomalies/summary',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_queue_anomaly(
        self,
        *,
        anomaly_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyResponse:
        """Get a queue anomaly by ID

        GET /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnomaly:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}',
            path_params={'anomalyId': anomaly_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_signals_anomalydetection_queue_anomaly(
        self,
        *,
        anomaly_id: str,
        body: _schemas.QueueAnomalyUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueAnomalyResponse:
        """Update a queue anomaly by ID

        PATCH /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}
        OAuth Scopes: signals
        Permissions (ANY): signals:queueAnomaly:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}',
            path_params={'anomalyId': anomaly_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_queues_available(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionAvailableQueueListing:
        """Get queues available for anomaly detection monitoring

        GET /api/v2/signals/anomalydetection/queues/available
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionAvailableQueues:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-available
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/available',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_queues_monitored(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionMonitoredQueueListing:
        """Get the list of queues currently enabled for anomaly detection monitoring

        GET /api/v2/signals/anomalydetection/queues/monitored
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionMonitoredQueues:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-monitored
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/monitored',
            headers=headers,
            timeout=timeout,
        )

    async def patch_signals_anomalydetection_queues_monitored(
        self,
        *,
        body: _schemas.AnomalyDetectionMonitoredQueuesUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionMonitoredQueueListing:
        """Add or remove queues from anomaly detection monitoring

        PATCH /api/v2/signals/anomalydetection/queues/monitored
        OAuth Scopes: signals
        Permissions (ANY): signals:anomalyDetectionMonitoredQueues:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queues-monitored
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/signals/anomalydetection/queues/monitored',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_queue_analysis(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionQueueAnalysisResponse:
        """Get forecasted bounds and analysis for the specified queue

        GET /api/v2/signals/anomalydetection/queues/{queueId}/analysis
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:queueAnalysis:view
        Query params: metrics, mediaTypes, startTime, endTime
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues--queueId--analysis
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/queues/{queueId}/analysis',
            path_params={'queueId': queue_id},
            query=query,
            query_collection_formats={'metrics': 'multi', 'mediaTypes': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_signals_anomalydetection_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionSettingsResponse:
        """Get organization specific anomaly settings

        GET /api/v2/signals/anomalydetection/settings
        OAuth Scopes: signals, signals:readonly
        Permissions (ANY): signals:anomalyDetectionSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/signals/anomalydetection/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_signals_anomalydetection_settings(
        self,
        *,
        body: _schemas.AnomalyDetectionSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnomalyDetectionSettingsResponse:
        """Update organization specific anomaly settings

        PUT /api/v2/signals/anomalydetection/settings
        OAuth Scopes: signals
        Permissions (ANY): signals:anomalyDetectionSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-signals-anomalydetection-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/signals/anomalydetection/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AnomalyDetectionApi', 'AsyncAnomalyDetectionApi']
