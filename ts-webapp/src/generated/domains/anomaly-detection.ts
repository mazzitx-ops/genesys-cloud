/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Anomaly Detection (anomaly-detection)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesExportsJobsParams {
  /** body */
  body: Schemas.AnomalyFilterRequest;
}

export interface AnomalyDetection_getSignalsAnomalydetectionQueueAnomaliesExportsJobParams {
  /** The ID of the anomaly export job */
  jobId: string;
}

export interface AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesQueryParams {
  /** body */
  body: Schemas.AnomalyQueryRequest;
}

export interface AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesSummaryParams {
  /** body */
  body: Schemas.AnomalySummaryRequest;
}

export interface AnomalyDetection_getSignalsAnomalydetectionQueueAnomalyParams {
  /** The ID of the queue anomaly */
  anomalyId: string;
}

export interface AnomalyDetection_patchSignalsAnomalydetectionQueueAnomalyParams {
  /** The ID of the queue anomaly */
  anomalyId: string;
  /** body */
  body: Schemas.QueueAnomalyUpdateRequest;
}

export interface AnomalyDetection_getSignalsAnomalydetectionQueuesAvailableParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size. Max is 1000. */
    pageSize?: number;
  };
}

export interface AnomalyDetection_patchSignalsAnomalydetectionQueuesMonitoredParams {
  /** body */
  body: Schemas.AnomalyDetectionMonitoredQueuesUpdateRequest;
}

export interface AnomalyDetection_getSignalsAnomalydetectionQueueAnalysisParams {
  /** The ID of the queue for which to retrieve anomaly analysis */
  queueId: string;
  query?: {
    /** The metrics by which to filter the analysis. When not specified, returns all metrics */
    metrics?: ("nOffered" | "tTalkCompleteAverage" | "oAnsweredPercent" | "oAbandonPercent" | "oServiceLevel" | "tAnsweredMax" | "tAnsweredAverage" | "tAcwAverage" | "tHeldCompleteAverage" | "tHandleMax" | "tHandleAverage" | "nHandled" | "nTransferred")[];
    /** The media types by which to filter the analysis. When not specified, returns analysis for Email, Message, and Voice */
    mediaTypes?: ("Email" | "Message" | "Voice")[];
    /** The start of the time range for the analysis, in ISO-8601 format. If not specified, defaults to 48 hours before the most recent UTC midnight */
    startTime?: string;
    /** The end of the time range for the analysis, in ISO-8601 format. If not specified, defaults to 48 hours after the most recent UTC midnight */
    endTime?: string;
  };
}

export interface AnomalyDetection_putSignalsAnomalydetectionSettingsParams {
  /** body */
  body: Schemas.AnomalyDetectionSettingsRequest;
}

/**
 * Anomaly Detection API (12 operations).
 * Anomaly detection and monitoring
 */
