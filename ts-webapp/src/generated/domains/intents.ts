/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Intents (intents)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Intents_getIntentsAssignmentsExternalcontactParams {
  /** External Contact id */
  externalContactId: string;
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
  };
}

export interface Intents_postIntentsAssignmentsExternalcontactCustomerintentAssignmentParams {
  /** External Contact id */
  externalContactId: string;
  /** Customer Intent id */
  customerIntentId: string;
  /** Customer intent assignment */
  body: Schemas.CustomerIntentAssignmentRequest;
}

export interface Intents_getIntentsCategoriesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** Search query value to filter results by */
    queryValue?: string;
  };
}

export interface Intents_postIntentsCategoriesParams {
  /** category */
  body: Schemas.IntentsCategory;
}

export interface Intents_getIntentsCategoryParams {
  /** Category id */
  categoryId: string;
  query?: {
    /** When usage tracking is enabled, usage is absent when includeUsage is false or omitted, empty when no usage exists, and populated when usage exists. includeUsage is ignored when usage tracking is off. */
    includeUsage?: boolean;
  };
}

export interface Intents_patchIntentsCategoryParams {
  /** Category id */
  categoryId: string;
  /** category */
  body: Schemas.IntentsCategoryPatch;
}

export interface Intents_deleteIntentsCategoryParams {
  /** Category id */
  categoryId: string;
}

export interface Intents_getIntentsCustomerintentsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** Search query value to filter results by */
    queryValue?: string;
    /** CategoryId to filter query by */
    categoryId?: string;
  };
}

export interface Intents_postIntentsCustomerintentsParams {
  /** Customer intent */
  body: Schemas.CustomerIntent;
}

export interface Intents_postIntentsCustomerintentsBulkRetrieveParams {
  /** Customer intent IDs to retrieve */
  body: Schemas.BatchGetCustomerIntentsRequest;
}

export interface Intents_getIntentsCustomerintentParams {
  /** Customer Intent id */
  customerIntentId: string;
  query?: {
    /** When usage tracking is enabled, usage is absent when includeUsage is false or omitted, empty when no usage exists, and populated when usage exists. includeUsage is ignored when usage tracking is off. */
    includeUsage?: boolean;
  };
}

export interface Intents_patchIntentsCustomerintentParams {
  /** Customer Intent id */
  customerIntentId: string;
  /** Customer intent */
  body: Schemas.CustomerIntentPatch;
}

export interface Intents_deleteIntentsCustomerintentParams {
  /** Customer Intent id */
  customerIntentId: string;
}

export interface Intents_getIntentsCustomerintentSourceintentsParams {
  /** Customer Intent id */
  customerIntentId: string;
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** Search query value to filter results by */
    queryValue?: string;
  };
}

export interface Intents_postIntentsCustomerintentSourceintentsBulkAddParams {
  /** Customer Intent id */
  customerIntentId: string;
  /** Source intents to be added */
  body: Schemas.BulkAddSourceIntentsRequest;
}

export interface Intents_postIntentsCustomerintentSourceintentsBulkRemoveParams {
  /** Customer Intent id */
  customerIntentId: string;
  /** Source intents to be removed */
  body: Schemas.BulkRemoveSourceIntentsRequest;
}

export interface Intents_getIntentsSourceintentsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** Source Type to query by. If none selected default response will be for type Segment. */
    type?: "Bot" | "Copilot" | "Digitalbot" | "Segment" | "Topic" | "Unknown";
    /** Source Id to query by. Only required for sourceType: Copilot, Bot, Digitalbot */
    sourceId?: string;
  };
}

