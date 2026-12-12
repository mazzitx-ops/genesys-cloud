/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Process Automation (process-automation)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface ProcessAutomation_getProcessautomationScheduledtriggersParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Boolean indicating desired enabled state of scheduled triggers */
    enabled?: boolean;
  };
}

export interface ProcessAutomation_postProcessautomationScheduledtriggersParams {
  /** Input used to create a Scheduled Trigger */
  body: Schemas.CreateScheduledTriggerRequest;
}

export interface ProcessAutomation_getProcessautomationScheduledtriggerParams {
  /** scheduledTriggerId */
  scheduledTriggerId: string;
}

export interface ProcessAutomation_putProcessautomationScheduledtriggerParams {
  /** scheduledTriggerId */
  scheduledTriggerId: string;
  /** Input to update Scheduled Trigger. */
  body: Schemas.UpdateScheduledTriggerRequest;
}

export interface ProcessAutomation_deleteProcessautomationScheduledtriggerParams {
  /** scheduledTriggerId */
  scheduledTriggerId: string;
}

export interface ProcessAutomation_getProcessautomationTriggersParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Topic name(s). Separated by commas */
    topicName?: string;
    /** Boolean indicating desired enabled state of triggers */
    enabled?: boolean;
    /** Boolean to filter based on delayBySeconds being set in triggers. Default returns all, true returns only those with delayBySeconds set, false returns those without delayBySeconds set. */
    hasDelayBy?: boolean;
  };
}

export interface ProcessAutomation_postProcessautomationTriggersParams {
  /** Input used to create a Trigger. */
  body: Schemas.CreateTriggerRequest;
}

export interface ProcessAutomation_getProcessautomationTriggersTopicsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface ProcessAutomation_postProcessautomationTriggersTopicTestParams {
  /** topicName */
  topicName: string;
  /** eventBody */
  body?: string;
}

export interface ProcessAutomation_getProcessautomationTriggerParams {
  /** triggerId */
  triggerId: string;
}

export interface ProcessAutomation_putProcessautomationTriggerParams {
  /** triggerId */
  triggerId: string;
  /** Input to update Trigger. (topicName cannot be updated, a new trigger must be created to use a new topicName) */
  body: Schemas.UpdateTriggerRequest;
}

export interface ProcessAutomation_deleteProcessautomationTriggerParams {
  /** triggerId */
  triggerId: string;
}

export interface ProcessAutomation_postProcessautomationTriggerTestParams {
  /** triggerId */
  triggerId: string;
  /** eventBody */
  body?: string;
}

/**
 * Process Automation API (13 operations).
 * Work items, flows, triggers
 */
