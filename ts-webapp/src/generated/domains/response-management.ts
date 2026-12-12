/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Response Management (response-management)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface ResponseManagement_getResponsemanagementLibrariesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Returns a list of libraries that contain responses with at least one messaging template defined for a specific message channel */
    messagingTemplateFilter?: "whatsapp";
    /** Returns a list of libraries that contain the prefix provided */
    libraryPrefix?: string;
  };
}

export interface ResponseManagement_postResponsemanagementLibrariesParams {
  /** Library */
  body: Schemas.Library;
}

export interface ResponseManagement_postResponsemanagementLibrariesBulkParams {
  /** LibraryIDs (max allowed 50) */
  body: Schemas.LibraryBatchRequest;
}

export interface ResponseManagement_getResponsemanagementLibrariesDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Returns a list of libraries that contain responses with at least one messaging template defined for a specific message channel */
    messagingTemplateFilter?: "whatsapp";
    /** Returns a list of libraries that contain the prefix provided */
    libraryPrefix?: string;
  };
}

export interface ResponseManagement_postResponsemanagementLibrariesDivisionviewsQueryParams {
  /** Query libraries. */
  body: Schemas.QueryCriteriaQuery;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface ResponseManagement_getResponsemanagementLibrariesDivisionviewParams {
  /** Library ID */
  libraryId: string;
}

export interface ResponseManagement_postResponsemanagementLibrariesQueryParams {
  /** Query criteria */
  body: Schemas.QueryCriteriaQuery;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface ResponseManagement_getResponsemanagementLibraryParams {
  /** Library ID */
  libraryId: string;
}

export interface ResponseManagement_putResponsemanagementLibraryParams {
  /** Library ID */
  libraryId: string;
  /** Library */
  body: Schemas.Library;
}

export interface ResponseManagement_deleteResponsemanagementLibraryParams {
  /** Library ID */
  libraryId: string;
}

export interface ResponseManagement_postResponsemanagementResponseassetsBulkParams {
  /** Asset IDs (max allowed 50) */
  body: Schemas.ResponseAssetBulkRequest;
}

export interface ResponseManagement_postResponsemanagementResponseassetsSearchParams {
  /** request */
  body: Schemas.ResponseAssetSearchRequest;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("user" | "division")[];
  };
}

export interface ResponseManagement_getResponsemanagementResponseassetsStatusStatusIdParams {
  /** Status Id */
  statusId: string;
}

export interface ResponseManagement_postResponsemanagementResponseassetsUploadsParams {
  /** request */
  body: Schemas.CreateResponseAssetRequest;
}

export interface ResponseManagement_getResponsemanagementResponseassetParams {
  /** Asset Id */
  responseAssetId: string;
}

export interface ResponseManagement_putResponsemanagementResponseassetParams {
  /** Asset Id */
  responseAssetId: string;
  /** request */
  body: Schemas.ResponseAssetRequest;
}

export interface ResponseManagement_deleteResponsemanagementResponseassetParams {
  /** Asset Id */
  responseAssetId: string;
}

export interface ResponseManagement_getResponsemanagementResponsesParams {
  query: {
    /** Library ID */
    libraryId: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Expand instructions for the return value. */
    expand?: "substitutionsSchema";
  };
}

export interface ResponseManagement_postResponsemanagementResponsesParams {
  /** Response */
  body: Schemas.Response;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "substitutionsSchema";
  };
}

export interface ResponseManagement_postResponsemanagementResponsesDivisionviewsQueryParams {
  /** Response */
  body: Schemas.ResponseQueryRequest;
}

export interface ResponseManagement_getResponsemanagementResponsesDivisionviewParams {
  /** Response ID */
  responseId: string;
}

export interface ResponseManagement_postResponsemanagementResponsesQueryParams {
  /** Response */
  body: Schemas.ResponseQueryRequest;
}

export interface ResponseManagement_getResponsemanagementResponseParams {
  /** Response ID */
  responseId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "substitutionsSchema";
  };
}

export interface ResponseManagement_putResponsemanagementResponseParams {
  /** Response ID */
  responseId: string;
  /** Response */
  body: Schemas.Response;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "substitutionsSchema";
  };
}

export interface ResponseManagement_deleteResponsemanagementResponseParams {
  /** Response ID */
  responseId: string;
}

