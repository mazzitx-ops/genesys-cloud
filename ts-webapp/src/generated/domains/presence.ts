/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Presence (presence)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Presence_getPresenceDefinitionsParams {
  query?: {
    /** Deactivated query can be TRUE or FALSE */
    deactivated?: string;
    /** One or more division IDs. If nothing is provided, the definitions associated withthe list of divisions that the user has access to will be returned. */
    divisionId?: string[];
    /** The locale code to fetch for the presence definition. Use ALL to fetch everything. */
    localeCode?: "ALL" | "he" | "fr" | "en_US" | "da" | "de" | "it" | "cs" | "es" | "fi" | "ar" | "ja" | "ko" | "nl" | "no" | "pl" | "pt_BR" | "pt_PT" | "ru" | "sv" | "th" | "tr" | "uk" | "zh_CN" | "zh_TW";
  };
}

export interface Presence_postPresenceDefinitionsParams {
  /** The Presence Definition to create */
  body: Schemas.OrganizationPresenceDefinition;
}

export interface Presence_getPresenceDefinitionParams {
  /** Presence Definition ID */
  definitionId: string;
  query?: {
    /** The locale code to fetch for the presence definition. Use ALL to fetch everything. */
    localeCode?: "ALL" | "he" | "fr" | "en_US" | "da" | "de" | "it" | "cs" | "es" | "fi" | "ar" | "ja" | "ko" | "nl" | "no" | "pl" | "pt_BR" | "pt_PT" | "ru" | "sv" | "th" | "tr" | "uk" | "zh_CN" | "zh_TW";
  };
}

export interface Presence_putPresenceDefinitionParams {
  /** Presence Definition ID */
  definitionId: string;
  /** The updated Presence Definition */
  body: Schemas.OrganizationPresenceDefinition;
}

export interface Presence_deletePresenceDefinitionParams {
  /** Presence Definition ID */
  definitionId: string;
}

export interface Presence_putPresenceSettingsParams {
  /** Presence Settings */
  body: Schemas.PresenceSettings;
}

export interface Presence_getPresenceSourcesParams {
  query?: {
    /** Deactivated query can be TRUE or FALSE */
    deactivated?: string;
  };
}

export interface Presence_postPresenceSourcesParams {
  /** The Presence Source to create */
  body: Schemas.Source;
}

export interface Presence_getPresenceSourceParams {
  /** Presence Source ID */
  sourceId: string;
}

export interface Presence_putPresenceSourceParams {
  /** Presence Source ID */
  sourceId: string;
  /** The updated Presence Source */
  body: Schemas.Source;
}

export interface Presence_deletePresenceSourceParams {
  /** Presence Source ID */
  sourceId: string;
}

export interface Presence_getPresenceUserPrimarysourceParams {
  /** user ID */
  userId: string;
}

export interface Presence_putPresenceUserPrimarysourceParams {
  /** user ID */
  userId: string;
  /** Primary Source */
  body: Schemas.UserPrimarySource;
}

export interface Presence_getPresencedefinitionsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Deleted query can be TRUE, FALSE or ALL */
    deleted?: string;
    /** The locale code to fetch for each presence definition. Use ALL to fetch everything. */
    localeCode?: string;
  };
}

export interface Presence_postPresencedefinitionsParams {
  /** The Presence Definition to create */
  body: Schemas.OrganizationPresence;
}

export interface Presence_getPresencedefinitionParams {
  /** Organization Presence ID */
  presenceId: string;
  query?: {
    /** The locale code to fetch for the presence definition. Use ALL to fetch everything. */
    localeCode?: string;
  };
}

export interface Presence_putPresencedefinitionParams {
  /** Organization Presence ID */
  presenceId: string;
  /** The OrganizationPresence to update */
  body: Schemas.OrganizationPresence;
}

export interface Presence_deletePresencedefinitionParams {
  /** Organization Presence ID */
  presenceId: string;
}

export interface Presence_putUsersPresencesBulkParams {
  /** List of User presences */
  body: Schemas.MutableUserPresence[];
}

export interface Presence_getUsersPresencesPurecloudBulkParams {
  query?: {
    /** A comma separated list of user IDs to fetch their presence status in bulk. Limit 50. */
    id?: string[];
  };
}

export interface Presence_getUsersPresenceBulkParams {
  /** The requested presence source ID. */
  sourceId: string;
  query?: {
    /** A comma separated list of user IDs to fetch their presence status in bulk. Limit 50. */
    id?: string[];
  };
}

export interface Presence_getUserPresencesPurecloudParams {
  /** User ID (UUID) */
  userId: string;
}

