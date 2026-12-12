/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Users Rules (users-rules)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface UsersRules_getUsersRulesParams {
  query: {
    /** Page number */
    pageNumber?: number;
    /** Number of results per page */
    pageSize?: number;
    /** The types of the rule */
    types: ("Learning" | "ActivityPlan")[];
    /** Fields to expand in response */
    expand?: "criteria"[];
    /** Whether to list enabled or disabled rules */
    enabled?: boolean;
    /** a search term for finding a rule by name */
    searchTerm?: string;
    /** sort rules by name, ascending, descending */
    sortOrder?: "ascending" | "descending";
  };
}

export interface UsersRules_postUsersRulesParams {
  /** usersRulesCreateRuleRequest */
  body: Schemas.UsersRulesCreateRuleRequest;
}

export interface UsersRules_postUsersRulesQueryParams {
  /** usersRulesQueryRuleRequest */
  body: Schemas.UsersRulesQueryRuleRequest;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Number of results per page */
    pageSize?: number;
  };
}

export interface UsersRules_getUsersRulesSettingParams {
  /** The type of the rule */
  ruleType: "Learning" | "ActivityPlan";
}

export interface UsersRules_getUsersRuleParams {
  /** The ID of the rule to retrieve */
  ruleId: string;
}

export interface UsersRules_patchUsersRuleParams {
  /** The ID of the rule to update */
  ruleId: string;
  /** updateRuleRequest */
  body: Schemas.UsersRulesUpdateRuleRequest;
}

export interface UsersRules_deleteUsersRuleParams {
  /** The id of the rule */
  ruleId: string;
}

export interface UsersRules_getUsersRuleDependentsParams {
  /** The ID of the rule for which to retrieve dependents */
  ruleId: string;
  query?: {
    /** Number of results per page */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order for dependents (by last run date, then created date) */
    sortOrder?: "ascending" | "descending";
  };
}

export interface UsersRules_getUsersRuleDependentTypeIdParams {
  /** The ID of the rule for which to retrieve dependents */
  ruleId: string;
  /** The type of the dependent */
  ruleType: "learning" | "activityplan";
  /** The type ID of the dependent */
  typeId: string;
}

/**
 * Users Rules API (9 operations).
 * Create and manage users rules and their dependents
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class UsersRulesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of users rules
   *
   * `GET /api/v2/users/rules`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:rules:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules
   */
  async getUsersRules(params: UsersRules_getUsersRulesParams, options?: RequestOptions): Promise<Schemas.UsersRulesRuleList> {
    return this.http.request<Schemas.UsersRulesRuleList>({
      ...options,
      method: "GET",
      path: "/api/v2/users/rules",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { types: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new rule
   *
   * This will create a new rule with the specified fields.
   *
   * `POST /api/v2/users/rules`
   * OAuth Scopes: users-rules
   * Permissions (ANY): users:rules:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules
   */
  async postUsersRules(params: UsersRules_postUsersRulesParams, options?: RequestOptions): Promise<Schemas.UsersRulesRule> {
    return this.http.request<Schemas.UsersRulesRule>({
      ...options,
      method: "POST",
      path: "/api/v2/users/rules",
      body: params.body,
    });
  }

  /**
   * Query the result of a users rule
   *
   * This will query the result of a rule.
   *
   * `POST /api/v2/users/rules/query`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:ruleUsers:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules-query
   */
  async postUsersRulesQuery(params: UsersRules_postUsersRulesQueryParams, options?: RequestOptions): Promise<Schemas.UsersRulesQueryResponse> {
    return this.http.request<Schemas.UsersRulesQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/rules/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the settings for a specific users rule type
   *
   * `GET /api/v2/users/rules/settings/{ruleType}`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:rules:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules-settings--ruleType-
   */
  async getUsersRulesSetting(params: UsersRules_getUsersRulesSettingParams, options?: RequestOptions): Promise<Schemas.UsersRulesRuleSettings> {
    return this.http.request<Schemas.UsersRulesRuleSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/users/rules/settings/{ruleType}",
      pathParams: { ruleType: params.ruleType },
    });
  }

  /**
   * Get a users rule
   *
   * `GET /api/v2/users/rules/{ruleId}`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:rules:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId-
   */
  async getUsersRule(params: UsersRules_getUsersRuleParams, options?: RequestOptions): Promise<Schemas.UsersRulesRule> {
    return this.http.request<Schemas.UsersRulesRule>({
      ...options,
      method: "GET",
      path: "/api/v2/users/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

  /**
   * Update an existing users rule
   *
   * This will update an existing users rule with the specified fields.
   *
   * `PATCH /api/v2/users/rules/{ruleId}`
   * OAuth Scopes: users-rules
   * Permissions (ANY): users:rules:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-rules--ruleId-
   */
  async patchUsersRule(params: UsersRules_patchUsersRuleParams, options?: RequestOptions): Promise<Schemas.UsersRulesRule> {
    return this.http.request<Schemas.UsersRulesRule>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete an existing users rule
   *
   * `DELETE /api/v2/users/rules/{ruleId}`
   * OAuth Scopes: users-rules
   * Permissions (ANY): users:rules:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-rules--ruleId-
   */
  async deleteUsersRule(params: UsersRules_deleteUsersRuleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/rules/{ruleId}",
      pathParams: { ruleId: params.ruleId },
    });
  }

  /**
   * Get dependents for a users rule
   *
   * `GET /api/v2/users/rules/{ruleId}/dependents`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:ruleDependents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents
   */
  async getUsersRuleDependents(params: UsersRules_getUsersRuleDependentsParams, options?: RequestOptions): Promise<Schemas.UsersRulesDependentList> {
    return this.http.request<Schemas.UsersRulesDependentList>({
      ...options,
      method: "GET",
      path: "/api/v2/users/rules/{ruleId}/dependents",
      pathParams: { ruleId: params.ruleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get dependent of a users rule
   *
   * `GET /api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}`
   * OAuth Scopes: users-rules, users-rules:readonly
   * Permissions (ANY): users:ruleDependents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents--ruleType---typeId-
   */
  async getUsersRuleDependentTypeId(params: UsersRules_getUsersRuleDependentTypeIdParams, options?: RequestOptions): Promise<Schemas.UsersRulesDependent> {
    return this.http.request<Schemas.UsersRulesDependent>({
      ...options,
      method: "GET",
      path: "/api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}",
      pathParams: { ruleId: params.ruleId, ruleType: params.ruleType, typeId: params.typeId },
    });
  }

}
