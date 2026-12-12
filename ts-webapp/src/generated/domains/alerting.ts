/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Alerting (alerting)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Alerting_patchAlertingAlertsAllParams {
  body?: Schemas.CommonAllAlertUpdateRequest;
}

export interface Alerting_patchAlertingAlertsBulkParams {
  body: Schemas.CommonAlertBulkUpdateRequest;
}

export interface Alerting_postAlertingAlertsQueryParams {
  body?: Schemas.GetAlertQuery;
}

export interface Alerting_getAlertingAlertParams {
  /** Alert ID */
  alertId: string;
}

export interface Alerting_putAlertingAlertParams {
  /** Alert ID */
  alertId: string;
  body?: Schemas.AlertingUnreadStatus;
}

export interface Alerting_patchAlertingAlertParams {
  /** Alert ID */
  alertId: string;
  body?: Schemas.AlertRequest;
}

export interface Alerting_deleteAlertingAlertParams {
  /** Alert ID */
  alertId: string;
}

export interface Alerting_postAlertingRulesParams {
  /** rule to be created */
  body: Schemas.CommonRule;
}

export interface Alerting_patchAlertingRulesBulkParams {
  body: Schemas.CommonRuleBulkUpdateNotificationsRequest;
}

export interface Alerting_postAlertingRulesBulkRemoveParams {
  body: Schemas.CommonRuleBulkDeleteRequest;
}

export interface Alerting_postAlertingRulesQueryParams {
  body?: Schemas.GetRulesQuery;
}

export interface Alerting_getAlertingRuleParams {
  /** Rule Id */
  ruleId: string;
}

export interface Alerting_putAlertingRuleParams {
  /** Rule Id */
  ruleId: string;
  /** rule to be updated */
  body: Schemas.ModifiableRuleProperties;
}

export interface Alerting_deleteAlertingRuleParams {
  /** Rule Id */
  ruleId: string;
}

/**
 * Alerting API (15 operations).
 * Rules and alerts
 * @see https://developer.genesys.cloud/notificationsalerts/alerting/alerting-apis
 */
