/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Greetings (greetings)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Greetings_getGreetingsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Greetings_postGreetingsParams {
  /** The Greeting to create */
  body: Schemas.Greeting;
}

export interface Greetings_putGreetingsDefaultsParams {
  /** The updated defaultGreetingList */
  body: Schemas.DefaultGreetingList;
}

export interface Greetings_getGreetingParams {
  /** Greeting ID */
  greetingId: string;
}

export interface Greetings_putGreetingParams {
  /** Greeting ID */
  greetingId: string;
  /** The updated Greeting */
  body: Schemas.Greeting;
}

export interface Greetings_deleteGreetingParams {
  /** Greeting ID */
  greetingId: string;
}

export interface Greetings_getGreetingDownloadsParams {
  /** Greeting ID */
  greetingId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

export interface Greetings_getGreetingGroupsDownloadsParams {
  /** Greeting ID */
  greetingId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

export interface Greetings_getGreetingMediaParams {
  /** Greeting ID */
  greetingId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

export interface Greetings_getGreetingUsersDownloadsParams {
  /** Greeting ID */
  greetingId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

export interface Greetings_getGroupGreetingsParams {
  /** Group ID */
  groupId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Greetings_postGroupGreetingsParams {
  /** Group ID */
  groupId: string;
  /** The Greeting to create */
  body: Schemas.Greeting;
}

export interface Greetings_getGroupGreetingsDefaultsParams {
  /** Group ID */
  groupId: string;
}

export interface Greetings_putGroupGreetingsDefaultsParams {
  /** Group ID */
  groupId: string;
  /** The updated defaultGreetingList */
  body: Schemas.DefaultGreetingList;
}

export interface Greetings_getUserGreetingsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Greetings_postUserGreetingsParams {
  /** User ID */
  userId: string;
  /** The Greeting to create */
  body: Schemas.Greeting;
}

export interface Greetings_getUserGreetingsDefaultsParams {
  /** User ID */
  userId: string;
}

export interface Greetings_putUserGreetingsDefaultsParams {
  /** User ID */
  userId: string;
  /** The updated defaultGreetingList */
  body: Schemas.DefaultGreetingList;
}

/**
 * Greetings API (19 operations).
 * @see https://developer.genesys.cloud/commdigital/greetings/
 */
export class GreetingsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Gets an Organization's Greetings
   *
   * `GET /api/v2/greetings`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings
   */
  async getGreetings(params: Greetings_getGreetingsParams = {}, options?: RequestOptions): Promise<Schemas.DomainEntityListing> {
    return this.http.request<Schemas.DomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Greeting for an Organization
   *
   * `POST /api/v2/greetings`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-greetings
   */
  async postGreetings(params: Greetings_postGreetingsParams, options?: RequestOptions): Promise<Schemas.Greeting> {
    return this.http.request<Schemas.Greeting>({
      ...options,
      method: "POST",
      path: "/api/v2/greetings",
      body: params.body,
    });
  }

  /**
   * Get an Organization's DefaultGreetingList
   *
   * `GET /api/v2/greetings/defaults`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings-defaults
   */
  async getGreetingsDefaults(options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/defaults",
    });
  }

  /**
   * Update an Organization's DefaultGreetingList
   *
   * `PUT /api/v2/greetings/defaults`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings-defaults
   */
  async putGreetingsDefaults(params: Greetings_putGreetingsDefaultsParams, options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "PUT",
      path: "/api/v2/greetings/defaults",
      body: params.body,
    });
  }