export class AnomalyDetectionApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Create a queue anomaly export job
   *
   * `POST /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnomalyExportJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs
   */
  async postSignalsAnomalydetectionQueueAnomaliesExportsJobs(params: AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesExportsJobsParams, options?: RequestOptions): Promise<Schemas.QueueAnomalyExportJob> {
    return this.http.request<Schemas.QueueAnomalyExportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs",
      body: params.body,
    });
  }

  /**
   * Get status of the queue anomaly export job
   *
   * `GET /api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnomalyExportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies-exports-jobs--jobId-
   */
  async getSignalsAnomalydetectionQueueAnomaliesExportsJob(params: AnomalyDetection_getSignalsAnomalydetectionQueueAnomaliesExportsJobParams, options?: RequestOptions): Promise<Schemas.QueueAnomalyExportJob> {
    return this.http.request<Schemas.QueueAnomalyExportJob>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/exports/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query for queue anomalies
   *
   * `POST /api/v2/signals/anomalydetection/queue/anomalies/query`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnomalyQuery:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-query
   */
  async postSignalsAnomalydetectionQueueAnomaliesQuery(params: AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesQueryParams, options?: RequestOptions): Promise<Schemas.QueueAnomalyQueryListing> {
    return this.http.request<Schemas.QueueAnomalyQueryListing>({
      ...options,
      method: "POST",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/query",
      body: params.body,
    });
  }

  /**
   * Get summary of queue anomalies
   *
   * `POST /api/v2/signals/anomalydetection/queue/anomalies/summary`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnomalySummary:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-signals-anomalydetection-queue-anomalies-summary
   */
  async postSignalsAnomalydetectionQueueAnomaliesSummary(params: AnomalyDetection_postSignalsAnomalydetectionQueueAnomaliesSummaryParams, options?: RequestOptions): Promise<Schemas.AnomalySummaryResponse> {
    return this.http.request<Schemas.AnomalySummaryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/summary",
      body: params.body,
    });
  }

  /**
   * Get a queue anomaly by ID
   *
   * `GET /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnomaly:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
   */
  async getSignalsAnomalydetectionQueueAnomaly(params: AnomalyDetection_getSignalsAnomalydetectionQueueAnomalyParams, options?: RequestOptions): Promise<Schemas.QueueAnomalyResponse> {
    return this.http.request<Schemas.QueueAnomalyResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}",
      pathParams: { anomalyId: params.anomalyId },
    });
  }

  /**
   * Update a queue anomaly by ID
   *
   * `PATCH /api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}`
   * OAuth Scopes: signals
   * Permissions (ANY): signals:queueAnomaly:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queue-anomalies--anomalyId-
   */
  async patchSignalsAnomalydetectionQueueAnomaly(params: AnomalyDetection_patchSignalsAnomalydetectionQueueAnomalyParams, options?: RequestOptions): Promise<Schemas.QueueAnomalyResponse> {
    return this.http.request<Schemas.QueueAnomalyResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/signals/anomalydetection/queue/anomalies/{anomalyId}",
      pathParams: { anomalyId: params.anomalyId },
      body: params.body,
    });
  }

  /**
   * Get queues available for anomaly detection monitoring
   *
   * `GET /api/v2/signals/anomalydetection/queues/available`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:anomalyDetectionAvailableQueues:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-available
   */
  async getSignalsAnomalydetectionQueuesAvailable(params: AnomalyDetection_getSignalsAnomalydetectionQueuesAvailableParams = {}, options?: RequestOptions): Promise<Schemas.AnomalyDetectionAvailableQueueListing> {
    return this.http.request<Schemas.AnomalyDetectionAvailableQueueListing>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/queues/available",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the list of queues currently enabled for anomaly detection monitoring
   *
   * `GET /api/v2/signals/anomalydetection/queues/monitored`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:anomalyDetectionMonitoredQueues:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues-monitored
   */
  async getSignalsAnomalydetectionQueuesMonitored(options?: RequestOptions): Promise<Schemas.AnomalyDetectionMonitoredQueueListing> {
    return this.http.request<Schemas.AnomalyDetectionMonitoredQueueListing>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/queues/monitored",
    });
  }

  /**
   * Add or remove queues from anomaly detection monitoring
   *
   * `PATCH /api/v2/signals/anomalydetection/queues/monitored`
   * OAuth Scopes: signals
   * Permissions (ANY): signals:anomalyDetectionMonitoredQueues:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-signals-anomalydetection-queues-monitored
   */
  async patchSignalsAnomalydetectionQueuesMonitored(params: AnomalyDetection_patchSignalsAnomalydetectionQueuesMonitoredParams, options?: RequestOptions): Promise<Schemas.AnomalyDetectionMonitoredQueueListing> {
    return this.http.request<Schemas.AnomalyDetectionMonitoredQueueListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/signals/anomalydetection/queues/monitored",
      body: params.body,
    });
  }

  /**
   * Get forecasted bounds and analysis for the specified queue
   *
   * `GET /api/v2/signals/anomalydetection/queues/{queueId}/analysis`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:queueAnalysis:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-queues--queueId--analysis
   */
  async getSignalsAnomalydetectionQueueAnalysis(params: AnomalyDetection_getSignalsAnomalydetectionQueueAnalysisParams, options?: RequestOptions): Promise<Schemas.AnomalyDetectionQueueAnalysisResponse> {
    return this.http.request<Schemas.AnomalyDetectionQueueAnalysisResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/queues/{queueId}/analysis",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { metrics: "multi", mediaTypes: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get organization specific anomaly settings
   *
   * `GET /api/v2/signals/anomalydetection/settings`
   * OAuth Scopes: signals, signals:readonly
   * Permissions (ANY): signals:anomalyDetectionSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-signals-anomalydetection-settings
   */
  async getSignalsAnomalydetectionSettings(options?: RequestOptions): Promise<Schemas.AnomalyDetectionSettingsResponse> {
    return this.http.request<Schemas.AnomalyDetectionSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/signals/anomalydetection/settings",
    });
  }

  /**
   * Update organization specific anomaly settings
   *
   * `PUT /api/v2/signals/anomalydetection/settings`
   * OAuth Scopes: signals
   * Permissions (ANY): signals:anomalyDetectionSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-signals-anomalydetection-settings
   */
  async putSignalsAnomalydetectionSettings(params: AnomalyDetection_putSignalsAnomalydetectionSettingsParams, options?: RequestOptions): Promise<Schemas.AnomalyDetectionSettingsResponse> {
    return this.http.request<Schemas.AnomalyDetectionSettingsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/signals/anomalydetection/settings",
      body: params.body,
    });
  }

}