export class ProcessAutomationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Retrieves all scheduled triggers, optionally filtered by query parameters.
   *
   * `GET /api/v2/processautomation/scheduledtriggers`
   * OAuth Scopes: process-automation, process-automation:readonly
   * Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers
   */
  async getProcessautomationScheduledtriggers(params: ProcessAutomation_getProcessautomationScheduledtriggersParams = {}, options?: RequestOptions): Promise<Schemas.ScheduledTriggerEntityListing> {
    return this.http.request<Schemas.ScheduledTriggerEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/processautomation/scheduledtriggers",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a scheduled Trigger
   *
   * `POST /api/v2/processautomation/scheduledtriggers`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-scheduledtriggers
   */
  async postProcessautomationScheduledtriggers(params: ProcessAutomation_postProcessautomationScheduledtriggersParams, options?: RequestOptions): Promise<Schemas.ScheduledTrigger> {
    return this.http.request<Schemas.ScheduledTrigger>({
      ...options,
      method: "POST",
      path: "/api/v2/processautomation/scheduledtriggers",
      body: params.body,
    });
  }

  /**
   * Retrieve a single Scheduled Trigger matching id
   *
   * `GET /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}`
   * OAuth Scopes: process-automation, process-automation:readonly
   * Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
   */
  async getProcessautomationScheduledtrigger(params: ProcessAutomation_getProcessautomationScheduledtriggerParams, options?: RequestOptions): Promise<Schemas.ScheduledTrigger> {
    return this.http.request<Schemas.ScheduledTrigger>({
      ...options,
      method: "GET",
      path: "/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}",
      pathParams: { scheduledTriggerId: params.scheduledTriggerId },
    });
  }

  /**
   * Update a Scheduled Trigger
   *
   * `PUT /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
   */
  async putProcessautomationScheduledtrigger(params: ProcessAutomation_putProcessautomationScheduledtriggerParams, options?: RequestOptions): Promise<Schemas.ScheduledTrigger> {
    return this.http.request<Schemas.ScheduledTrigger>({
      ...options,
      method: "PUT",
      path: "/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}",
      pathParams: { scheduledTriggerId: params.scheduledTriggerId },
      body: params.body,
    });
  }

  /**
   * Delete a Scheduled Trigger
   *
   * `DELETE /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
   */
  async deleteProcessautomationScheduledtrigger(params: ProcessAutomation_deleteProcessautomationScheduledtriggerParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}",
      pathParams: { scheduledTriggerId: params.scheduledTriggerId },
    });
  }

  /**
   * Retrieves all triggers, optionally filtered by query parameters.
   *
   * `GET /api/v2/processautomation/triggers`
   * OAuth Scopes: process-automation, process-automation:readonly
   * Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers
   */
  async getProcessautomationTriggers(params: ProcessAutomation_getProcessautomationTriggersParams = {}, options?: RequestOptions): Promise<Schemas.TriggerEntityListing> {
    return this.http.request<Schemas.TriggerEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/processautomation/triggers",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Trigger
   *
   * `POST /api/v2/processautomation/triggers`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers
   */
  async postProcessautomationTriggers(params: ProcessAutomation_postProcessautomationTriggersParams, options?: RequestOptions): Promise<Schemas.Trigger> {
    return this.http.request<Schemas.Trigger>({
      ...options,
      method: "POST",
      path: "/api/v2/processautomation/triggers",
      body: params.body,
    });
  }

  /**
   * Get topics available for organization
   *
   * `GET /api/v2/processautomation/triggers/topics`
   * OAuth Scopes: process-automation, process-automation:readonly
   * Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers-topics
   */
  async getProcessautomationTriggersTopics(params: ProcessAutomation_getProcessautomationTriggersTopicsParams = {}, options?: RequestOptions): Promise<Schemas.TopicCursorEntityListing> {
    return this.http.request<Schemas.TopicCursorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/processautomation/triggers/topics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Test the matching of all organization Triggers on given topic using provided event body
   *
   * `POST /api/v2/processautomation/triggers/topics/{topicName}/test`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:test
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers-topics--topicName--test
   */
  async postProcessautomationTriggersTopicTest(params: ProcessAutomation_postProcessautomationTriggersTopicTestParams, options?: RequestOptions): Promise<Schemas.TestModeEventResults> {
    return this.http.request<Schemas.TestModeEventResults>({
      ...options,
      method: "POST",
      path: "/api/v2/processautomation/triggers/topics/{topicName}/test",
      pathParams: { topicName: params.topicName },
      body: params.body,
    });
  }

  /**
   * Retrieve a single Trigger matching id
   *
   * `GET /api/v2/processautomation/triggers/{triggerId}`
   * OAuth Scopes: process-automation, process-automation:readonly
   * Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers--triggerId-
   */
  async getProcessautomationTrigger(params: ProcessAutomation_getProcessautomationTriggerParams, options?: RequestOptions): Promise<Schemas.Trigger> {
    return this.http.request<Schemas.Trigger>({
      ...options,
      method: "GET",
      path: "/api/v2/processautomation/triggers/{triggerId}",
      pathParams: { triggerId: params.triggerId },
    });
  }

  /**
   * Update a Trigger
   *
   * `PUT /api/v2/processautomation/triggers/{triggerId}`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-triggers--triggerId-
   */
  async putProcessautomationTrigger(params: ProcessAutomation_putProcessautomationTriggerParams, options?: RequestOptions): Promise<Schemas.Trigger> {
    return this.http.request<Schemas.Trigger>({
      ...options,
      method: "PUT",
      path: "/api/v2/processautomation/triggers/{triggerId}",
      pathParams: { triggerId: params.triggerId },
      body: params.body,
    });
  }

  /**
   * Delete a Trigger
   *
   * `DELETE /api/v2/processautomation/triggers/{triggerId}`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-triggers--triggerId-
   */
  async deleteProcessautomationTrigger(params: ProcessAutomation_deleteProcessautomationTriggerParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/processautomation/triggers/{triggerId}",
      pathParams: { triggerId: params.triggerId },
    });
  }

  /**
   * Test the matching of a Trigger based on provided event body
   *
   * `POST /api/v2/processautomation/triggers/{triggerId}/test`
   * OAuth Scopes: process-automation
   * Permissions (ANY): processautomation:trigger:test
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers--triggerId--test
   */
  async postProcessautomationTriggerTest(params: ProcessAutomation_postProcessautomationTriggerTestParams, options?: RequestOptions): Promise<Schemas.TestModeResults> {
    return this.http.request<Schemas.TestModeResults>({
      ...options,
      method: "POST",
      path: "/api/v2/processautomation/triggers/{triggerId}/test",
      pathParams: { triggerId: params.triggerId },
      body: params.body,
    });
  }

}