export class AlertingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Updates all alerts
   *
   * `PATCH /api/v2/alerting/alerts/all`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-all
   */
  async patchAlertingAlertsAll(params: Alerting_patchAlertingAlertsAllParams = {}, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/alerting/alerts/all",
      body: params.body,
    });
  }

  /**
   * Delete all alerts for the user
   *
   * `DELETE /api/v2/alerting/alerts/all`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts-all
   */
  async deleteAlertingAlertsAll(options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/alerting/alerts/all",
    });
  }

  /**
   * Bulk alert updates
   *
   * `PATCH /api/v2/alerting/alerts/bulk`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-bulk
   */
  async patchAlertingAlertsBulk(params: Alerting_patchAlertingAlertsBulkParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/alerting/alerts/bulk",
      body: params.body,
    });
  }

  /**
   * Gets a paged list of alerts. The max page size is 50
   *
   * `POST /api/v2/alerting/alerts/query`
   * OAuth Scopes: alerting, alerting:readonly
   * Permissions (ALL): alerting:alert:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-alerts-query
   */
  async postAlertingAlertsQuery(params: Alerting_postAlertingAlertsQueryParams = {}, options?: RequestOptions): Promise<Schemas.AlertListing> {
    return this.http.request<Schemas.AlertListing>({
      ...options,
      method: "POST",
      path: "/api/v2/alerting/alerts/query",
      body: params.body,
    });
  }

  /**
   * Get an alert
   *
   * `GET /api/v2/alerting/alerts/{alertId}`
   * OAuth Scopes: alerting, alerting:readonly
   * Permissions (ALL): alerting:alert:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-alerts--alertId-
   */
  async getAlertingAlert(params: Alerting_getAlertingAlertParams, options?: RequestOptions): Promise<Schemas.CommonAlert> {
    return this.http.request<Schemas.CommonAlert>({
      ...options,
      method: "GET",
      path: "/api/v2/alerting/alerts/{alertId}",
      pathParams: { alertId: params.alertId },
    });
  }

  /**
   * Update an alert read status
   *
   * `PUT /api/v2/alerting/alerts/{alertId}`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-alerts--alertId-
   */
  async putAlertingAlert(params: Alerting_putAlertingAlertParams, options?: RequestOptions): Promise<Schemas.AlertingUnreadStatus> {
    return this.http.request<Schemas.AlertingUnreadStatus>({
      ...options,
      method: "PUT",
      path: "/api/v2/alerting/alerts/{alertId}",
      pathParams: { alertId: params.alertId },
      body: params.body,
    });
  }

  /**
   * Allows an entity to mute/snooze an alert, update the unread status of the alert, or close an alert.
   *
   * Snoozing an alert temporarily stop it from resending notifications to individualsas well as other services within Genesys Cloud for a given period.  Muting an alert will only block the notifications to individuals. Closing an alert will mark it as closed.
   *
   * `PATCH /api/v2/alerting/alerts/{alertId}`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts--alertId-
   */
  async patchAlertingAlert(params: Alerting_patchAlertingAlertParams, options?: RequestOptions): Promise<Schemas.CommonAlert> {
    return this.http.request<Schemas.CommonAlert>({
      ...options,
      method: "PATCH",
      path: "/api/v2/alerting/alerts/{alertId}",
      pathParams: { alertId: params.alertId },
      body: params.body,
    });
  }

  /**
   * Delete an alert
   *
   * `DELETE /api/v2/alerting/alerts/{alertId}`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:alert:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts--alertId-
   */
  async deleteAlertingAlert(params: Alerting_deleteAlertingAlertParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/alerting/alerts/{alertId}",
      pathParams: { alertId: params.alertId },
    });
  }

  /**
   * Create a Rule.
   *
   * `POST /api/v2/alerting/rules`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:rule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules
   */
  async postAlertingRules(params: Alerting_postAlertingRulesParams, options?: RequestOptions): Promise<Schemas.CommonRule> {
    return this.http.request<Schemas.CommonRule>({
      ...options,
      method: "POST",
      path: "/api/v2/alerting/rules",
      body: params.body,
    });
  }

  /**
   * Bulk update of notification lists
   *
   * `PATCH /api/v2/alerting/rules/bulk`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:rule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-rules-bulk
   */
  async patchAlertingRulesBulk(params: Alerting_patchAlertingRulesBulkParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/alerting/rules/bulk",
      body: params.body,
    });
  }

  /**
   * Bulk remove rules
   *
   * `POST /api/v2/alerting/rules/bulk/remove`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:rule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-bulk-remove
   */
  async postAlertingRulesBulkRemove(params: Alerting_postAlertingRulesBulkRemoveParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/alerting/rules/bulk/remove",
      body: params.body,
    });
  }

  /**
   * Get a paged list of rules.  The max size of the page is 50 items.
   *
   * `POST /api/v2/alerting/rules/query`
   * OAuth Scopes: alerting, alerting:readonly
   * Permissions (ALL): alerting:rule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-query
   */
  async postAlertingRulesQuery(params: Alerting_postAlertingRulesQueryParams = {}, options?: RequestOptions): Promise<Schemas.CommonRuleContainer> {
    return this.http.request<Schemas.CommonRuleContainer>({
      ...options,
      method: "POST",
      path: "/api/v2/alerting/rules/query",
      body: params.body,
    });
  }

  /**
   * Get a rule.
   *
   * `GET /api/v2/alerting/rules/{ruleId}`
   * OAuth Scopes: alerting, alerting:readonly
   * Permissions (ALL): alerting:rule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-rules--ruleId-
   */
  async getAlertingRule(params: Alerting_getAlertingRuleParams, options?: RequestOptions): Promise<Schemas.CommonRule> {
    return this.http.request<Schemas.CommonRule>({
      ...options,
      method: "GET",
      path: "/api/v2/alerting/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

  /**
   * Update a rule
   *
   * `PUT /api/v2/alerting/rules/{ruleId}`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:rule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-rules--ruleId-
   */
  async putAlertingRule(params: Alerting_putAlertingRuleParams, options?: RequestOptions): Promise<Schemas.CommonRule> {
    return this.http.request<Schemas.CommonRule>({
      ...options,
      method: "PUT",
      path: "/api/v2/alerting/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete a rule.
   *
   * `DELETE /api/v2/alerting/rules/{ruleId}`
   * OAuth Scopes: alerting
   * Permissions (ALL): alerting:rule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-rules--ruleId-
   */
  async deleteAlertingRule(params: Alerting_deleteAlertingRuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/alerting/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

}
