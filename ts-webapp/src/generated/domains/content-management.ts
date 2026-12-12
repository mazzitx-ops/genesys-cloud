/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Content Management (content-management)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface ContentManagement_getContentmanagementDocumentsParams {
  query: {
    /** Workspace ID */
    workspaceId: string;
    /** Name */
    name?: string;
    /** Which fields, if any, to expand. */
    expand?: ("acl" | "workspace")[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** name or dateCreated */
    sortBy?: string;
    /** ascending or descending */
    sortOrder?: string;
  };
}

export interface ContentManagement_postContentmanagementDocumentsParams {
  /** Document */
  body: Schemas.DocumentUpload;
  query?: {
    /** Copy a document within a workspace or to a new workspace. Provide a document ID as the copy source. */
    copySource?: string;
    /** Move a document to a new workspace. Provide a document ID as the move source. */
    moveSource?: string;
    /** Override any lock on the source document */
    override?: boolean;
  };
}

export interface ContentManagement_getContentmanagementDocumentParams {
  /** Document ID */
  documentId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: ("lockInfo" | "acl" | "workspace")[];
  };
}

export interface ContentManagement_postContentmanagementDocumentParams {
  /** Document ID */
  documentId: string;
  /** Document */
  body: Schemas.DocumentUpdate;
  query?: {
    /** Expand some document fields */
    expand?: "acl";
    /** Override any lock on the document */
    override?: boolean;
  };
}

export interface ContentManagement_deleteContentmanagementDocumentParams {
  /** Document ID */
  documentId: string;
  query?: {
    /** Override any lock on the document */
    override?: boolean;
  };
}

export interface ContentManagement_getContentmanagementDocumentContentParams {
  /** Document ID */
  documentId: string;
  query?: {
    /** Request how the content will be downloaded: a file attachment or inline. Default is attachment. */
    disposition?: "attachment" | "inline";
    /** The requested format for the specified document. If supported, the document will be returned in that format. Example contentType=audio/wav */
    contentType?: string;
  };
}

export interface ContentManagement_postContentmanagementDocumentContentParams {
  /** Document ID */
  documentId: string;
  /** Replace Request */
  body: Schemas.ReplaceRequest;
  query?: {
    /** Override any lock on the document */
    override?: boolean;
  };
}

export interface ContentManagement_getContentmanagementQueryParams {
  query: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** name or dateCreated */
    sortBy?: string;
    /** ascending or descending */
    sortOrder?: string;
    /** Phrase tokens are ANDed together over all searchable fields */
    queryPhrase: string;
    /** Which fields, if any, to expand. */
    expand?: ("acl" | "workspace")[];
  };
}

export interface ContentManagement_postContentmanagementQueryParams {
  /** Allows for a filtered query returning facet information */
  body: Schemas.QueryRequest;
  query?: {
    /** Expand some document fields */
    expand?: "acl" | "workspace";
  };
}

export interface ContentManagement_getContentmanagementSecurityprofileParams {
  /** Security Profile Id */
  securityProfileId: string;
}

export interface ContentManagement_getContentmanagementSharedSharedIdParams {
  /** Shared ID */
  sharedId: string;
  query?: {
    /** Request how the share content will be downloaded: attached as a file or inline. Default is attachment. */
    disposition?: "attachment" | "inline" | "none";
    /** The requested format for the specified document. If supported, the document will be returned in that format. Example contentType=audio/wav */
    contentType?: string;
    /** Expand some document fields */
    expand?: "document.acl";
  };
}

export interface ContentManagement_getContentmanagementSharesParams {
  query?: {
    /** Filters the shares returned to only the entity specified by the value of this parameter. */
    entityId?: string;
    /** Which fields, if any, to expand. */
    expand?: "member"[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface ContentManagement_postContentmanagementSharesParams {
  /** CreateShareRequest - entity id and type and a single member or list of members are required */
  body: Schemas.CreateShareRequest;
}

export interface ContentManagement_getContentmanagementShareParams {
  /** Share ID */
  shareId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "member"[];
  };
}

export interface ContentManagement_deleteContentmanagementShareParams {
  /** Share ID */
  shareId: string;
}

export interface ContentManagement_getContentmanagementStatusParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface ContentManagement_getContentmanagementStatusStatusIdParams {
  /** Status ID */
  statusId: string;
}

export interface ContentManagement_deleteContentmanagementStatusStatusIdParams {
  /** Status ID */
  statusId: string;
}

export interface ContentManagement_getContentmanagementWorkspacesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Requested access level. */
    access?: ("content" | "admin" | "document:create" | "document:viewContent" | "document:viewMetadata" | "document:download" | "document:delete" | "document:update" | "document:share" | "document:shareView" | "document:email" | "document:print" | "document:auditView" | "document:replace" | "document:tag" | "tag:create" | "tag:view" | "tag:update" | "tag:apply" | "tag:remove" | "tag:delete")[];
    /** Which fields, if any, to expand. */
    expand?: ("summary" | "acl")[];
  };
}

