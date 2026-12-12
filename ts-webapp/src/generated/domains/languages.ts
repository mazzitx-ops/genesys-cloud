/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Languages (languages)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Languages_getLanguagesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Name */
    name?: string;
  };
}

export interface Languages_postLanguagesParams {
  /** Language */
  body: Schemas.Language;
}

export interface Languages_getLanguagesTranslationsBuiltinParams {
  query: {
    /** The language of the builtin translation to retrieve */
    language: string;
  };
}

export interface Languages_getLanguagesTranslationsOrganizationParams {
  query: {
    /** The language of the translation to retrieve for the organization */
    language: string;
  };
}

export interface Languages_getLanguagesTranslationsUserParams {
  /** The user id */
  userId: string;
}

export interface Languages_getLanguageParams {
  /** Language ID */
  languageId: string;
}

export interface Languages_deleteLanguageParams {
  /** Language ID */
  languageId: string;
}

/**
 * Languages API (8 operations).
 * Available languages
 * @see https://developer.genesys.cloud/organization/languages-apis
 */
export class LanguagesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of supported languages. (Deprecated)
   *
   * This endpoint is deprecated. Please see the Routing API (GET /api/v2/routing/languages)
   *
   * `GET /api/v2/languages`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skill:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages
   */
  async getLanguages(params: Languages_getLanguagesParams = {}, options?: RequestOptions): Promise<Schemas.LanguageEntityListing> {
    return this.http.request<Schemas.LanguageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languages",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Language (Deprecated)
   *
   * This endpoint is deprecated. Please see the Routing API. (POST /api/v2/routing/languages
   *
   * `POST /api/v2/languages`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languages
   */
  async postLanguages(params: Languages_postLanguagesParams, options?: RequestOptions): Promise<Schemas.Language> {
    return this.http.request<Schemas.Language>({
      ...options,
      method: "POST",
      path: "/api/v2/languages",
      body: params.body,
    });
  }

  /**
   * Get all available languages for translation
   *
   * `GET /api/v2/languages/translations`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations
   */
  async getLanguagesTranslations(options?: RequestOptions): Promise<Schemas.AvailableTranslations> {
    return this.http.request<Schemas.AvailableTranslations>({
      ...options,
      method: "GET",
      path: "/api/v2/languages/translations",
    });
  }

  /**
   * Get the builtin translation for a language
   *
   * `GET /api/v2/languages/translations/builtin`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-builtin
   */
  async getLanguagesTranslationsBuiltin(params: Languages_getLanguagesTranslationsBuiltinParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "GET",
      path: "/api/v2/languages/translations/builtin",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get effective translation for an organization by language
   *
   * `GET /api/v2/languages/translations/organization`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-organization
   */
  async getLanguagesTranslationsOrganization(params: Languages_getLanguagesTranslationsOrganizationParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "GET",
      path: "/api/v2/languages/translations/organization",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get effective language translation for a user
   *
   * `GET /api/v2/languages/translations/users/{userId}`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-users--userId-
   */
  async getLanguagesTranslationsUser(params: Languages_getLanguagesTranslationsUserParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "GET",
      path: "/api/v2/languages/translations/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get Language (Deprecated)
   *
   * This endpoint is deprecated. Please see the Routing API (GET /api/v2/routing/languages/{languageId})
   *
   * `GET /api/v2/languages/{languageId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skill:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages--languageId-
   */
  async getLanguage(params: Languages_getLanguageParams, options?: RequestOptions): Promise<Schemas.Language> {
    return this.http.request<Schemas.Language>({
      ...options,
      method: "GET",
      path: "/api/v2/languages/{languageId}",
      pathParams: { languageId: params.languageId },
    });
  }

  /**
   * Delete Language (Deprecated)
   *
   * This endpoint is deprecated. Please see the Routing API (DELETE /api/v2/routing/languages/{languageId})
   *
   * `DELETE /api/v2/languages/{languageId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languages--languageId-
   */
  async deleteLanguage(params: Languages_deleteLanguageParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languages/{languageId}",
      pathParams: { languageId: params.languageId },
    });
  }

}