  /**
   * Get a Greeting with the given GreetingId
   *
   * `GET /api/v2/greetings/{greetingId}`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId-
   */
  async getGreeting(params: Greetings_getGreetingParams, options?: RequestOptions): Promise<Schemas.Greeting> {
    return this.http.request<Schemas.Greeting>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/{greetingId}",
      pathParams: { greetingId: params.greetingId },
    });
  }

  /**
   * Updates the Greeting with the given GreetingId
   *
   * `PUT /api/v2/greetings/{greetingId}`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings--greetingId-
   */
  async putGreeting(params: Greetings_putGreetingParams, options?: RequestOptions): Promise<Schemas.Greeting> {
    return this.http.request<Schemas.Greeting>({
      ...options,
      method: "PUT",
      path: "/api/v2/greetings/{greetingId}",
      pathParams: { greetingId: params.greetingId },
      body: params.body,
    });
  }

  /**
   * Deletes a Greeting with the given GreetingId
   *
   * `DELETE /api/v2/greetings/{greetingId}`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-greetings--greetingId-
   */
  async deleteGreeting(params: Greetings_deleteGreetingParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/greetings/{greetingId}",
      pathParams: { greetingId: params.greetingId },
    });
  }

  /**
   * Download a organization greeting recording
   *
   * `GET /api/v2/greetings/{greetingId}/downloads`
   * OAuth Scopes: greetings, greetings:readonly
   * Permissions (ANY): greetings:greeting:download
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--downloads
   */
  async getGreetingDownloads(params: Greetings_getGreetingDownloadsParams, options?: RequestOptions): Promise<Schemas.GreetingMediaInfo> {
    return this.http.request<Schemas.GreetingMediaInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/{greetingId}/downloads",
      pathParams: { greetingId: params.greetingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Download a group greeting recording
   *
   * `GET /api/v2/greetings/{greetingId}/groups/downloads`
   * OAuth Scopes: greetings, greetings:readonly
   * Permissions (ANY): greetings:groupGreeting:download
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--groups-downloads
   */
  async getGreetingGroupsDownloads(params: Greetings_getGreetingGroupsDownloadsParams, options?: RequestOptions): Promise<Schemas.GreetingMediaInfo> {
    return this.http.request<Schemas.GreetingMediaInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/{greetingId}/groups/downloads",
      pathParams: { greetingId: params.greetingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get media playback URI for this greeting
   *
   * API should migrate to use GET api/v2/greetings/{greetingId}/downloads
   *
   * `GET /api/v2/greetings/{greetingId}/media`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--media
   */
  async getGreetingMedia(params: Greetings_getGreetingMediaParams, options?: RequestOptions): Promise<Schemas.GreetingMediaInfo> {
    return this.http.request<Schemas.GreetingMediaInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/{greetingId}/media",
      pathParams: { greetingId: params.greetingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Download a user greeting recording
   *
   * `GET /api/v2/greetings/{greetingId}/users/downloads`
   * OAuth Scopes: greetings, greetings:readonly
   * Permissions (ANY): greetings:greeting:download
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--users-downloads
   */
  async getGreetingUsersDownloads(params: Greetings_getGreetingUsersDownloadsParams, options?: RequestOptions): Promise<Schemas.GreetingMediaInfo> {
    return this.http.request<Schemas.GreetingMediaInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/greetings/{greetingId}/users/downloads",
      pathParams: { greetingId: params.greetingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of the Group's Greetings
   *
   * `GET /api/v2/groups/{groupId}/greetings`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings
   */
  async getGroupGreetings(params: Greetings_getGroupGreetingsParams, options?: RequestOptions): Promise<Schemas.GreetingListing> {
    return this.http.request<Schemas.GreetingListing>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}/greetings",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a Greeting for a Group
   *
   * `POST /api/v2/groups/{groupId}/greetings`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--greetings
   */
  async postGroupGreetings(params: Greetings_postGroupGreetingsParams, options?: RequestOptions): Promise<Schemas.Greeting> {
    return this.http.request<Schemas.Greeting>({
      ...options,
      method: "POST",
      path: "/api/v2/groups/{groupId}/greetings",
      pathParams: { groupId: params.groupId },
      body: params.body,
    });
  }

  /**
   * Grabs the list of Default Greetings given a Group's ID
   *
   * `GET /api/v2/groups/{groupId}/greetings/defaults`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings-defaults
   */
  async getGroupGreetingsDefaults(params: Greetings_getGroupGreetingsDefaultsParams, options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}/greetings/defaults",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * Updates the DefaultGreetingList of the specified Group
   *
   * `PUT /api/v2/groups/{groupId}/greetings/defaults`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId--greetings-defaults
   */
  async putGroupGreetingsDefaults(params: Greetings_putGroupGreetingsDefaultsParams, options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "PUT",
      path: "/api/v2/groups/{groupId}/greetings/defaults",
      pathParams: { groupId: params.groupId },
      body: params.body,
    });
  }

  /**
   * Get a list of the User's Greetings
   *
   * `GET /api/v2/users/{userId}/greetings`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings
   */
  async getUserGreetings(params: Greetings_getUserGreetingsParams, options?: RequestOptions): Promise<Schemas.DomainEntityListing> {
    return this.http.request<Schemas.DomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/greetings",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a Greeting for a User
   *
   * `POST /api/v2/users/{userId}/greetings`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--greetings
   */
  async postUserGreetings(params: Greetings_postUserGreetingsParams, options?: RequestOptions): Promise<Schemas.Greeting> {
    return this.http.request<Schemas.Greeting>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/greetings",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Grabs the list of Default Greetings given a User's ID
   *
   * `GET /api/v2/users/{userId}/greetings/defaults`
   * OAuth Scopes: greetings, greetings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings-defaults
   */
  async getUserGreetingsDefaults(params: Greetings_getUserGreetingsDefaultsParams, options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/greetings/defaults",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Updates the DefaultGreetingList of the specified User
   *
   * `PUT /api/v2/users/{userId}/greetings/defaults`
   * OAuth Scopes: greetings
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--greetings-defaults
   */
  async putUserGreetingsDefaults(params: Greetings_putUserGreetingsDefaultsParams, options?: RequestOptions): Promise<Schemas.DefaultGreetingList> {
    return this.http.request<Schemas.DefaultGreetingList>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/greetings/defaults",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

}
