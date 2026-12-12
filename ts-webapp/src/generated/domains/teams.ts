/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Teams (teams)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Teams_postAnalyticsTeamsActivityQueryParams {
  /** query */
  body: Schemas.TeamActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Teams_getTeamsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Return only teams whose names start with this value (case-insensitive matching) */
    name?: string;
    /** The cursor that points to the next item in the complete list of teams */
    after?: string;
    /** The cursor that points to the previous item in the complete list of teams */
    before?: string;
    /** Expand the division on each team */
    expand?: "entities.division";
  };
}

export interface Teams_postTeamsParams {
  /** Team */
  body: Schemas.Team;
}

export interface Teams_postTeamsSearchParams {
  /** Search request options */
  body: Schemas.TeamSearchRequest;
}

export interface Teams_getTeamParams {
  /** Team ID */
  teamId: string;
  query?: {
    /** Expand the division name */
    expand?: "entities.division";
  };
}

export interface Teams_patchTeamParams {
  /** Team ID */
  teamId: string;
  /** Team */
  body: Schemas.Team;
}

export interface Teams_deleteTeamParams {
  /** Team ID */
  teamId: string;
}

export interface Teams_getTeamMembersParams {
  /** Team ID */
  teamId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** The cursor that points to the previous item in the complete list of teams */
    before?: string;
    /** The cursor that points to the next item in the complete list of teams */
    after?: string;
    /** Expand the name on each user */
    expand?: "entities";
  };
}

export interface Teams_postTeamMembersParams {
  /** Team ID */
  teamId: string;
  /** TeamMembers */
  body: Schemas.TeamMembers;
}

export interface Teams_deleteTeamMembersParams {
  /** Team ID */
  teamId: string;
  query: {
    /** Comma separated list of member ids to remove */
    id: string;
  };
}

/**
 * Teams API (10 operations).
 * Teams, members
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class TeamsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for team activity observations
   *
   * `POST /api/v2/analytics/teams/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:teamObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-teams-activity-query
   */
  async postAnalyticsTeamsActivityQuery(params: Teams_postAnalyticsTeamsActivityQueryParams, options?: RequestOptions): Promise<Schemas.TeamActivityResponse> {
    return this.http.request<Schemas.TeamActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/teams/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get Team listing
   *
   * `GET /api/v2/teams`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams
   */
  async getTeams(params: Teams_getTeamsParams = {}, options?: RequestOptions): Promise<Schemas.TeamEntityListing> {
    return this.http.request<Schemas.TeamEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/teams",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a team
   *
   * `POST /api/v2/teams`
   * OAuth Scopes: groups
   * Permissions (ANY): groups:team:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams
   */
  async postTeams(params: Teams_postTeamsParams, options?: RequestOptions): Promise<Schemas.Team> {
    return this.http.request<Schemas.Team>({
      ...options,
      method: "POST",
      path: "/api/v2/teams",
      body: params.body,
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/teams/search`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams-search
   */
  async postTeamsSearch(params: Teams_postTeamsSearchParams, options?: RequestOptions): Promise<Schemas.TeamsSearchResponse> {
    return this.http.request<Schemas.TeamsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/teams/search",
      body: params.body,
    });
  }

  /**
   * Get team
   *
   * `GET /api/v2/teams/{teamId}`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId-
   */
  async getTeam(params: Teams_getTeamParams, options?: RequestOptions): Promise<Schemas.Team> {
    return this.http.request<Schemas.Team>({
      ...options,
      method: "GET",
      path: "/api/v2/teams/{teamId}",
      pathParams: { teamId: params.teamId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update team
   *
   * `PATCH /api/v2/teams/{teamId}`
   * OAuth Scopes: groups
   * Permissions (ANY): groups:team:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-teams--teamId-
   */
  async patchTeam(params: Teams_patchTeamParams, options?: RequestOptions): Promise<Schemas.Team> {
    return this.http.request<Schemas.Team>({
      ...options,
      method: "PATCH",
      path: "/api/v2/teams/{teamId}",
      pathParams: { teamId: params.teamId },
      body: params.body,
    });
  }

  /**
   * Delete team
   *
   * `DELETE /api/v2/teams/{teamId}`
   * OAuth Scopes: groups
   * Permissions (ANY): groups:team:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId-
   */
  async deleteTeam(params: Teams_deleteTeamParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/teams/{teamId}",
      pathParams: { teamId: params.teamId },
    });
  }

  /**
   * Get team membership
   *
   * `GET /api/v2/teams/{teamId}/members`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId--members
   */
  async getTeamMembers(params: Teams_getTeamMembersParams, options?: RequestOptions): Promise<Schemas.TeamMemberEntityListing> {
    return this.http.request<Schemas.TeamMemberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/teams/{teamId}/members",
      pathParams: { teamId: params.teamId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add team members
   *
   * `POST /api/v2/teams/{teamId}/members`
   * OAuth Scopes: groups
   * Permissions (ANY): groups:team:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams--teamId--members
   */
  async postTeamMembers(params: Teams_postTeamMembersParams, options?: RequestOptions): Promise<Schemas.TeamMemberAddListingResponse> {
    return this.http.request<Schemas.TeamMemberAddListingResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/teams/{teamId}/members",
      pathParams: { teamId: params.teamId },
      body: params.body,
    });
  }

  /**
   * Delete team members
   *
   * `DELETE /api/v2/teams/{teamId}/members`
   * OAuth Scopes: groups
   * Permissions (ANY): groups:team:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId--members
   */
  async deleteTeamMembers(params: Teams_deleteTeamMembersParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/teams/{teamId}/members",
      pathParams: { teamId: params.teamId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