export interface ContentManagement_postContentmanagementWorkspacesParams {
  /** Workspace */
  body: Schemas.WorkspaceCreate;
}

export interface ContentManagement_getContentmanagementWorkspaceParams {
  /** Workspace ID */
  workspaceId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: ("summary" | "acl")[];
  };
}

export interface ContentManagement_putContentmanagementWorkspaceParams {
  /** Workspace ID */
  workspaceId: string;
  /** Workspace */
  body: Schemas.Workspace;
}

export interface ContentManagement_deleteContentmanagementWorkspaceParams {
  /** Workspace ID */
  workspaceId: string;
  query?: {
    /** New location for objects in deleted workspace. */
    moveChildrenToWorkspaceId?: string;
  };
}

export interface ContentManagement_getContentmanagementWorkspaceDocumentsParams {
  /** Workspace ID */
  workspaceId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: ("acl" | "workspace")[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** name or dateCreated */
    sortBy?: string;
    /** ascending or descending */
    sortOrder?: string;
  };
}

export interface ContentManagement_getContentmanagementWorkspaceMembersParams {
  /** Workspace ID */
  workspaceId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Which fields, if any, to expand. */
    expand?: "member"[];
  };
}

export interface ContentManagement_getContentmanagementWorkspaceMemberParams {
  /** Workspace ID */
  workspaceId: string;
  /** Member ID */
  memberId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "member"[];
  };
}

export interface ContentManagement_putContentmanagementWorkspaceMemberParams {
  /** Workspace ID */
  workspaceId: string;
  /** Member ID */
  memberId: string;
  /** Workspace Member */
  body: Schemas.WorkspaceMember;
}

export interface ContentManagement_deleteContentmanagementWorkspaceMemberParams {
  /** Workspace ID */
  workspaceId: string;
  /** Member ID */
  memberId: string;
}

export interface ContentManagement_getContentmanagementWorkspaceTagvaluesParams {
  /** Workspace ID */
  workspaceId: string;
  query?: {
    /** filter the list of tags returned */
    value?: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Which fields, if any, to expand. */
    expand?: "acl"[];
  };
}

export interface ContentManagement_postContentmanagementWorkspaceTagvaluesParams {
  /** Workspace ID */
  workspaceId: string;
  /** tag */
  body: Schemas.TagValue;
}

export interface ContentManagement_postContentmanagementWorkspaceTagvaluesQueryParams {
  /** Workspace ID */
  workspaceId: string;
  /** query */
  body: Schemas.TagQueryRequest;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "acl"[];
  };
}

export interface ContentManagement_getContentmanagementWorkspaceTagvalueParams {
  /** Workspace ID */
  workspaceId: string;
  /** Tag ID */
  tagId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "acl"[];
  };
}

export interface ContentManagement_putContentmanagementWorkspaceTagvalueParams {
  /** Workspace ID */
  workspaceId: string;
  /** Tag ID */
  tagId: string;
  /** Workspace */
  body: Schemas.TagValue;
}

export interface ContentManagement_deleteContentmanagementWorkspaceTagvalueParams {
  /** Workspace ID */
  workspaceId: string;
  /** Tag ID */
  tagId: string;
}

/**
 * Content Management API (36 operations).
 * @see https://developer.genesys.cloud/analyticsdatamanagement/contentmanagement/contentmanagement-apis
 */