export interface Presence_patchUserPresencesPurecloudParams {
  /** User ID (UUID) */
  userId: string;
  /** User presence */
  body: Schemas.UserPresence;
}

export interface Presence_getUserPresenceParams {
  /** User ID (UUID) */
  userId: string;
  /** Presence source ID */
  sourceId: string;
}

export interface Presence_patchUserPresenceParams {
  /** User ID (UUID) */
  userId: string;
  /** Presence source ID */
  sourceId: string;
  /** User presence */
  body: Schemas.UserPresence;
}

/**
 * Presence API (27 operations).
 * User and organization presences
 * @see https://developer.genesys.cloud/useragentman/presence/
 */
export class PresenceApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of Presence Definitions. View permission enforcement only applies to presence definitions assigned to a division
   *
   * `GET /api/v2/presence/definitions`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:presenceDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions
   */
  async getPresenceDefinitions(params: Presence_getPresenceDefinitionsParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationPresenceDefinitionEntityListing> {
    return this.http.request<Schemas.OrganizationPresenceDefinitionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/definitions",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Presence Definition
   *
   * `POST /api/v2/presence/definitions`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:presenceDefinition:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-definitions
   */
  async postPresenceDefinitions(params: Presence_postPresenceDefinitionsParams, options?: RequestOptions): Promise<Schemas.OrganizationPresenceDefinition> {
    return this.http.request<Schemas.OrganizationPresenceDefinition>({
      ...options,
      method: "POST",
      path: "/api/v2/presence/definitions",
      body: params.body,
    });
  }

  /**
   * Get a Presence Definition
   *
   * `GET /api/v2/presence/definitions/{definitionId}`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:presenceDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions--definitionId-
   */
  async getPresenceDefinition(params: Presence_getPresenceDefinitionParams, options?: RequestOptions): Promise<Schemas.OrganizationPresenceDefinition> {
    return this.http.request<Schemas.OrganizationPresenceDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/definitions/{definitionId}",
      pathParams: { definitionId: params.definitionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a Presence Definition
   *
   * `PUT /api/v2/presence/definitions/{definitionId}`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:presenceDefinition:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-definitions--definitionId-
   */
  async putPresenceDefinition(params: Presence_putPresenceDefinitionParams, options?: RequestOptions): Promise<Schemas.OrganizationPresenceDefinition> {
    return this.http.request<Schemas.OrganizationPresenceDefinition>({
      ...options,
      method: "PUT",
      path: "/api/v2/presence/definitions/{definitionId}",
      pathParams: { definitionId: params.definitionId },
      body: params.body,
    });
  }

  /**
   * Delete a Presence Definition
   *
   * `DELETE /api/v2/presence/definitions/{definitionId}`
   * OAuth Scopes: presence
   * Permissions (ANY): presence:presenceDefinition:delete, presence:presenceDefinition:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-definitions--definitionId-
   */
  async deletePresenceDefinition(params: Presence_deletePresenceDefinitionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/presence/definitions/{definitionId}",
      pathParams: { definitionId: params.definitionId },
    });
  }

  /**
   * Get the presence settings
   *
   * `GET /api/v2/presence/settings`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-settings
   */
  async getPresenceSettings(options?: RequestOptions): Promise<Schemas.PresenceSettings> {
    return this.http.request<Schemas.PresenceSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/settings",
    });
  }

  /**
   * Update the presence settings
   *
   * `PUT /api/v2/presence/settings`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-settings
   */
  async putPresenceSettings(params: Presence_putPresenceSettingsParams, options?: RequestOptions): Promise<Schemas.PresenceSettings> {
    return this.http.request<Schemas.PresenceSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/presence/settings",
      body: params.body,
    });
  }

  /**
   * Get a list of Presence Sources
   *
   * `GET /api/v2/presence/sources`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:source:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources
   */
  async getPresenceSources(params: Presence_getPresenceSourcesParams = {}, options?: RequestOptions): Promise<Schemas.SourceEntityListing> {
    return this.http.request<Schemas.SourceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/sources",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Presence Source
   *
   * `POST /api/v2/presence/sources`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:source:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-sources
   */
  async postPresenceSources(params: Presence_postPresenceSourcesParams, options?: RequestOptions): Promise<Schemas.Source> {
    return this.http.request<Schemas.Source>({
      ...options,
      method: "POST",
      path: "/api/v2/presence/sources",
      body: params.body,
    });
  }

  /**
   * Get a Presence Source
   *
   * `GET /api/v2/presence/sources/{sourceId}`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:source:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources--sourceId-
   */
  async getPresenceSource(params: Presence_getPresenceSourceParams, options?: RequestOptions): Promise<Schemas.Source> {
    return this.http.request<Schemas.Source>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
    });
  }

  /**
   * Update a Presence Source
   *
   * `PUT /api/v2/presence/sources/{sourceId}`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:source:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-sources--sourceId-
   */
  async putPresenceSource(params: Presence_putPresenceSourceParams, options?: RequestOptions): Promise<Schemas.Source> {
    return this.http.request<Schemas.Source>({
      ...options,
      method: "PUT",
      path: "/api/v2/presence/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Delete a Presence Source
   *
   * `DELETE /api/v2/presence/sources/{sourceId}`
   * OAuth Scopes: presence
   * Permissions (ANY): presence:source:delete, presence:source:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-sources--sourceId-
   */
  async deletePresenceSource(params: Presence_deletePresenceSourceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/presence/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
    });
  }

  /**
   * Get a user's Primary Presence Source
   *
   * `GET /api/v2/presence/users/{userId}/primarysource`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:userPrimarySource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-users--userId--primarysource
   */
  async getPresenceUserPrimarysource(params: Presence_getPresenceUserPrimarysourceParams, options?: RequestOptions): Promise<Schemas.UserPrimarySource> {
    return this.http.request<Schemas.UserPrimarySource>({
      ...options,
      method: "GET",
      path: "/api/v2/presence/users/{userId}/primarysource",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update a user's Primary Presence Source
   *
   * `PUT /api/v2/presence/users/{userId}/primarysource`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:userPrimarySource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-users--userId--primarysource
   */
  async putPresenceUserPrimarysource(params: Presence_putPresenceUserPrimarysourceParams, options?: RequestOptions): Promise<Schemas.UserPrimarySource> {
    return this.http.request<Schemas.UserPrimarySource>({
      ...options,
      method: "PUT",
      path: "/api/v2/presence/users/{userId}/primarysource",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get an Organization's list of Presence Definitions. Apps should migrate to use GET /api/v2/presence/definitions instead
   *
   * `GET /api/v2/presencedefinitions`
   * OAuth Scopes: presence, presence:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions
   */
  async getPresencedefinitions(params: Presence_getPresencedefinitionsParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationPresenceEntityListing> {
    return this.http.request<Schemas.OrganizationPresenceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/presencedefinitions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Presence Definition. Apps should migrate to use POST /api/v2/presence/definitions instead
   *
   * `POST /api/v2/presencedefinitions`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:presenceDefinition:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presencedefinitions
   */
  async postPresencedefinitions(params: Presence_postPresencedefinitionsParams, options?: RequestOptions): Promise<Schemas.OrganizationPresence> {
    return this.http.request<Schemas.OrganizationPresence>({
      ...options,
      method: "POST",
      path: "/api/v2/presencedefinitions",
      body: params.body,
    });
  }

  /**
   * Get a Presence Definition. Apps should migrate to use GET /api/v2/presence/definitions/{definitionId} instead
   *
   * `GET /api/v2/presencedefinitions/{presenceId}`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ALL): presence:presenceDefinition:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions--presenceId-
   */
  async getPresencedefinition(params: Presence_getPresencedefinitionParams, options?: RequestOptions): Promise<Schemas.OrganizationPresence> {
    return this.http.request<Schemas.OrganizationPresence>({
      ...options,
      method: "GET",
      path: "/api/v2/presencedefinitions/{presenceId}",
      pathParams: { presenceId: params.presenceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a Presence Definition. Apps should migrate to use PUT /api/v2/presence/definitions/{definitionId} instead)
   *
   * `PUT /api/v2/presencedefinitions/{presenceId}`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:presenceDefinition:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presencedefinitions--presenceId-
   */
  async putPresencedefinition(params: Presence_putPresencedefinitionParams, options?: RequestOptions): Promise<Schemas.OrganizationPresence> {
    return this.http.request<Schemas.OrganizationPresence>({
      ...options,
      method: "PUT",
      path: "/api/v2/presencedefinitions/{presenceId}",
      pathParams: { presenceId: params.presenceId },
      body: params.body,
    });
  }

  /**
   * Delete a Presence Definition. Apps should migrate to use DELETE /api/v2/presence/definitions/{definitionId} instead
   *
   * `DELETE /api/v2/presencedefinitions/{presenceId}`
   * OAuth Scopes: presence
   * Permissions (ALL): presence:presenceDefinition:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presencedefinitions--presenceId-
   */
  async deletePresencedefinition(params: Presence_deletePresencedefinitionParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/presencedefinitions/{presenceId}",
      pathParams: { presenceId: params.presenceId },
    });
  }

  /**
   * Get the list of SystemPresences
   *
   * `GET /api/v2/systempresences`
   * OAuth Scopes: presence, presence:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-systempresences
   */
  async getSystempresences(options?: RequestOptions): Promise<Schemas.SystemPresence[]> {
    return this.http.request<Schemas.SystemPresence[]>({
      ...options,
      method: "GET",
      path: "/api/v2/systempresences",
    });
  }

  /**
   * Update bulk user Presences
   *
   * `PUT /api/v2/users/presences/bulk`
   * OAuth Scopes: presence, presence:readonly
   * Permissions (ANY): presence:userPresence:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-presences-bulk
   */
  async putUsersPresencesBulk(params: Presence_putUsersPresencesBulkParams, options?: RequestOptions): Promise<Schemas.UserPresence[]> {
    return this.http.request<Schemas.UserPresence[]>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/presences/bulk",
      body: params.body,
    });
  }

  /**
   * Get bulk user presences for a Genesys Cloud (PURECLOUD) presence source
   *
   * `GET /api/v2/users/presences/purecloud/bulk`
   * OAuth Scopes: presence, presence:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences-purecloud-bulk
   */
  async getUsersPresencesPurecloudBulk(params: Presence_getUsersPresencesPurecloudBulkParams = {}, options?: RequestOptions): Promise<Schemas.UcUserPresence[]> {
    return this.http.request<Schemas.UcUserPresence[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/presences/purecloud/bulk",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get bulk user presences for a single presence source
   *
   * `GET /api/v2/users/presences/{sourceId}/bulk`
   * OAuth Scopes: presence, presence:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences--sourceId--bulk
   */
  async getUsersPresenceBulk(params: Presence_getUsersPresenceBulkParams, options?: RequestOptions): Promise<Schemas.UcUserPresence[]> {
    return this.http.request<Schemas.UcUserPresence[]>({
      ...options,
      method: "GET",
      path: "/api/v2/users/presences/{sourceId}/bulk",
      pathParams: { sourceId: params.sourceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a user's Genesys Cloud presence.
   *
   * Get the default Genesys Cloud user presence source PURECLOUD
   *
   * `GET /api/v2/users/{userId}/presences/purecloud`
   * OAuth Scopes: presence, presence:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences-purecloud
   */
  async getUserPresencesPurecloud(params: Presence_getUserPresencesPurecloudParams, options?: RequestOptions): Promise<Schemas.UserPresence> {
    return this.http.request<Schemas.UserPresence>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/presences/purecloud",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Patch a Genesys Cloud user's presence
   *
   * The presence object can be patched one of three ways. Option 1: Set the 'primary' property to true. This will set the PURECLOUD source as the user's primary presence source. Option 2: Provide the presenceDefinition value. The 'id' is the only value required within the presenceDefinition. Option 3: Provide the message value. Option 1 can be combined with Option 2 and/or Option 3.
   *
   * `PATCH /api/v2/users/{userId}/presences/purecloud`
   * OAuth Scopes: presence
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences-purecloud
   */
  async patchUserPresencesPurecloud(params: Presence_patchUserPresencesPurecloudParams, options?: RequestOptions): Promise<Schemas.UserPresence> {
    return this.http.request<Schemas.UserPresence>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/presences/purecloud",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get a user's Presence
   *
   * Get a user's presence for the specified source that is not specifically listed.  Used to support custom presence sources. This endpoint does not support registered presence sources.
   *
   * `GET /api/v2/users/{userId}/presences/{sourceId}`
   * OAuth Scopes: presence, presence:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences--sourceId-
   */
  async getUserPresence(params: Presence_getUserPresenceParams, options?: RequestOptions): Promise<Schemas.UserPresence> {
    return this.http.request<Schemas.UserPresence>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/presences/{sourceId}",
      pathParams: { userId: params.userId, sourceId: params.sourceId },
    });
  }

  /**
   * Patch a user's Presence
   *
   * Patch a user's presence for the specified source that is not specifically listed. This endpoint does not support registered presence sources. The presence object can be patched one of three ways. Option 1: Set the 'primary' property to true. This will set the 'source' defined in the path as the user's primary presence source. Option 2: Provide the presenceDefinition value. The 'id' is the only value required within the presenceDefinition. Option 3: Provide the message value. Option 1 can be combined with Option 2 and/or Option 3.
   *
   * `PATCH /api/v2/users/{userId}/presences/{sourceId}`
   * OAuth Scopes: presence
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences--sourceId-
   */
  async patchUserPresence(params: Presence_patchUserPresenceParams, options?: RequestOptions): Promise<Schemas.UserPresence> {
    return this.http.request<Schemas.UserPresence>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/presences/{sourceId}",
      pathParams: { userId: params.userId, sourceId: params.sourceId },
      body: params.body,
    });
  }

}
