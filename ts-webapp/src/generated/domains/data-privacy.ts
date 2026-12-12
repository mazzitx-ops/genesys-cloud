/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Data Privacy (data-privacy)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface DataPrivacy_postDataprivacyMaskingrulesParams {
  /** Details for creating masking rule resource */
  body: Schemas.MaskingRule;
}

export interface DataPrivacy_postDataprivacyMaskingrulesValidateParams {
  /** Text to be masked */
  body: Schemas.MaskingRuleValidateRequest;
}

export interface DataPrivacy_getDataprivacyMaskingruleParams {
  /** ruleId */
  ruleId: string;
}

export interface DataPrivacy_patchDataprivacyMaskingruleParams {
  /** ruleId */
  ruleId: string;
  body?: Schemas.MaskingRule;
}

export interface DataPrivacy_deleteDataprivacyMaskingruleParams {
  /** ruleId */
  ruleId: string;
}

/**
 * Data Privacy API (6 operations).
 * Data privacy masking rules
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class DataPrivacyApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Retrieve the list of masking rules.
   *
   * `GET /api/v2/dataprivacy/maskingrules`
   * OAuth Scopes: data-privacy, data-privacy:readonly
   * Permissions (ALL): dataprivacy:maskingrule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules
   */
  async getDataprivacyMaskingrules(options?: RequestOptions): Promise<Schemas.MaskingRuleListing> {
    return this.http.request<Schemas.MaskingRuleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/dataprivacy/maskingrules",
    });
  }

  /**
   * Create a new masking rule resource.
   *
   * `POST /api/v2/dataprivacy/maskingrules`
   * OAuth Scopes: data-privacy
   * Permissions (ALL): dataprivacy:maskingrule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules
   */
  async postDataprivacyMaskingrules(params: DataPrivacy_postDataprivacyMaskingrulesParams, options?: RequestOptions): Promise<Schemas.MaskingRule> {
    return this.http.request<Schemas.MaskingRule>({
      ...options,
      method: "POST",
      path: "/api/v2/dataprivacy/maskingrules",
      body: params.body,
    });
  }

  /**
   * Validate masking before creating.
   *
   * `POST /api/v2/dataprivacy/maskingrules/validate`
   * OAuth Scopes: data-privacy
   * Permissions (ALL): dataprivacy:maskingrule:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules-validate
   */
  async postDataprivacyMaskingrulesValidate(params: DataPrivacy_postDataprivacyMaskingrulesValidateParams, options?: RequestOptions): Promise<Schemas.MaskingRuleValidateResponse> {
    return this.http.request<Schemas.MaskingRuleValidateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/dataprivacy/maskingrules/validate",
      body: params.body,
    });
  }

  /**
   * Fetch details about a masking rule.
   *
   * `GET /api/v2/dataprivacy/maskingrules/{ruleId}`
   * OAuth Scopes: data-privacy, data-privacy:readonly
   * Permissions (ALL): dataprivacy:maskingrule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules--ruleId-
   */
  async getDataprivacyMaskingrule(params: DataPrivacy_getDataprivacyMaskingruleParams, options?: RequestOptions): Promise<Schemas.MaskingRule> {
    return this.http.request<Schemas.MaskingRule>({
      ...options,
      method: "GET",
      path: "/api/v2/dataprivacy/maskingrules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

  /**
   * Update information about a masking rule.
   *
   * `PATCH /api/v2/dataprivacy/maskingrules/{ruleId}`
   * OAuth Scopes: data-privacy
   * Permissions (ALL): dataprivacy:maskingrule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-dataprivacy-maskingrules--ruleId-
   */
  async patchDataprivacyMaskingrule(params: DataPrivacy_patchDataprivacyMaskingruleParams, options?: RequestOptions): Promise<Schemas.MaskingRule> {
    return this.http.request<Schemas.MaskingRule>({
      ...options,
      method: "PATCH",
      path: "/api/v2/dataprivacy/maskingrules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete a masking rule.
   *
   * `DELETE /api/v2/dataprivacy/maskingrules/{ruleId}`
   * OAuth Scopes: data-privacy
   * Permissions (ALL): dataprivacy:maskingrule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-dataprivacy-maskingrules--ruleId-
   */
  async deleteDataprivacyMaskingrule(params: DataPrivacy_deleteDataprivacyMaskingruleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/dataprivacy/maskingrules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

}