/**
 * Intents API (17 operations).
 * Customer intent
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class IntentsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get customer intent assignments for externalContactId
   *
   * `GET /api/v2/intents/assignments/externalcontacts/{externalContactId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentAssignments:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-assignments-externalcontacts--externalContactId-
   */
  async getIntentsAssignmentsExternalcontact(params: Intents_getIntentsAssignmentsExternalcontactParams, options?: RequestOptions): Promise<Schemas.CustomerIntentAssignmentListing> {
    return this.http.request<Schemas.CustomerIntentAssignmentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/assignments/externalcontacts/{externalContactId}",
      pathParams: { externalContactId: params.externalContactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create customer intent assignment for external contact
   *
   * `POST /api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentAssignments:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-assignments-externalcontacts--externalContactId--customerintents--customerIntentId--assignment
   */
  async postIntentsAssignmentsExternalcontactCustomerintentAssignment(params: Intents_postIntentsAssignmentsExternalcontactCustomerintentAssignmentParams, options?: RequestOptions): Promise<Schemas.CustomerIntentAssignmentResponse> {
    return this.http.request<Schemas.CustomerIntentAssignmentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment",
      pathParams: { externalContactId: params.externalContactId, customerIntentId: params.customerIntentId },
      body: params.body,
    });
  }

  /**
   * Get categories
   *
   * `GET /api/v2/intents/categories`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories
   */
  async getIntentsCategories(params: Intents_getIntentsCategoriesParams = {}, options?: RequestOptions): Promise<Schemas.IntentsCategoryListing> {
    return this.http.request<Schemas.IntentsCategoryListing>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/categories",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create category
   *
   * `POST /api/v2/intents/categories`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-categories
   */
  async postIntentsCategories(params: Intents_postIntentsCategoriesParams, options?: RequestOptions): Promise<Schemas.IntentsCategory> {
    return this.http.request<Schemas.IntentsCategory>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/categories",
      body: params.body,
    });
  }

  /**
   * Get category for categoryId
   *
   * `GET /api/v2/intents/categories/{categoryId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories--categoryId-
   */
  async getIntentsCategory(params: Intents_getIntentsCategoryParams, options?: RequestOptions): Promise<Schemas.IntentsCategory> {
    return this.http.request<Schemas.IntentsCategory>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Patch category for categoryId
   *
   * `PATCH /api/v2/intents/categories/{categoryId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-categories--categoryId-
   */
  async patchIntentsCategory(params: Intents_patchIntentsCategoryParams, options?: RequestOptions): Promise<Schemas.IntentsCategory> {
    return this.http.request<Schemas.IntentsCategory>({
      ...options,
      method: "PATCH",
      path: "/api/v2/intents/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
      body: params.body,
    });
  }

  /**
   * Delete category for categoryId
   *
   * `DELETE /api/v2/intents/categories/{categoryId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-categories--categoryId-
   */
  async deleteIntentsCategory(params: Intents_deleteIntentsCategoryParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/intents/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
    });
  }

  /**
   * Get customer intents
   *
   * `GET /api/v2/intents/customerintents`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents
   */
  async getIntentsCustomerintents(params: Intents_getIntentsCustomerintentsParams = {}, options?: RequestOptions): Promise<Schemas.CustomerIntentListing> {
    return this.http.request<Schemas.CustomerIntentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/customerintents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create customer intents
   *
   * `POST /api/v2/intents/customerintents`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents
   */
  async postIntentsCustomerintents(params: Intents_postIntentsCustomerintentsParams, options?: RequestOptions): Promise<Schemas.CustomerIntentResponse> {
    return this.http.request<Schemas.CustomerIntentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/customerintents",
      body: params.body,
    });
  }

  /**
   * Get customer intents by IDs
   *
   * `POST /api/v2/intents/customerintents/bulk/retrieve`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents-bulk-retrieve
   */
  async postIntentsCustomerintentsBulkRetrieve(params: Intents_postIntentsCustomerintentsBulkRetrieveParams, options?: RequestOptions): Promise<Schemas.CustomerIntentResponse[]> {
    return this.http.request<Schemas.CustomerIntentResponse[]>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/customerintents/bulk/retrieve",
      body: params.body,
    });
  }

  /**
   * Get customer intent for customerIntentId
   *
   * `GET /api/v2/intents/customerintents/{customerIntentId}`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId-
   */
  async getIntentsCustomerintent(params: Intents_getIntentsCustomerintentParams, options?: RequestOptions): Promise<Schemas.CustomerIntentResponse> {
    return this.http.request<Schemas.CustomerIntentResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/customerintents/{customerIntentId}",
      pathParams: { customerIntentId: params.customerIntentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Patch customer intent for customerIntentId
   *
   * `PATCH /api/v2/intents/customerintents/{customerIntentId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-customerintents--customerIntentId-
   */
  async patchIntentsCustomerintent(params: Intents_patchIntentsCustomerintentParams, options?: RequestOptions): Promise<Schemas.CustomerIntentResponse> {
    return this.http.request<Schemas.CustomerIntentResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/intents/customerintents/{customerIntentId}",
      pathParams: { customerIntentId: params.customerIntentId },
      body: params.body,
    });
  }

  /**
   * Delete customer intent for customerIntentId
   *
   * `DELETE /api/v2/intents/customerintents/{customerIntentId}`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-customerintents--customerIntentId-
   */
  async deleteIntentsCustomerintent(params: Intents_deleteIntentsCustomerintentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/intents/customerintents/{customerIntentId}",
      pathParams: { customerIntentId: params.customerIntentId },
    });
  }

  /**
   * Get source intents mapped to a customer intent
   *
   * `GET /api/v2/intents/customerintents/{customerIntentId}/sourceintents`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId--sourceintents
   */
  async getIntentsCustomerintentSourceintents(params: Intents_getIntentsCustomerintentSourceintentsParams, options?: RequestOptions): Promise<Schemas.CustomerSourceIntentListing> {
    return this.http.request<Schemas.CustomerSourceIntentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/customerintents/{customerIntentId}/sourceintents",
      pathParams: { customerIntentId: params.customerIntentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Bulk add source intents to a customer intent
   *
   * `POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-add
   */
  async postIntentsCustomerintentSourceintentsBulkAdd(params: Intents_postIntentsCustomerintentSourceintentsBulkAddParams, options?: RequestOptions): Promise<Schemas.BulkSourceIntentsResponse> {
    return this.http.request<Schemas.BulkSourceIntentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add",
      pathParams: { customerIntentId: params.customerIntentId },
      body: params.body,
    });
  }

  /**
   * Bulk remove source intents mapped to a customer intent
   *
   * `POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-remove
   */
  async postIntentsCustomerintentSourceintentsBulkRemove(params: Intents_postIntentsCustomerintentSourceintentsBulkRemoveParams, options?: RequestOptions): Promise<Schemas.BulkSourceIntentsResponse> {
    return this.http.request<Schemas.BulkSourceIntentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove",
      pathParams: { customerIntentId: params.customerIntentId },
      body: params.body,
    });
  }

  /**
   * Get all mapped source intents by type. If no type selected default is type Segment
   *
   * `GET /api/v2/intents/sourceintents`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:customerIntentTaxonomy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-sourceintents
   */
  async getIntentsSourceintents(params: Intents_getIntentsSourceintentsParams = {}, options?: RequestOptions): Promise<Schemas.CustomerSourceIntentListing> {
    return this.http.request<Schemas.CustomerSourceIntentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/intents/sourceintents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