/**
 * Response Management API (25 operations).
 * Responses, library, Response Assets, query
 * @see https://developer.genesys.cloud/organization/responsemanagement-apis
 */
export class ResponseManagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Gets a list of existing response libraries.
   *
   * `GET /api/v2/responsemanagement/libraries`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries
   */
  async getResponsemanagementLibraries(params: ResponseManagement_getResponsemanagementLibrariesParams = {}, options?: RequestOptions): Promise<Schemas.LibraryEntityListing> {
    return this.http.request<Schemas.LibraryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/libraries",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a response library.
   *
   * `POST /api/v2/responsemanagement/libraries`
   * OAuth Scopes: response-management
   * Permissions (ANY): responses:library:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries
   */
  async postResponsemanagementLibraries(params: ResponseManagement_postResponsemanagementLibrariesParams, options?: RequestOptions): Promise<Schemas.Library> {
    return this.http.request<Schemas.Library>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/libraries",
      body: params.body,
    });
  }

  /**
   * Get response libraries.
   *
   * `POST /api/v2/responsemanagement/libraries/bulk`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-bulk
   */
  async postResponsemanagementLibrariesBulk(params: ResponseManagement_postResponsemanagementLibrariesBulkParams, options?: RequestOptions): Promise<Schemas.LibraryEntityListing> {
    return this.http.request<Schemas.LibraryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/libraries/bulk",
      body: params.body,
    });
  }

  /**
   * Gets a list of existing response libraries.
   *
   * `GET /api/v2/responsemanagement/libraries/divisionviews`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews
   */
  async getResponsemanagementLibrariesDivisionviews(params: ResponseManagement_getResponsemanagementLibrariesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.LibraryDivisionViewEntityListing> {
    return this.http.request<Schemas.LibraryDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/libraries/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query libraries using criteria.
   *
   * `POST /api/v2/responsemanagement/libraries/divisionviews/query`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-divisionviews-query
   */
  async postResponsemanagementLibrariesDivisionviewsQuery(params: ResponseManagement_postResponsemanagementLibrariesDivisionviewsQueryParams, options?: RequestOptions): Promise<Schemas.LibraryDivisionViewEntityListing> {
    return this.http.request<Schemas.LibraryDivisionViewEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/libraries/divisionviews/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get details about an existing response library.
   *
   * `GET /api/v2/responsemanagement/libraries/divisionviews/{libraryId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews--libraryId-
   */
  async getResponsemanagementLibrariesDivisionview(params: ResponseManagement_getResponsemanagementLibrariesDivisionviewParams, options?: RequestOptions): Promise<Schemas.LibraryDivisionView> {
    return this.http.request<Schemas.LibraryDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/libraries/divisionviews/{libraryId}",
      pathParams: { libraryId: params.libraryId },
    });
  }

  /**
   * Query libraries using criteria. Users can set DivisionId parameter as '*' to fetch libraries that aren't associated with any divisions.
   *
   * `POST /api/v2/responsemanagement/libraries/query`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-query
   */
  async postResponsemanagementLibrariesQuery(params: ResponseManagement_postResponsemanagementLibrariesQueryParams, options?: RequestOptions): Promise<Schemas.LibraryEntityListing> {
    return this.http.request<Schemas.LibraryEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/libraries/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get details about an existing response library.
   *
   * `GET /api/v2/responsemanagement/libraries/{libraryId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:library:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries--libraryId-
   */
  async getResponsemanagementLibrary(params: ResponseManagement_getResponsemanagementLibraryParams, options?: RequestOptions): Promise<Schemas.Library> {
    return this.http.request<Schemas.Library>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/libraries/{libraryId}",
      pathParams: { libraryId: params.libraryId },
    });
  }

  /**
   * Update an existing response library.
   *
   * Fields that can be updated: name. The most recent version is required for updates.
   *
   * `PUT /api/v2/responsemanagement/libraries/{libraryId}`
   * OAuth Scopes: response-management
   * Permissions (ALL): responses:library:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-libraries--libraryId-
   */
  async putResponsemanagementLibrary(params: ResponseManagement_putResponsemanagementLibraryParams, options?: RequestOptions): Promise<Schemas.Library> {
    return this.http.request<Schemas.Library>({
      ...options,
      method: "PUT",
      path: "/api/v2/responsemanagement/libraries/{libraryId}",
      pathParams: { libraryId: params.libraryId },
      body: params.body,
    });
  }

  /**
   * Delete an existing response library.
   *
   * This will remove any responses associated with the library.
   *
   * `DELETE /api/v2/responsemanagement/libraries/{libraryId}`
   * OAuth Scopes: response-management
   * Permissions (ANY): responses:library:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-libraries--libraryId-
   */
  async deleteResponsemanagementLibrary(params: ResponseManagement_deleteResponsemanagementLibraryParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/responsemanagement/libraries/{libraryId}",
      pathParams: { libraryId: params.libraryId },
    });
  }

  /**
   * Get response assets.
   *
   * `POST /api/v2/responsemanagement/responseassets/bulk`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responseAssets:asset:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-bulk
   */
  async postResponsemanagementResponseassetsBulk(params: ResponseManagement_postResponsemanagementResponseassetsBulkParams, options?: RequestOptions): Promise<Schemas.ResponseAssetEntityListing> {
    return this.http.request<Schemas.ResponseAssetEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responseassets/bulk",
      body: params.body,
    });
  }

  /**
   * Search response assets
   *
   * `POST /api/v2/responsemanagement/responseassets/search`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ALL): responseAssets:asset:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-search
   */
  async postResponsemanagementResponseassetsSearch(params: ResponseManagement_postResponsemanagementResponseassetsSearchParams, options?: RequestOptions): Promise<Schemas.ResponseAssetSearchResults> {
    return this.http.request<Schemas.ResponseAssetSearchResults>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responseassets/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Get response asset upload status
   *
   * `GET /api/v2/responsemanagement/responseassets/status/{statusId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responseAssets:asset:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets-status--statusId-
   */
  async getResponsemanagementResponseassetsStatusStatusId(params: ResponseManagement_getResponsemanagementResponseassetsStatusStatusIdParams, options?: RequestOptions): Promise<Schemas.ResponseAssetStatus> {
    return this.http.request<Schemas.ResponseAssetStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/responseassets/status/{statusId}",
      pathParams: { statusId: params.statusId },
    });
  }

  /**
   * Creates pre-signed url for uploading response asset
   *
   * `POST /api/v2/responsemanagement/responseassets/uploads`
   * OAuth Scopes: response-management
   * Permissions (ANY): responseAssets:asset:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-uploads
   */
  async postResponsemanagementResponseassetsUploads(params: ResponseManagement_postResponsemanagementResponseassetsUploadsParams, options?: RequestOptions): Promise<Schemas.CreateResponseAssetResponse> {
    return this.http.request<Schemas.CreateResponseAssetResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responseassets/uploads",
      body: params.body,
    });
  }

  /**
   * Get response asset information
   *
   * `GET /api/v2/responsemanagement/responseassets/{responseAssetId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responseAssets:asset:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets--responseAssetId-
   */
  async getResponsemanagementResponseasset(params: ResponseManagement_getResponsemanagementResponseassetParams, options?: RequestOptions): Promise<Schemas.ResponseAsset> {
    return this.http.request<Schemas.ResponseAsset>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/responseassets/{responseAssetId}",
      pathParams: { responseAssetId: params.responseAssetId },
    });
  }

  /**
   * Update response asset
   *
   * `PUT /api/v2/responsemanagement/responseassets/{responseAssetId}`
   * OAuth Scopes: response-management
   * Permissions (ALL): responseAssets:asset:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responseassets--responseAssetId-
   */
  async putResponsemanagementResponseasset(params: ResponseManagement_putResponsemanagementResponseassetParams, options?: RequestOptions): Promise<Schemas.ResponseAsset> {
    return this.http.request<Schemas.ResponseAsset>({
      ...options,
      method: "PUT",
      path: "/api/v2/responsemanagement/responseassets/{responseAssetId}",
      pathParams: { responseAssetId: params.responseAssetId },
      body: params.body,
    });
  }

  /**
   * Delete response asset
   *
   * `DELETE /api/v2/responsemanagement/responseassets/{responseAssetId}`
   * OAuth Scopes: response-management
   * Permissions (ANY): responseAssets:asset:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responseassets--responseAssetId-
   */
  async deleteResponsemanagementResponseasset(params: ResponseManagement_deleteResponsemanagementResponseassetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/responsemanagement/responseassets/{responseAssetId}",
      pathParams: { responseAssetId: params.responseAssetId },
    });
  }

  /**
   * Gets a list of existing responses.
   *
   * `GET /api/v2/responsemanagement/responses`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:response:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses
   */
  async getResponsemanagementResponses(params: ResponseManagement_getResponsemanagementResponsesParams, options?: RequestOptions): Promise<Schemas.ResponseEntityListing> {
    return this.http.request<Schemas.ResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/responses",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a response.
   *
   * `POST /api/v2/responsemanagement/responses`
   * OAuth Scopes: response-management
   * Permissions (ANY): responses:response:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses
   */
  async postResponsemanagementResponses(params: ResponseManagement_postResponsemanagementResponsesParams, options?: RequestOptions): Promise<Schemas.Response> {
    return this.http.request<Schemas.Response>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responses",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query responses
   *
   * `POST /api/v2/responsemanagement/responses/divisionviews/query`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:response:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-divisionviews-query
   */
  async postResponsemanagementResponsesDivisionviewsQuery(params: ResponseManagement_postResponsemanagementResponsesDivisionviewsQueryParams, options?: RequestOptions): Promise<Schemas.ResponseDivisionViewQueryResults> {
    return this.http.request<Schemas.ResponseDivisionViewQueryResults>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responses/divisionviews/query",
      body: params.body,
    });
  }

  /**
   * Get details about an existing response.
   *
   * `GET /api/v2/responsemanagement/responses/divisionviews/{responseId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:response:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses-divisionviews--responseId-
   */
  async getResponsemanagementResponsesDivisionview(params: ResponseManagement_getResponsemanagementResponsesDivisionviewParams, options?: RequestOptions): Promise<Schemas.ResponseDivisionView> {
    return this.http.request<Schemas.ResponseDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/responses/divisionviews/{responseId}",
      pathParams: { responseId: params.responseId },
    });
  }

  /**
   * Query responses
   *
   * `POST /api/v2/responsemanagement/responses/query`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:response:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-query
   */
  async postResponsemanagementResponsesQuery(params: ResponseManagement_postResponsemanagementResponsesQueryParams, options?: RequestOptions): Promise<Schemas.ResponseQueryResults> {
    return this.http.request<Schemas.ResponseQueryResults>({
      ...options,
      method: "POST",
      path: "/api/v2/responsemanagement/responses/query",
      body: params.body,
    });
  }

  /**
   * Get details about an existing response.
   *
   * `GET /api/v2/responsemanagement/responses/{responseId}`
   * OAuth Scopes: response-management, response-management:readonly
   * Permissions (ANY): responses:response:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses--responseId-
   */
  async getResponsemanagementResponse(params: ResponseManagement_getResponsemanagementResponseParams, options?: RequestOptions): Promise<Schemas.Response> {
    return this.http.request<Schemas.Response>({
      ...options,
      method: "GET",
      path: "/api/v2/responsemanagement/responses/{responseId}",
      pathParams: { responseId: params.responseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an existing response.
   *
   * Fields that can be updated: name, libraries, and texts. The most recent version is required for updates.
   *
   * `PUT /api/v2/responsemanagement/responses/{responseId}`
   * OAuth Scopes: response-management
   * Permissions (ANY): responses:response:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responses--responseId-
   */
  async putResponsemanagementResponse(params: ResponseManagement_putResponsemanagementResponseParams, options?: RequestOptions): Promise<Schemas.Response> {
    return this.http.request<Schemas.Response>({
      ...options,
      method: "PUT",
      path: "/api/v2/responsemanagement/responses/{responseId}",
      pathParams: { responseId: params.responseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete an existing response.
   *
   * This will remove the response from any libraries associated with it.
   *
   * `DELETE /api/v2/responsemanagement/responses/{responseId}`
   * OAuth Scopes: response-management
   * Permissions (ANY): responses:response:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responses--responseId-
   */
  async deleteResponsemanagementResponse(params: ResponseManagement_deleteResponsemanagementResponseParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/responsemanagement/responses/{responseId}",
      pathParams: { responseId: params.responseId },
    });
  }

}