export class ContentManagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of documents.
   *
   * `GET /api/v2/contentmanagement/documents`
   * OAuth Scopes: content-management, content-management:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents
   */
  async getContentmanagementDocuments(params: ContentManagement_getContentmanagementDocumentsParams, options?: RequestOptions): Promise<Schemas.DocumentEntityListing> {
    return this.http.request<Schemas.DocumentEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/documents",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Add a document.
   *
   * `POST /api/v2/contentmanagement/documents`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents
   */
  async postContentmanagementDocuments(params: ContentManagement_postContentmanagementDocumentsParams, options?: RequestOptions): Promise<Schemas.Document> {
    return this.http.request<Schemas.Document>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/documents",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a document.
   *
   * `GET /api/v2/contentmanagement/documents/{documentId}`
   * OAuth Scopes: content-management, content-management:readonly
   * Permissions (ANY): content_management_user
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId-
   */
  async getContentmanagementDocument(params: ContentManagement_getContentmanagementDocumentParams, options?: RequestOptions): Promise<Schemas.Document> {
    return this.http.request<Schemas.Document>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/documents/{documentId}",
      pathParams: { documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a document.
   *
   * `POST /api/v2/contentmanagement/documents/{documentId}`
   * OAuth Scopes: content-management
   * Permissions (ANY): content_management_user
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId-
   */
  async postContentmanagementDocument(params: ContentManagement_postContentmanagementDocumentParams, options?: RequestOptions): Promise<Schemas.Document> {
    return this.http.request<Schemas.Document>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/documents/{documentId}",
      pathParams: { documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete a document.
   *
   * `DELETE /api/v2/contentmanagement/documents/{documentId}`
   * OAuth Scopes: content-management
   * Permissions (ANY): content_management_user
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-documents--documentId-
   */
  async deleteContentmanagementDocument(params: ContentManagement_deleteContentmanagementDocumentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/documents/{documentId}",
      pathParams: { documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Download a document.
   *
   * `GET /api/v2/contentmanagement/documents/{documentId}/content`
   * OAuth Scopes: content-management, content-management:readonly
   * Permissions (ANY): content_management_user
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId--content
   */
  async getContentmanagementDocumentContent(params: ContentManagement_getContentmanagementDocumentContentParams, options?: RequestOptions): Promise<Schemas.DownloadResponse | void> {
    return this.http.request<Schemas.DownloadResponse | void>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/documents/{documentId}/content",
      pathParams: { documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Replace the contents of a document.
   *
   * `POST /api/v2/contentmanagement/documents/{documentId}/content`
   * OAuth Scopes: content-management
   * Permissions (ANY): content_management_user
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId--content
   */
  async postContentmanagementDocumentContent(params: ContentManagement_postContentmanagementDocumentContentParams, options?: RequestOptions): Promise<Schemas.ReplaceResponse> {
    return this.http.request<Schemas.ReplaceResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/documents/{documentId}/content",
      pathParams: { documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query content
   *
   * `GET /api/v2/contentmanagement/query`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-query
   */
  async getContentmanagementQuery(params: ContentManagement_getContentmanagementQueryParams, options?: RequestOptions): Promise<Schemas.QueryResults> {
    return this.http.request<Schemas.QueryResults>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query content
   *
   * `POST /api/v2/contentmanagement/query`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-query
   */
  async postContentmanagementQuery(params: ContentManagement_postContentmanagementQueryParams, options?: RequestOptions): Promise<Schemas.QueryResults> {
    return this.http.request<Schemas.QueryResults>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a List of Security Profiles
   *
   * `GET /api/v2/contentmanagement/securityprofiles`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles
   */
  async getContentmanagementSecurityprofiles(options?: RequestOptions): Promise<Schemas.SecurityProfileEntityListing> {
    return this.http.request<Schemas.SecurityProfileEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/securityprofiles",
    });
  }

  /**
   * Get a Security Profile
   *
   * `GET /api/v2/contentmanagement/securityprofiles/{securityProfileId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles--securityProfileId-
   */
  async getContentmanagementSecurityprofile(params: ContentManagement_getContentmanagementSecurityprofileParams, options?: RequestOptions): Promise<Schemas.SecurityProfile> {
    return this.http.request<Schemas.SecurityProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/securityprofiles/{securityProfileId}",
      pathParams: { securityProfileId: params.securityProfileId },
    });
  }

  /**
   * Get shared documents. Securely download a shared document.
   *
   * This method requires the download sharing URI obtained in the get document response (downloadSharingUri). Documents may be shared between users in the same workspace. Documents may also be shared between any user by creating a content management share.
   *
   * `GET /api/v2/contentmanagement/shared/{sharedId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shared--sharedId-
   */
  async getContentmanagementSharedSharedId(params: ContentManagement_getContentmanagementSharedSharedIdParams, options?: RequestOptions): Promise<Schemas.SharedResponse | void> {
    return this.http.request<Schemas.SharedResponse | void>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/shared/{sharedId}",
      pathParams: { sharedId: params.sharedId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gets a list of shares.  You must specify at least one filter (e.g. entityId).
   *
   * Failing to specify a filter will return 400.
   *
   * `GET /api/v2/contentmanagement/shares`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares
   */
  async getContentmanagementShares(params: ContentManagement_getContentmanagementSharesParams = {}, options?: RequestOptions): Promise<Schemas.ShareEntityListing> {
    return this.http.request<Schemas.ShareEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/shares",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a new share or updates an existing share if the entity has already been shared
   *
   * `POST /api/v2/contentmanagement/shares`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-shares
   */
  async postContentmanagementShares(params: ContentManagement_postContentmanagementSharesParams, options?: RequestOptions): Promise<Schemas.CreateShareResponse> {
    return this.http.request<Schemas.CreateShareResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/shares",
      body: params.body,
    });
  }

  /**
   * Retrieve details about an existing share.
   *
   * `GET /api/v2/contentmanagement/shares/{shareId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares--shareId-
   */
  async getContentmanagementShare(params: ContentManagement_getContentmanagementShareParams, options?: RequestOptions): Promise<Schemas.Share> {
    return this.http.request<Schemas.Share>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/shares/{shareId}",
      pathParams: { shareId: params.shareId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Deletes an existing share.
   *
   * This revokes sharing rights specified in the share record
   *
   * `DELETE /api/v2/contentmanagement/shares/{shareId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-shares--shareId-
   */
  async deleteContentmanagementShare(params: ContentManagement_deleteContentmanagementShareParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/shares/{shareId}",
      pathParams: { shareId: params.shareId },
    });
  }

  /**
   * Get a list of statuses for pending operations
   *
   * `GET /api/v2/contentmanagement/status`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status
   */
  async getContentmanagementStatus(params: ContentManagement_getContentmanagementStatusParams = {}, options?: RequestOptions): Promise<Schemas.CommandStatusEntityListing> {
    return this.http.request<Schemas.CommandStatusEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/status",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a status.
   *
   * `GET /api/v2/contentmanagement/status/{statusId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status--statusId-
   */
  async getContentmanagementStatusStatusId(params: ContentManagement_getContentmanagementStatusStatusIdParams, options?: RequestOptions): Promise<Schemas.CommandStatus> {
    return this.http.request<Schemas.CommandStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/status/{statusId}",
      pathParams: { statusId: params.statusId },
    });
  }

  /**
   * Cancel the command for this status
   *
   * `DELETE /api/v2/contentmanagement/status/{statusId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-status--statusId-
   */
  async deleteContentmanagementStatusStatusId(params: ContentManagement_deleteContentmanagementStatusStatusIdParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/status/{statusId}",
      pathParams: { statusId: params.statusId },
    });
  }

  /**
   * Get usage details.
   *
   * `GET /api/v2/contentmanagement/usage`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-usage
   */
  async getContentmanagementUsage(options?: RequestOptions): Promise<Schemas.Usage> {
    return this.http.request<Schemas.Usage>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/usage",
    });
  }

  /**
   * Get a list of workspaces.
   *
   * Specifying 'content' access will return all workspaces the user has document access to, while 'admin' access will return all group workspaces the user has administrative rights to.
   *
   * `GET /api/v2/contentmanagement/workspaces`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces
   */
  async getContentmanagementWorkspaces(params: ContentManagement_getContentmanagementWorkspacesParams = {}, options?: RequestOptions): Promise<Schemas.WorkspaceEntityListing> {
    return this.http.request<Schemas.WorkspaceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { access: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a group workspace
   *
   * `POST /api/v2/contentmanagement/workspaces`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces
   */
  async postContentmanagementWorkspaces(params: ContentManagement_postContentmanagementWorkspacesParams, options?: RequestOptions): Promise<Schemas.Workspace> {
    return this.http.request<Schemas.Workspace>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/workspaces",
      body: params.body,
    });
  }

  /**
   * Get a workspace.
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId-
   */
  async getContentmanagementWorkspace(params: ContentManagement_getContentmanagementWorkspaceParams, options?: RequestOptions): Promise<Schemas.Workspace> {
    return this.http.request<Schemas.Workspace>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a workspace
   *
   * `PUT /api/v2/contentmanagement/workspaces/{workspaceId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId-
   */
  async putContentmanagementWorkspace(params: ContentManagement_putContentmanagementWorkspaceParams, options?: RequestOptions): Promise<Schemas.Workspace> {
    return this.http.request<Schemas.Workspace>({
      ...options,
      method: "PUT",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}",
      pathParams: { workspaceId: params.workspaceId },
      body: params.body,
    });
  }

  /**
   * Delete a workspace
   *
   * `DELETE /api/v2/contentmanagement/workspaces/{workspaceId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId-
   */
  async deleteContentmanagementWorkspace(params: ContentManagement_deleteContentmanagementWorkspaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of documents.
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}/documents`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--documents
   */
  async getContentmanagementWorkspaceDocuments(params: ContentManagement_getContentmanagementWorkspaceDocumentsParams, options?: RequestOptions): Promise<Schemas.DocumentEntityListing> {
    return this.http.request<Schemas.DocumentEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/documents",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a list workspace members
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}/members`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members
   */
  async getContentmanagementWorkspaceMembers(params: ContentManagement_getContentmanagementWorkspaceMembersParams, options?: RequestOptions): Promise<Schemas.WorkspaceMemberEntityListing> {
    return this.http.request<Schemas.WorkspaceMemberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/members",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a workspace member
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
   */
  async getContentmanagementWorkspaceMember(params: ContentManagement_getContentmanagementWorkspaceMemberParams, options?: RequestOptions): Promise<Schemas.WorkspaceMember> {
    return this.http.request<Schemas.WorkspaceMember>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}",
      pathParams: { workspaceId: params.workspaceId, memberId: params.memberId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Add a member to a workspace
   *
   * `PUT /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
   */
  async putContentmanagementWorkspaceMember(params: ContentManagement_putContentmanagementWorkspaceMemberParams, options?: RequestOptions): Promise<Schemas.WorkspaceMember> {
    return this.http.request<Schemas.WorkspaceMember>({
      ...options,
      method: "PUT",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}",
      pathParams: { workspaceId: params.workspaceId, memberId: params.memberId },
      body: params.body,
    });
  }

  /**
   * Delete a member from a workspace
   *
   * `DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
   */
  async deleteContentmanagementWorkspaceMember(params: ContentManagement_deleteContentmanagementWorkspaceMemberParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}",
      pathParams: { workspaceId: params.workspaceId, memberId: params.memberId },
    });
  }

  /**
   * Get a list of workspace tags
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
   */
  async getContentmanagementWorkspaceTagvalues(params: ContentManagement_getContentmanagementWorkspaceTagvaluesParams, options?: RequestOptions): Promise<Schemas.TagValueEntityListing> {
    return this.http.request<Schemas.TagValueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a workspace tag
   *
   * `POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
   */
  async postContentmanagementWorkspaceTagvalues(params: ContentManagement_postContentmanagementWorkspaceTagvaluesParams, options?: RequestOptions): Promise<Schemas.TagValue> {
    return this.http.request<Schemas.TagValue>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues",
      pathParams: { workspaceId: params.workspaceId },
      body: params.body,
    });
  }

  /**
   * Perform a prefix query on tags in the workspace
   *
   * `POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues-query
   */
  async postContentmanagementWorkspaceTagvaluesQuery(params: ContentManagement_postContentmanagementWorkspaceTagvaluesQueryParams, options?: RequestOptions): Promise<Schemas.TagValueEntityListing> {
    return this.http.request<Schemas.TagValueEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query",
      pathParams: { workspaceId: params.workspaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Get a workspace tag
   *
   * `GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}`
   * OAuth Scopes: content-management, content-management:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
   */
  async getContentmanagementWorkspaceTagvalue(params: ContentManagement_getContentmanagementWorkspaceTagvalueParams, options?: RequestOptions): Promise<Schemas.TagValue> {
    return this.http.request<Schemas.TagValue>({
      ...options,
      method: "GET",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}",
      pathParams: { workspaceId: params.workspaceId, tagId: params.tagId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a workspace tag. Will update all documents with the new tag value.
   *
   * `PUT /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
   */
  async putContentmanagementWorkspaceTagvalue(params: ContentManagement_putContentmanagementWorkspaceTagvalueParams, options?: RequestOptions): Promise<Schemas.TagValue | void> {
    return this.http.request<Schemas.TagValue | void>({
      ...options,
      method: "PUT",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}",
      pathParams: { workspaceId: params.workspaceId, tagId: params.tagId },
      body: params.body,
    });
  }

  /**
   * Delete workspace tag
   *
   * Delete a tag from a workspace. Will remove this tag from all documents.
   *
   * `DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}`
   * OAuth Scopes: content-management
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
   */
  async deleteContentmanagementWorkspaceTagvalue(params: ContentManagement_deleteContentmanagementWorkspaceTagvalueParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}",
      pathParams: { workspaceId: params.workspaceId, tagId: params.tagId },
    });
  }

}
