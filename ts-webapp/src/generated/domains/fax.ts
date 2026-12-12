/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Fax (fax)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Fax_getFaxDocumentsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Fax_getFaxDocumentParams {
  /** Document ID */
  documentId: string;
}

export interface Fax_putFaxDocumentParams {
  /** Document ID */
  documentId: string;
  /** Document */
  body: Schemas.FaxDocument;
}

export interface Fax_deleteFaxDocumentParams {
  /** Document ID */
  documentId: string;
}

export interface Fax_getFaxDocumentContentParams {
  /** Document ID */
  documentId: string;
}

export interface Fax_putFaxSettingsParams {
  body?: Schemas.FaxConfig;
}

export interface Fax_getFaxFaxIdStatusParams {
  /** Fax ID of an outbound fax sent by the authenticated user only. */
  faxId: string;
}

/**
 * Fax API (9 operations).
 * @see https://developer.genesys.cloud/commdigital/fax/
 */
export class FaxApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of fax documents.
   *
   * `GET /api/v2/fax/documents`
   * OAuth Scopes: fax, fax:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents
   */
  async getFaxDocuments(params: Fax_getFaxDocumentsParams = {}, options?: RequestOptions): Promise<Schemas.FaxDocumentEntityListing> {
    return this.http.request<Schemas.FaxDocumentEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/documents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a document.
   *
   * `GET /api/v2/fax/documents/{documentId}`
   * OAuth Scopes: fax, fax:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId-
   */
  async getFaxDocument(params: Fax_getFaxDocumentParams, options?: RequestOptions): Promise<Schemas.FaxDocument> {
    return this.http.request<Schemas.FaxDocument>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/documents/{documentId}",
      pathParams: { documentId: params.documentId },
    });
  }

  /**
   * Update a fax document.
   *
   * `PUT /api/v2/fax/documents/{documentId}`
   * OAuth Scopes: fax
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-documents--documentId-
   */
  async putFaxDocument(params: Fax_putFaxDocumentParams, options?: RequestOptions): Promise<Schemas.FaxDocument> {
    return this.http.request<Schemas.FaxDocument>({
      ...options,
      method: "PUT",
      path: "/api/v2/fax/documents/{documentId}",
      pathParams: { documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Delete a fax document.
   *
   * `DELETE /api/v2/fax/documents/{documentId}`
   * OAuth Scopes: fax
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-fax-documents--documentId-
   */
  async deleteFaxDocument(params: Fax_deleteFaxDocumentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/fax/documents/{documentId}",
      pathParams: { documentId: params.documentId },
    });
  }

  /**
   * Download a fax document.
   *
   * `GET /api/v2/fax/documents/{documentId}/content`
   * OAuth Scopes: fax, fax:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId--content
   */
  async getFaxDocumentContent(params: Fax_getFaxDocumentContentParams, options?: RequestOptions): Promise<Schemas.DownloadResponse> {
    return this.http.request<Schemas.DownloadResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/documents/{documentId}/content",
      pathParams: { documentId: params.documentId },
    });
  }

  /**
   * Get organization config for given organization
   *
   * `GET /api/v2/fax/settings`
   * OAuth Scopes: fax, fax:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-settings
   */
  async getFaxSettings(options?: RequestOptions): Promise<Schemas.FaxConfig> {
    return this.http.request<Schemas.FaxConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/settings",
    });
  }

  /**
   * Update/write organization config for given organization
   *
   * `PUT /api/v2/fax/settings`
   * OAuth Scopes: fax
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-settings
   */
  async putFaxSettings(params: Fax_putFaxSettingsParams = {}, options?: RequestOptions): Promise<Schemas.FaxConfig> {
    return this.http.request<Schemas.FaxConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/fax/settings",
      body: params.body,
    });
  }

  /**
   * Get fax summary
   *
   * `GET /api/v2/fax/summary`
   * OAuth Scopes: fax, fax:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-summary
   */
  async getFaxSummary(options?: RequestOptions): Promise<Schemas.FaxSummary> {
    return this.http.request<Schemas.FaxSummary>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/summary",
    });
  }

  /**
   * Get fax status
   *
   * Retrieves status for an outbound (sent) fax. Only the authenticated user who sent the fax can fetch its status; this operation does not expose inbound or other users' faxes. When the `result` field is present on the response body, it describes the terminal outcome of **transmitting** the fax to the remote endpoint (e.g. SUCCESS or FAILURE).
   *
   * `GET /api/v2/fax/{faxId}/status`
   * OAuth Scopes: fax, fax:readonly
   * Permissions (ANY): conversation:fax:send
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax--faxId--status
   */
  async getFaxFaxIdStatus(params: Fax_getFaxFaxIdStatusParams, options?: RequestOptions): Promise<Schemas.OutboundFaxStatus> {
    return this.http.request<Schemas.OutboundFaxStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/fax/{faxId}/status",
      pathParams: { faxId: params.faxId },
    });
  }

}
