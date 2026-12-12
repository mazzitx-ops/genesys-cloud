/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Conversations (conversations)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Conversations_postAnalyticsConversationsActivityQueryParams {
  /** query */
  body: Schemas.ConversationActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Conversations_postAnalyticsConversationsAggregatesJobsParams {
  /** query */
  body: Schemas.ConversationAsyncAggregationQuery;
}

export interface Conversations_getAnalyticsConversationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Conversations_deleteAnalyticsConversationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Conversations_getAnalyticsConversationsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Conversations_postAnalyticsConversationsAggregatesQueryParams {
  /** query */
  body: Schemas.ConversationAggregationQuery;
}

export interface Conversations_getAnalyticsConversationsDetailsParams {
  query?: {
    /** Comma-separated conversation ids */
    id?: string[];
  };
}

export interface Conversations_postAnalyticsConversationsDetailsJobsParams {
  /** query */
  body: Schemas.AsyncConversationQuery;
}

export interface Conversations_getAnalyticsConversationsDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Conversations_deleteAnalyticsConversationsDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Conversations_getAnalyticsConversationsDetailsJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** The desired maximum number of results */
    pageSize?: number;
  };
}

export interface Conversations_postAnalyticsConversationsDetailsQueryParams {
  /** query */
  body: Schemas.ConversationQuery;
}

export interface Conversations_getAnalyticsConversationDetailsParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_postAnalyticsConversationDetailsPropertiesParams {
  /** conversationId */
  conversationId: string;
  /** request */
  body: Schemas.PropertyIndexRequest;
}

export interface Conversations_getConversationsParams {
  query?: {
    /** Call or Chat communication filtering */
    communicationType?: string;
  };
}

export interface Conversations_patchConversationsAftercallworkConversationIdParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** AfterCallWorkUpdate */
  body: Schemas.AfterCallWorkUpdate;
}

export interface Conversations_postConversationsCallbacksParams {
  /** Callback */
  body: Schemas.CreateCallbackCommand;
}

export interface Conversations_patchConversationsCallbacksParams {
  /** PatchCallbackRequest */
  body: Schemas.PatchCallbackRequest;
}

export interface Conversations_postConversationsCallbacksBulkDisconnectParams {
  /** BulkCallbackDisconnectRequest */
  body: Schemas.BulkCallbackDisconnectRequest;
}

export interface Conversations_postConversationsCallbacksBulkUpdateParams {
  /** BulkCallbackPatchRequest */
  body: Schemas.BulkCallbackPatchRequest;
}

export interface Conversations_getConversationsCallbackParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_patchConversationsCallbackParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_patchConversationsCallbackParticipantParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsCallbackParticipantAttributesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Attributes */
  body: Schemas.ParticipantAttributes;
}

export interface Conversations_patchConversationsCallbackParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_getConversationsCallbackParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsCallbackParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_postConversationsCallbackParticipantReplaceParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferRequest;
}

export interface Conversations_getConversationsCallbackParticipantWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationsCallbackParticipantWrapupcodesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_putConversationsCallbackRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_postConversationsCallsParams {
  /** Call request */
  body: Schemas.CreateCallRequest;
}

export interface Conversations_getConversationsCallsHistoryParams {
  query?: {
    /** Page size, maximum 50 */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Interval string; format is ISO-8601. Separate start and end times with forward slash '/' */
    interval?: string;
    /** Which fields, if any, to expand. */
    expand?: ("externalorganization" | "externalcontact" | "user" | "queue" | "group")[];
  };
}

export interface Conversations_postConversationsCallsUserUserIdParams {
  /** userId */
  userId: string;
  /** Call request */
  body: Schemas.CreateCallRequest;
}

export interface Conversations_getConversationsCallParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_postConversationsCallParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.CallCommand;
}

export interface Conversations_patchConversationsCallParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_patchConversationsCallConferenceParams {
  /** conversationId */
  conversationId: string;
  /** UpdateConferenceRequest */
  body: Schemas.UpdateConferenceRequest;
}

export interface Conversations_postConversationsCallParticipantsParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_postConversationsCallParticipantsUserUserIdParams {
  /** conversationId */
  conversationId: string;
  /** userId */
  userId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_patchConversationsCallParticipantParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Participant request */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsCallParticipantAttributesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Participant attributes */
  body: Schemas.ParticipantAttributes;
}

export interface Conversations_postConversationsCallParticipantBargeParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_postConversationsCallParticipantCoachParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_patchConversationsCallParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsCallParticipantCommunicationPostflowactionParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Action */
  body?: Schemas.MandatoryPostCallActionInput;
}

export interface Conversations_deleteConversationsCallParticipantCommunicationPostflowactionParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
}

export interface Conversations_postConversationsCallParticipantCommunicationSummariesParams {
  /** Conversation ID */
  conversationId: string;
  /** Participant ID */
  participantId: string;
  /** Communication ID */
  communicationId: string;
  /** On-demand summary request */
  body?: Schemas.OnDemandConversationSummaryRequest;
}

export interface Conversations_putConversationsCallParticipantCommunicationUuidataParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** UUIData Request */
  body: Schemas.SetUuiDataRequest;
}

export interface Conversations_getConversationsCallParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsCallParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_postConversationsCallParticipantConsultParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination address & initial speak to */
  body: Schemas.ConsultTransfer;
}

export interface Conversations_patchConversationsCallParticipantConsultParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** new speak to */
  body: Schemas.ConsultTransferUpdate;
}

export interface Conversations_deleteConversationsCallParticipantConsultParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_postConversationsCallParticipantConsultAgentParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination agent & initial speak to */
  body: Schemas.ConsultTransferToAgent;
}

export interface Conversations_postConversationsCallParticipantConsultContactExternalParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination address & initial speak to */
  body: Schemas.ConsultTransferToExternalContact;
}

export interface Conversations_postConversationsCallParticipantConsultExternalParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination address & initial speak to */
  body: Schemas.ConsultTransferToExternal;
}

export interface Conversations_postConversationsCallParticipantConsultQueueParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination queue & initial speak to */
  body: Schemas.ConsultTransferToQueue;
}

export interface Conversations_postConversationsCallParticipantMonitorParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_postConversationsCallParticipantReplaceParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferRequest;
}

export interface Conversations_postConversationsCallParticipantSnippetRecordParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** snippetRecordingRequest */
  body: Schemas.SnippetRecordingRequest;
}

export interface Conversations_patchConversationsCallParticipantUserUserIdParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** userId */
  userId: string;
  /** Participant request */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_postConversationsCallParticipantVoiceConsultParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Destination address & initial speak to */
  body: Schemas.ConsultTransferToAddress;
}

export interface Conversations_getConversationsCallParticipantWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationsCallParticipantWrapupcodesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_putConversationsCallRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_getConversationsCobrowsesessionParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_patchConversationsCobrowsesessionParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_patchConversationsCobrowsesessionParticipantParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  body?: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsCobrowsesessionParticipantAttributesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  body?: Schemas.ParticipantAttributes;
}

export interface Conversations_patchConversationsCobrowsesessionParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_getConversationsCobrowsesessionParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsCobrowsesessionParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_postConversationsCobrowsesessionParticipantReplaceParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  body?: Schemas.TransferRequest;
}

export interface Conversations_getConversationsCobrowsesessionParticipantWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationsCobrowsesessionParticipantWrapupcodesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_putConversationsCobrowsesessionRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_postConversationsCustomattributesSchemasParams {
  /** Schema create request body */
  body: Schemas.ConversationJsonSchemaRequest;
}

export interface Conversations_getConversationsCustomattributesSchemasCoretypeParams {
  /** Name of the core type */
  coreTypeName: string;
}

export interface Conversations_getConversationsCustomattributesSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface Conversations_putConversationsCustomattributesSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Schema update request body */
  body: Schemas.ConversationSchemaUpdateRequest;
}

export interface Conversations_getConversationsCustomattributesSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface Conversations_getConversationsCustomattributesSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface Conversations_postConversationsCustomattributesSearchParams {
  /** Search request options */
  body: Schemas.ConversationCustomAttributesSearchRequest;
}

export interface Conversations_postConversationsEmailsParams {
  /** Create email request */
  body: Schemas.CreateEmailRequest;
}

export interface Conversations_postConversationsEmailsAgentlessParams {
  /** Create agentless email request */
  body: Schemas.AgentlessEmailSendRequestDto;
}

export interface Conversations_getConversationsEmailParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_patchConversationsEmailParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_postConversationsEmailDraftParams {
  /** conversationId */
  conversationId: string;
  /** Create Draft Request */
  body?: Schemas.CreateDraftRequest;
}

export interface Conversations_patchConversationsEmailDraftParams {
  /** conversationId */
  conversationId: string;
  /** Patch Draft Request */
  body: Schemas.PatchDraftRequest;
}

export interface Conversations_deleteConversationsEmailDraftParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_postConversationsEmailInboundmessagesParams {
  /** conversationId */
  conversationId: string;
  /** Send external email reply */
  body: Schemas.InboundMessageRequest;
}

export interface Conversations_getConversationsEmailMessagesParams {
  /** conversationId */
  conversationId: string;
  query?: {
    /** Whether to include Agentless 'api' type of messages, on stitched conversations. If you provide a conversationId in the agentless email request (/api/v2/conversations/emails/agentless) that matches an existing conversation, then that's a stitched agentless message. */
    includeAgentlessStitchedMessages?: boolean;
  };
}

export interface Conversations_postConversationsEmailMessagesParams {
  /** conversationId */
  conversationId: string;
  /** Reply */
  body: Schemas.EmailMessage;
}

export interface Conversations_getConversationsEmailMessagesDraftParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_putConversationsEmailMessagesDraftParams {
  /** conversationId */
  conversationId: string;
  /** Draft */
  body: Schemas.EmailMessage;
}

export interface Conversations_patchConversationsEmailMessagesDraftParams {
  /** conversationId */
  conversationId: string;
  /** Draft Manipulation Request */
  body?: Schemas.DraftManipulationRequest;
  query?: {
    /** autoFill */
    autoFill?: boolean;
    /** discard */
    discard?: boolean;
  };
}

export interface Conversations_postConversationsEmailMessagesDraftAttachmentsCopyParams {
  /** conversationId */
  conversationId: string;
  /** Copy Attachment Request */
  body: Schemas.CopyAttachmentsRequest;
}

export interface Conversations_postConversationsEmailMessagesDraftAttachmentsUploadsParams {
  /** conversationId */
  conversationId: string;
  /** Create attachment pre-signed URL request */
  body: Schemas.UploadAttachmentRequest;
}

export interface Conversations_deleteConversationsEmailMessagesDraftAttachmentParams {
  /** conversationId */
  conversationId: string;
  /** attachmentId */
  attachmentId: string;
}

export interface Conversations_getConversationsEmailMessageParams {
  /** conversationId */
  conversationId: string;
  /** messageId */
  messageId: string;
}

export interface Conversations_patchConversationsEmailParticipantParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Update request */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsEmailParticipantAttributesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Participant attributes */
  body: Schemas.ParticipantAttributes;
}

export interface Conversations_patchConversationsEmailParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_getConversationsEmailParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsEmailParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_patchConversationsEmailParticipantParkingstateParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Parking update request */
  body: Schemas.ParkingStateRequest;
}

export interface Conversations_postConversationsEmailParticipantReplaceParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferRequest;
}

export interface Conversations_getConversationsEmailParticipantWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationsEmailParticipantWrapupcodesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_postConversationsEmailReconnectParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_putConversationsEmailRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_getConversationsEmailSettingsParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_postConversationsEmailSummariesParams {
  /** Conversation ID */
  conversationId: string;
  /** On-demand summary request */
  body?: Schemas.OnDemandConversationSummaryRequest;
}

export interface Conversations_postConversationsFaxesParams {
  /** Fax */
  body: Schemas.FaxSendRequest;
}

export interface Conversations_getConversationsInternalmessageParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_postConversationsKeyconfigurationsParams {
  /** Encryption Configuration */
  body: Schemas.ConversationEncryptionConfiguration;
}

export interface Conversations_postConversationsKeyconfigurationsValidateParams {
  /** Encryption Configuration */
  body: Schemas.ConversationEncryptionConfiguration;
}

export interface Conversations_getConversationsKeyconfigurationParams {
  /** Key Configurations Id */
  keyconfigurationsId: string;
}

export interface Conversations_putConversationsKeyconfigurationParams {
  /** Key Configurations Id */
  keyconfigurationsId: string;
  /** Encryption key configuration metadata */
  body: Schemas.ConversationEncryptionConfiguration;
}

export interface Conversations_postConversationsMessagesParams {
  /** Create outbound messaging conversation */
  body: Schemas.CreateOutboundMessagingConversationRequest;
}

export interface Conversations_postConversationsMessagesAgentlessParams {
  /** Create agentless outbound messaging request */
  body: Schemas.SendAgentlessOutboundMessageRequest;
}

export interface Conversations_getConversationsMessagesCachedmediaParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** URL to search for */
    url?: string;
  };
}

export interface Conversations_getConversationsMessagesCachedmediaCachedMediaItemIdParams {
  /** cachedMediaItemId */
  cachedMediaItemId: string;
}

export interface Conversations_deleteConversationsMessagesCachedmediaCachedMediaItemIdParams {
  /** cachedMediaItemId */
  cachedMediaItemId: string;
}

export interface Conversations_postConversationsMessagesInboundOpenParams {
  /** NormalizedMessage */
  body: Schemas.OpenNormalizedMessage;
}

export interface Conversations_getConversationsMessageParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_patchConversationsMessageParams {
  /** conversationId */
  conversationId: string;
  /** Conversation */
  body: Schemas.Conversation;
}

export interface Conversations_postConversationsMessageCommunicationMessagesParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** Message */
  body: Schemas.AdditionalMessage;
}

export interface Conversations_getConversationsMessageCommunicationMessagesMediaParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** The status on which to filter the response. */
    status?: "uploading" | "valid" | "invalid";
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Conversations_postConversationsMessageCommunicationMessagesMediaUploadsParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** request */
  body: Schemas.UploadMediaRequest;
}

export interface Conversations_getConversationsMessageCommunicationMessagesMediaMediaIdParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** mediaId */
  mediaId: string;
}

export interface Conversations_postConversationsMessageCommunicationSocialmediaMessagesParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** Message */
  body: Schemas.AdditionalSocialMediaMessage;
}

export interface Conversations_postConversationsMessageCommunicationTypingParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** MessageTypingEvent */
  body: Schemas.MessageTypingEventRequest;
}

export interface Conversations_postConversationsMessageMessagesBulkParams {
  conversationId: string;
  /** messageIds */
  body?: string[];
}

export interface Conversations_getConversationsMessageMessageParams {
  /** conversationId */
  conversationId: string;
  /** messageId */
  messageId: string;
}

export interface Conversations_patchConversationsMessageParticipantParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  body?: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationsMessageParticipantAttributesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  body?: Schemas.ParticipantAttributes;
}

export interface Conversations_patchConversationsMessageParticipantCommunicationParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Participant */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_postConversationsMessageParticipantCommunicationSummariesParams {
  /** Conversation ID */
  conversationId: string;
  /** Participant ID */
  participantId: string;
  /** Communication ID */
  communicationId: string;
  /** On-demand summary request */
  body?: Schemas.OnDemandConversationSummaryRequest;
}

export interface Conversations_getConversationsMessageParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsMessageParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_postConversationsMessageParticipantMonitorParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_patchConversationsMessageParticipantParkingstateParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Parking update request */
  body: Schemas.ParkingStateRequest;
}

export interface Conversations_postConversationsMessageParticipantReplaceParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferRequest;
}

export interface Conversations_postConversationsMessageParticipantTakeoverParams {
  /** The id of the conversation being taken over */
  conversationId: string;
  /** The id of the participant being taken over. */
  participantId: string;
}

export interface Conversations_getConversationsMessageParticipantWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationsMessageParticipantWrapupcodesParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
}

export interface Conversations_putConversationsMessageRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_postConversationsMessageInboundOpenEventParams {
  /** integrationId */
  integrationId: string;
  /** NormalizedMessage */
  body: Schemas.OpenInboundNormalizedEvent;
}

export interface Conversations_postConversationsMessageInboundOpenMessageParams {
  /** integrationId */
  integrationId: string;
  /** NormalizedMessage */
  body: Schemas.OpenInboundNormalizedMessage;
  query?: {
    /** Indicates whether or not to prefetch conversationId */
    prefetchConversationId?: boolean;
  };
}

export interface Conversations_postConversationsMessageInboundOpenReceiptParams {
  /** integrationId */
  integrationId: string;
  /** NormalizedMessage */
  body: Schemas.OpenInboundNormalizedReceipt;
}

export interface Conversations_postConversationsMessageInboundOpenStructuredResponseParams {
  /** integrationId */
  integrationId: string;
  /** OpenInboundStructuredResponseMessage */
  body: Schemas.OpenInboundStructuredResponseMessage;
}

export interface Conversations_getConversationsMessageDetailsParams {
  /** messageId */
  messageId: string;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** IdentityResolutionConfig */
  body: Schemas.AppleIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** IdentityResolutionConfig */
  body: Schemas.FacebookIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** IdentityResolutionConfig */
  body: Schemas.InstagramIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  body: Schemas.OpenMessagingIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationIdParams {
  /** Integration Id */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationIdParams {
  /** Integration Id */
  integrationId: string;
  /** IdentityResolutionConfig */
  body: Schemas.TwitterIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_putConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  body: Schemas.WhatsAppIdentityResolutionConfig;
}

export interface Conversations_getConversationsMessagingIntegrationsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: ("supportedContent" | "messagingSetting" | "identityresolution")[];
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_getConversationsMessagingIntegrationsAppleParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsAppleParams {
  /** AppleIntegrationRequest */
  body: Schemas.AppleIntegrationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsAppleIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsAppleIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** AppleIntegrationUpdateRequest */
  body: Schemas.AppleIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsAppleIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationsFacebookParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsFacebookParams {
  /** FacebookIntegrationRequest */
  body: Schemas.FacebookIntegrationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsFacebookIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsFacebookIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** FacebookIntegrationUpdateRequest */
  body: Schemas.FacebookIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsFacebookIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationsInstagramParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsInstagramParams {
  /** InstagramIntegrationRequest */
  body: Schemas.InstagramIntegrationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsInstagramIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsInstagramIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** InstagramIntegrationUpdateRequest */
  body: Schemas.InstagramIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsInstagramIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationsOpenParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsOpenParams {
  /** OpenIntegrationRequest */
  body: Schemas.OpenIntegrationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsOpenIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsOpenIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** OpenIntegrationUpdateRequest */
  body: Schemas.OpenIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsOpenIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationsTwitterParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsTwitterParams {
  /** TwitterIntegrationRequest */
  body: Schemas.TwitterIntegrationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsTwitterIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsTwitterIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** TwitterIntegrationUpdateRequest */
  body: Schemas.TwitterIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsTwitterIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationsWhatsappParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
    /** Filter integrations returned based on the supported content ID */
    "supportedContent.id"?: string;
    /** Filter integrations returned based on the setting ID */
    "messagingSetting.id"?: string;
  };
}

export interface Conversations_postConversationsMessagingIntegrationsWhatsappParams {
  /** WhatsAppIntegrationRequest */
  body: Schemas.WhatsAppIntegrationRequest;
}

export interface Conversations_postConversationsMessagingIntegrationsWhatsappEmbeddedsignupParams {
  /** WhatsAppEmbeddedSignupIntegrationRequest */
  body: Schemas.WhatsAppEmbeddedSignupIntegrationRequest;
}

export interface Conversations_patchConversationsMessagingIntegrationsWhatsappEmbeddedsignupIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** WhatsAppEmbeddedSignupIntegrationActivationRequest */
  body: Schemas.WhatsAppEmbeddedSignupIntegrationActivationRequest;
}

export interface Conversations_getConversationsMessagingIntegrationsWhatsappIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Expand instructions for the return value. */
    expand?: "supportedContent" | "messagingSetting" | "identityresolution";
  };
}

export interface Conversations_patchConversationsMessagingIntegrationsWhatsappIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
  /** WhatsAppIntegrationUpdateRequest */
  body: Schemas.WhatsAppIntegrationUpdateRequest;
}

export interface Conversations_deleteConversationsMessagingIntegrationsWhatsappIntegrationIdParams {
  /** Integration ID */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingIntegrationTwitterOauthSettingsParams {
  /** Integration Id of an existing integration that needs to be patched with new oauth settings */
  integrationId: string;
}

export interface Conversations_getConversationsMessagingOauthAppleCallbackParams {
  query: {
    /** The authorization code to be sent to the authentication server during the token request. */
    code: string;
    /** The state/nonce value generated by Genesys Auth-Client Service. */
    state: string;
    /** Error parameter from OAuth provider */
    error?: string;
  };
}

export interface Conversations_getConversationsMessagingSettingsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Conversations_postConversationsMessagingSettingsParams {
  /** MessagingSetting */
  body: Schemas.MessagingSettingRequest;
}

export interface Conversations_putConversationsMessagingSettingsDefaultParams {
  /** MessagingSetting */
  body: Schemas.MessagingSettingDefaultRequest;
}

export interface Conversations_getConversationsMessagingSettingParams {
  /** Message Setting ID */
  messageSettingId: string;
}

export interface Conversations_patchConversationsMessagingSettingParams {
  /** Message Setting ID */
  messageSettingId: string;
  /** MessagingSetting */
  body: Schemas.MessagingSettingPatchRequest;
}

export interface Conversations_deleteConversationsMessagingSettingParams {
  /** Message Setting ID */
  messageSettingId: string;
}

export interface Conversations_getConversationsMessagingSupportedcontentParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Conversations_postConversationsMessagingSupportedcontentParams {
  /** SupportedContent */
  body: Schemas.SupportedContent;
}

export interface Conversations_putConversationsMessagingSupportedcontentDefaultParams {
  /** Reference to supported content profile */
  body: Schemas.SupportedContentReference;
}

export interface Conversations_getConversationsMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
}

export interface Conversations_patchConversationsMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
  /** SupportedContent */
  body: Schemas.SupportedContent;
}

export interface Conversations_deleteConversationsMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
}

export interface Conversations_putConversationsMessagingThreadingtimelineParams {
  /** ConversationThreadingWindowRequest */
  body: Schemas.ConversationThreadingWindow;
}

export interface Conversations_postConversationsParticipantsAttributesSearchParams {
  /** Search request options */
  body: Schemas.ConversationParticipantSearchRequest;
}

export interface Conversations_getConversationsScreenmonitorParams {
  /** conversationId */
  conversationId: string;
}

export interface Conversations_getConversationsScreenshareParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsScreenshareParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_putConversationsScreenshareRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_patchConversationsSettingsParams {
  /** Settings */
  body: Schemas.Settings;
}

export interface Conversations_getConversationsSocialParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsSocialParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_putConversationsSocialRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_postConversationsVideosMeetingsParams {
  /** MeetingIdRequest */
  body: Schemas.GenerateMeetingIdRequest;
}

export interface Conversations_getConversationsVideosMeetingParams {
  /** meetingId */
  meetingId: string;
}

export interface Conversations_getConversationsVideoParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates whether or not to fetch provisional wrap-up code. */
    provisional?: boolean;
  };
}

export interface Conversations_postConversationsVideoParticipantCommunicationWrapupParams {
  /** conversationId */
  conversationId: string;
  /** participantId */
  participantId: string;
  /** communicationId */
  communicationId: string;
  /** Wrap-up */
  body?: Schemas.WrapupInput;
}

export interface Conversations_putConversationsVideoRecordingstateParams {
  /** conversationId */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_getConversationParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_deleteConversationParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_getConversationAccessattributesParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_putConversationAccessattributesParams {
  /** conversation ID */
  conversationId: string;
  /** Conversation Access Attributes */
  body: Schemas.ConversationAccessAttributesUpdate;
}

export interface Conversations_postConversationAssignParams {
  /** conversation ID */
  conversationId: string;
  /** Targeted user */
  body: Schemas.ConversationUser;
}

export interface Conversations_postConversationBargeParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_postConversationCobrowseParams {
  /** Conversation ID */
  conversationId: string;
}

export interface Conversations_getConversationCommunicationAgentchecklistsParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
}

export interface Conversations_postConversationCommunicationAgentchecklistsFinalizeParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent checklist finalize payload */
  body: Schemas.ChecklistFinalizePayload;
}

export interface Conversations_getConversationCommunicationAgentchecklistParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent Checklist ID */
  agentChecklistId: string;
}

export interface Conversations_postConversationCommunicationAgentchecklistParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent Checklist ID */
  agentChecklistId: string;
  /** Agent checklist activation payload */
  body: Schemas.ChecklistActivationPayload;
}

export interface Conversations_postConversationCommunicationAgentchecklistAgentactionParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent Checklist ID */
  agentChecklistId: string;
  /** Agent action payload */
  body: Schemas.AgentActionPayload;
}

export interface Conversations_postConversationCommunicationAgentchecklistJobsParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent Checklist ID */
  agentChecklistId: string;
  /** Agent checklist inference job payload */
  body: Schemas.ChecklistInferenceJobPayload;
}

export interface Conversations_getConversationCommunicationAgentchecklistJobParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
  /** Agent Checklist ID */
  agentChecklistId: string;
  /** Inference Job ID */
  jobId: string;
}

export interface Conversations_getConversationCommunicationInternalmessagesParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  query?: {
    /** Indicates maximum number of results in response. Default page size is 25 results. The maximum page size is 200. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Conversations_postConversationCommunicationInternalmessagesParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** Message */
  body: Schemas.InternalMessageRequest;
}

export interface Conversations_getConversationCommunicationInternalmessageParams {
  /** conversationId */
  conversationId: string;
  /** communicationId */
  communicationId: string;
  /** messageId */
  messageId: string;
}

export interface Conversations_getConversationCustomattributesParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_putConversationCustomattributesParams {
  /** conversation ID */
  conversationId: string;
  body?: Schemas.CustomAttributesUpdateRequest;
}

export interface Conversations_patchConversationCustomattributesParams {
  /** conversation ID */
  conversationId: string;
  body?: Schemas.CustomAttributesPatchRequest;
}

export interface Conversations_putConversationCustomattributesBulkParams {
  /** conversation ID */
  conversationId: string;
  body?: Schemas.CustomAttributesUpdateRequest[];
}

export interface Conversations_patchConversationCustomattributesBulkParams {
  /** conversation ID */
  conversationId: string;
  body?: Schemas.CustomAttributesPatchRequest[];
}

export interface Conversations_getConversationCustomattributeParams {
  /** conversation ID */
  conversationId: string;
  /** attributesId */
  attributesId: string;
}

export interface Conversations_deleteConversationCustomattributeParams {
  /** conversation ID */
  conversationId: string;
  /** attributesId */
  attributesId: string;
}

export interface Conversations_postConversationDisconnectParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_patchConversationParticipantParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Update request */
  body: Schemas.MediaParticipantRequest;
}

export interface Conversations_patchConversationParticipantAttributesParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Participant attributes */
  body: Schemas.ParticipantAttributes;
}

export interface Conversations_postConversationParticipantCallbacksParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  body?: Schemas.CreateCallbackOnConversationCommand;
}

export interface Conversations_deleteConversationParticipantCodeParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** addCommunicationCode */
  addCommunicationCode: string;
}

export interface Conversations_postConversationParticipantDigitsParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Digits */
  body?: Schemas.Digits;
}

export interface Conversations_putConversationParticipantFlaggedreasonParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
}

export interface Conversations_deleteConversationParticipantFlaggedreasonParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
}

export interface Conversations_postConversationParticipantInternalmessagesUsersCommunicationsParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Confer request */
  body: Schemas.MessagingConferWithUserRequest;
}

export interface Conversations_postConversationParticipantReplaceParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferRequest;
}

export interface Conversations_postConversationParticipantReplaceAgentParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferToAgentRequest;
}

export interface Conversations_postConversationParticipantReplaceContactExternalParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferToExternalContactRequest;
}

export interface Conversations_postConversationParticipantReplaceExternalParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferToExternalRequest;
}

export interface Conversations_postConversationParticipantReplaceQueueParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferToQueueRequest;
}

export interface Conversations_getConversationParticipantSecureivrsessionsParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
}

export interface Conversations_postConversationParticipantSecureivrsessionsParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  body?: Schemas.CreateSecureSession;
}

export interface Conversations_getConversationParticipantSecureivrsessionParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** secure IVR session ID */
  secureSessionId: string;
}

export interface Conversations_postConversationParticipantTransferParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  /** Transfer request */
  body: Schemas.TransferToAddressRequest;
}

export interface Conversations_getConversationParticipantWrapupParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
  query?: {
    /** Indicates if the wrap-up code is provisional. */
    provisional?: boolean;
  };
}

export interface Conversations_getConversationParticipantWrapupcodesParams {
  /** conversation ID */
  conversationId: string;
  /** participant ID */
  participantId: string;
}

export interface Conversations_patchConversationRecordingstateParams {
  /** conversation ID */
  conversationId: string;
  /** SetRecordingState */
  body: Schemas.SetRecordingState;
}

export interface Conversations_getConversationSecureattributesParams {
  /** conversation ID */
  conversationId: string;
}

export interface Conversations_putConversationSecureattributesParams {
  /** conversation ID */
  conversationId: string;
  /** Conversation Secure Attributes */
  body: Schemas.ConversationSecureAttributes;
}

export interface Conversations_patchConversationSecureattributesParams {
  /** conversation ID */
  conversationId: string;
  /** Conversation Secure Attributes */
  body: Schemas.ConversationSecureAttributes;
}

export interface Conversations_getConversationSuggestionsParams {
  /** Conversation ID */
  conversationId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Suggestion type to filter by. */
    type?: "Faq" | "Article" | "KnowledgeArticle" | "KnowledgeSearch" | "CannedResponse" | "Script" | "SuggestedKnowledgeAnswer" | "ThirdPartySuggestion";
    /** Suggestion state to filter Copilot suggestions. */
    state?: "Suggested" | "Accepted" | "Dismissed" | "Failed" | "Rated";
  };
}

export interface Conversations_postConversationSuggestionsFeedbackParams {
  /** Conversation ID */
  conversationId: string;
  /** SuggestionFeedback */
  body: Schemas.Feedback;
}

export interface Conversations_getConversationSuggestionParams {
  /** Conversation ID */
  conversationId: string;
  /** Suggestion ID */
  suggestionId: string;
}

export interface Conversations_patchConversationSuggestionParams {
  /** Conversation ID */
  conversationId: string;
  /** Suggestion ID */
  suggestionId: string;
  body: Schemas.SuggestionPatchRequest;
}

export interface Conversations_postConversationSuggestionEngagementParams {
  /** Conversation ID */
  conversationId: string;
  /** Suggestion ID */
  suggestionId: string;
  body: Schemas.SuggestionEngagement;
}

export interface Conversations_getConversationSummariesParams {
  /** Conversation ID */
  conversationId: string;
}

export interface Conversations_getConversationSummaryParams {
  /** Conversation ID */
  conversationId: string;
  /** Summary ID */
  summaryId: string;
}

export interface Conversations_patchConversationSummaryEngagementsParams {
  /** Conversation ID */
  conversationId: string;
  /** Summary ID */
  summaryId: string;
  body?: Schemas.EngagementRequest;
}

export interface Conversations_postConversationSummaryFeedbackParams {
  /** Conversation ID */
  conversationId: string;
  /** Summary ID */
  summaryId: string;
  body?: Schemas.FeedbackAddRequest;
}

export interface Conversations_patchConversationSummaryFeedbackParams {
  /** Conversation ID */
  conversationId: string;
  /** Summary ID */
  summaryId: string;
  body?: Schemas.FeedbackUpdateRequest;
}

export interface Conversations_putConversationTagsParams {
  /** conversation ID */
  conversationId: string;
  /** Conversation Tags */
  body: Schemas.ConversationTagsUpdate;
}

export interface Conversations_patchConversationUtilizationlabelParams {
  /** conversation ID */
  conversationId: string;
  /** Conversation Utilization Label */
  body: Schemas.ConversationUtilizationLabelUpdate;
}

/**
 * Conversations API (309 operations).
 * @see https://developer.genesys.cloud/routing/conversations/conversations-apis
 */
export class ConversationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for conversation activity observations
   *
   * `POST /api/v2/analytics/conversations/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:queueObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
   */
  async postAnalyticsConversationsActivityQuery(params: Conversations_postAnalyticsConversationsActivityQueryParams, options?: RequestOptions): Promise<Schemas.ConversationActivityResponse> {
    return this.http.request<Schemas.ConversationActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for conversation aggregates asynchronously
   *
   * `POST /api/v2/analytics/conversations/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
   */
  async postAnalyticsConversationsAggregatesJobs(params: Conversations_postAnalyticsConversationsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for conversation aggregates
   *
   * `GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
   */
  async getAnalyticsConversationsAggregatesJob(params: Conversations_getAnalyticsConversationsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for conversation aggregates
   *
   * `DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
   */
  async deleteAnalyticsConversationsAggregatesJob(params: Conversations_deleteAnalyticsConversationsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
   */
  async getAnalyticsConversationsAggregatesJobResults(params: Conversations_getAnalyticsConversationsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.ConversationAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.ConversationAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for conversation aggregates
   *
   * `POST /api/v2/analytics/conversations/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
   */
  async postAnalyticsConversationsAggregatesQuery(params: Conversations_postAnalyticsConversationsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.ConversationAggregateQueryResponse> {
    return this.http.request<Schemas.ConversationAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Gets multiple conversations by id
   *
   * `GET /api/v2/analytics/conversations/details`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
   */
  async getAnalyticsConversationsDetails(params: Conversations_getAnalyticsConversationsDetailsParams = {}, options?: RequestOptions): Promise<Schemas.AnalyticsConversationWithoutAttributesMultiGetResponse> {
    return this.http.request<Schemas.AnalyticsConversationWithoutAttributesMultiGetResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query for conversation details asynchronously
   *
   * `POST /api/v2/analytics/conversations/details/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
   */
  async postAnalyticsConversationsDetailsJobs(params: Conversations_postAnalyticsConversationsDetailsJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/details/jobs",
      body: params.body,
    });
  }

  /**
   * Lookup the datalake availability date and time
   *
   * `GET /api/v2/analytics/conversations/details/jobs/availability`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
   */
  async getAnalyticsConversationsDetailsJobsAvailability(options?: RequestOptions): Promise<Schemas.DataAvailabilityResponse> {
    return this.http.request<Schemas.DataAvailabilityResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/availability",
    });
  }

  /**
   * Get status for async query for conversation details
   *
   * `GET /api/v2/analytics/conversations/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
   */
  async getAnalyticsConversationsDetailsJob(params: Conversations_getAnalyticsConversationsDetailsJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async details job
   *
   * `DELETE /api/v2/analytics/conversations/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
   */
  async deleteAnalyticsConversationsDetailsJob(params: Conversations_deleteAnalyticsConversationsDetailsJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async details job
   *
   * `GET /api/v2/analytics/conversations/details/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
   */
  async getAnalyticsConversationsDetailsJobResults(params: Conversations_getAnalyticsConversationsDetailsJobResultsParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationAsyncQueryResponse> {
    return this.http.request<Schemas.AnalyticsConversationAsyncQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for conversation details
   *
   * `POST /api/v2/analytics/conversations/details/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
   */
  async postAnalyticsConversationsDetailsQuery(params: Conversations_postAnalyticsConversationsDetailsQueryParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationQueryResponse> {
    return this.http.request<Schemas.AnalyticsConversationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/details/query",
      body: params.body,
    });
  }

  /**
   * Get a conversation by id
   *
   * `GET /api/v2/analytics/conversations/{conversationId}/details`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
   */
  async getAnalyticsConversationDetails(params: Conversations_getAnalyticsConversationDetailsParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationWithoutAttributes> {
    return this.http.request<Schemas.AnalyticsConversationWithoutAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/{conversationId}/details",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Index conversation properties
   *
   * `POST /api/v2/analytics/conversations/{conversationId}/details/properties`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:conversationProperties:index
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
   */
  async postAnalyticsConversationDetailsProperties(params: Conversations_postAnalyticsConversationDetailsPropertiesParams, options?: RequestOptions): Promise<Schemas.PropertyIndexRequest> {
    return this.http.request<Schemas.PropertyIndexRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/{conversationId}/details/properties",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get active conversations for the logged in user
   *
   * `GET /api/v2/conversations`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations
   */
  async getConversations(params: Conversations_getConversationsParams = {}, options?: RequestOptions): Promise<Schemas.ConversationEntityListing> {
    return this.http.request<Schemas.ConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update after-call work for this conversation communication.
   *
   * `PATCH /api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-aftercallwork--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsAftercallworkConversationIdParticipantCommunication(params: Conversations_patchConversationsAftercallworkConversationIdParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.AfterCallWorkUpdate> {
    return this.http.request<Schemas.AfterCallWorkUpdate>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the logged-in user's active conversations and their Callback participants state.
   *
   * This endpoint answers three questions:- Is the user involved in any active conversation? - Does that active conversation include Callbacks?  - Is the user directly participating in a Callback within that conversation?
   *
   * `GET /api/v2/conversations/callbacks`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks
   */
  async getConversationsCallbacks(options?: RequestOptions): Promise<Schemas.CallbackConversationEntityListing> {
    return this.http.request<Schemas.CallbackConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/callbacks",
    });
  }

  /**
   * Create a Callback
   *
   * `POST /api/v2/conversations/callbacks`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:callback:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks
   */
  async postConversationsCallbacks(params: Conversations_postConversationsCallbacksParams, options?: RequestOptions): Promise<Schemas.CreateCallbackResponse | void> {
    return this.http.request<Schemas.CreateCallbackResponse | void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/callbacks",
      body: params.body,
    });
  }

  /**
   * Update a scheduled callback
   *
   * `PATCH /api/v2/conversations/callbacks`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:callback:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks
   */
  async patchConversationsCallbacks(params: Conversations_patchConversationsCallbacksParams, options?: RequestOptions): Promise<Schemas.PatchCallbackResponse> {
    return this.http.request<Schemas.PatchCallbackResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/callbacks",
      body: params.body,
    });
  }

  /**
   * Disconnect multiple scheduled callbacks
   *
   * `POST /api/v2/conversations/callbacks/bulk/disconnect`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-disconnect
   */
  async postConversationsCallbacksBulkDisconnect(params: Conversations_postConversationsCallbacksBulkDisconnectParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/callbacks/bulk/disconnect",
      body: params.body,
    });
  }

  /**
   * Update multiple scheduled callbacks
   *
   * `POST /api/v2/conversations/callbacks/bulk/update`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:callback:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-update
   */
  async postConversationsCallbacksBulkUpdate(params: Conversations_postConversationsCallbacksBulkUpdateParams, options?: RequestOptions): Promise<Schemas.BulkCallbackPatchResponse> {
    return this.http.request<Schemas.BulkCallbackPatchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/callbacks/bulk/update",
      body: params.body,
    });
  }

  /**
   * Get callback conversation
   *
   * `GET /api/v2/conversations/callbacks/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId-
   */
  async getConversationsCallback(params: Conversations_getConversationsCallbackParams, options?: RequestOptions): Promise<Schemas.CallbackConversation> {
    return this.http.request<Schemas.CallbackConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/callbacks/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by disconnecting all of the participants
   *
   * `PATCH /api/v2/conversations/callbacks/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId-
   */
  async patchConversationsCallback(params: Conversations_patchConversationsCallbackParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/callbacks/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant
   *
   * `PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId-
   */
  async patchConversationsCallbackParticipant(params: Conversations_patchConversationsCallbackParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * `PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--attributes
   */
  async patchConversationsCallbackParticipantAttributes(params: Conversations_patchConversationsCallbackParticipantAttributesParams, options?: RequestOptions): Promise<Schemas.ParticipantAttributes> {
    return this.http.request<Schemas.ParticipantAttributes>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant's communication by disconnecting it.
   *
   * `PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsCallbackParticipantCommunication(params: Conversations_patchConversationsCallbackParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsCallbackParticipantCommunicationWrapup(params: Conversations_getConversationsCallbackParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsCallbackParticipantCommunicationWrapup(params: Conversations_postConversationsCallbackParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified user and/or address
   *
   * `POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--replace
   */
  async postConversationsCallbackParticipantReplace(params: Conversations_postConversationsCallbackParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * `GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapup
   */
  async getConversationsCallbackParticipantWrapup(params: Conversations_getConversationsCallbackParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * `GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationsCallbackParticipantWrapupcodes(params: Conversations_getConversationsCallbackParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/callbacks/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-callbacks--conversationId--recordingstate
   */
  async putConversationsCallbackRecordingstate(params: Conversations_putConversationsCallbackRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/callbacks/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get the logged-in user's active conversations and their Call participants state.
   *
   * This endpoint answers three questions:- Is the user involved in any active conversation? - Does that active conversation include Calls?  - Is the user directly participating in a Call within that conversation?
   *
   * `GET /api/v2/conversations/calls`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls
   */
  async getConversationsCalls(options?: RequestOptions): Promise<Schemas.CallConversationEntityListing> {
    return this.http.request<Schemas.CallConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls",
    });
  }

  /**
   * Create a call conversation
   *
   * `POST /api/v2/conversations/calls`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:conference:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls
   */
  async postConversationsCalls(params: Conversations_postConversationsCallsParams, options?: RequestOptions): Promise<Schemas.CreateCallResponse> {
    return this.http.request<Schemas.CreateCallResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls",
      body: params.body,
    });
  }

  /**
   * Get call history
   *
   * `GET /api/v2/conversations/calls/history`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-history
   */
  async getConversationsCallsHistory(params: Conversations_getConversationsCallsHistoryParams = {}, options?: RequestOptions): Promise<Schemas.CallHistoryConversationEntityListing> {
    return this.http.request<Schemas.CallHistoryConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/history",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the maximum number of participants that this user can have on a conference
   *
   * `GET /api/v2/conversations/calls/maximumconferenceparties`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-maximumconferenceparties
   */
  async getConversationsCallsMaximumconferenceparties(options?: RequestOptions): Promise<Schemas.MaxParticipants> {
    return this.http.request<Schemas.MaxParticipants>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/maximumconferenceparties",
    });
  }

  /**
   * Create a call conversation on behalf of a user
   *
   * `POST /api/v2/conversations/calls/user/{userId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:agentlessCall:add, conversation:call:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls-user--userId-
   */
  async postConversationsCallsUserUserId(params: Conversations_postConversationsCallsUserUserIdParams, options?: RequestOptions): Promise<Schemas.CreateCallResponse> {
    return this.http.request<Schemas.CreateCallResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/user/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get call conversation
   *
   * `GET /api/v2/conversations/calls/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId-
   */
  async getConversationsCall(params: Conversations_getConversationsCallParams, options?: RequestOptions): Promise<Schemas.CallConversation> {
    return this.http.request<Schemas.CallConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Place a new call as part of a callback conversation.
   *
   * `POST /api/v2/conversations/calls/{conversationId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId-
   */
  async postConversationsCall(params: Conversations_postConversationsCallParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update a conversation by setting its recording state, merging in other conversations to create a conference, or disconnecting all of the participants
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId-
   */
  async patchConversationsCall(params: Conversations_patchConversationsCallParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update a conversation by merging in other conversations to create a conference
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/conference`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:conference:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--conference
   */
  async patchConversationsCallConference(params: Conversations_patchConversationsCallConferenceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/conference",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Add participants to a conversation
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants
   */
  async postConversationsCallParticipants(params: Conversations_postConversationsCallParticipantsParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Add participants to a conversation on behalf of a user
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/user/{userId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:agentlessCall:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants-user--userId-
   */
  async postConversationsCallParticipantsUserUserId(params: Conversations_postConversationsCallParticipantsUserUserIdParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/user/{userId}",
      pathParams: { conversationId: params.conversationId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId-
   */
  async patchConversationsCallParticipant(params: Conversations_patchConversationsCallParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--attributes
   */
  async patchConversationsCallParticipantAttributes(params: Conversations_patchConversationsCallParticipantAttributesParams, options?: RequestOptions): Promise<Schemas.ParticipantAttributes> {
    return this.http.request<Schemas.ParticipantAttributes>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Barge a given participant's call creating a barged in conference of connected participants.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:call:barge
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--barge
   */
  async postConversationsCallParticipantBarge(params: Conversations_postConversationsCallParticipantBargeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Listen in on the conversation from the point of view of a given participant while speaking to just the given participant.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:call:coach
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--coach
   */
  async postConversationsCallParticipantCoach(params: Conversations_postConversationsCallParticipantCoachParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsCallParticipantCommunication(params: Conversations_patchConversationsCallParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Set mandatory post call actions.  If both values are null or blank error will occur.
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:setMandatoryPostFlowAction
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
   */
  async patchConversationsCallParticipantCommunicationPostflowaction(params: Conversations_patchConversationsCallParticipantCommunicationPostflowactionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Remove mandatory post call actions.
   *
   * `DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:deleteMandatoryPostFlowAction
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
   */
  async deleteConversationsCallParticipantCommunicationPostflowaction(params: Conversations_deleteConversationsCallParticipantCommunicationPostflowactionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
    });
  }

  /**
   * Request an on-demand summary for a call communication.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:summary:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--summaries
   */
  async postConversationsCallParticipantCommunicationSummaries(params: Conversations_postConversationsCallParticipantCommunicationSummariesParams, options?: RequestOptions): Promise<Schemas.OnDemandSummaryAcceptedResponse> {
    return this.http.request<Schemas.OnDemandSummaryAcceptedResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Set uuiData to be sent on future commands.
   *
   * `PUT /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--uuidata
   */
  async putConversationsCallParticipantCommunicationUuidata(params: Conversations_putConversationsCallParticipantCommunicationUuidataParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsCallParticipantCommunicationWrapup(params: Conversations_getConversationsCallParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsCallParticipantCommunicationWrapup(params: Conversations_postConversationsCallParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Initiate and update consult transfer (Deprecated)
   *
   * This endpoint is deprecated. Use one of the following endpoints instead: /voice/consult, /consult/agent, /consult/queue, or /consult/contact/external.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult
   */
  async postConversationsCallParticipantConsult(params: Conversations_postConversationsCallParticipantConsultParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Change who can speak
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--consult
   */
  async patchConversationsCallParticipantConsult(params: Conversations_patchConversationsCallParticipantConsultParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Cancel the transfer
   *
   * `DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--consult
   */
  async deleteConversationsCallParticipantConsult(params: Conversations_deleteConversationsCallParticipantConsultParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Initiate a consult transfer to an agent
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferAgent
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-agent
   */
  async postConversationsCallParticipantConsultAgent(params: Conversations_postConversationsCallParticipantConsultAgentParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Initiate a consult transfer to an external contact
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternalContact
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-contact-external
   */
  async postConversationsCallParticipantConsultContactExternal(params: Conversations_postConversationsCallParticipantConsultContactExternalParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Initiate a consult transfer to an external contact (Deprecated)
   *
   * This endpoint is deprecated. Use /consult/contact/external endpoints instead.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternal
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-external
   */
  async postConversationsCallParticipantConsultExternal(params: Conversations_postConversationsCallParticipantConsultExternalParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Initiate a consult transfer to a queue
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferQueue
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-queue
   */
  async postConversationsCallParticipantConsultQueue(params: Conversations_postConversationsCallParticipantConsultQueueParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Listen in on the conversation from the point of view of a given participant.
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:call:monitor
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--monitor
   */
  async postConversationsCallParticipantMonitor(params: Conversations_postConversationsCallParticipantMonitorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Replace this participant with the specified user and/or address
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--replace
   */
  async postConversationsCallParticipantReplace(params: Conversations_postConversationsCallParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Start/stop the snippet recording for a participant
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:snippetRecord
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--snippet-record
   */
  async postConversationsCallParticipantSnippetRecord(params: Conversations_postConversationsCallParticipantSnippetRecordParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant on behalf of a user
   *
   * `PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:agentlessCall:add, conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--user--userId-
   */
  async patchConversationsCallParticipantUserUserId(params: Conversations_patchConversationsCallParticipantUserUserIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Initiate voice consult transfer
   *
   * `POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:consultTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--voice-consult
   */
  async postConversationsCallParticipantVoiceConsult(params: Conversations_postConversationsCallParticipantVoiceConsultParams, options?: RequestOptions): Promise<Schemas.ConsultTransferResponse> {
    return this.http.request<Schemas.ConsultTransferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * `GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapup
   */
  async getConversationsCallParticipantWrapup(params: Conversations_getConversationsCallParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * `GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationsCallParticipantWrapupcodes(params: Conversations_getConversationsCallParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/calls/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--recordingstate
   */
  async putConversationsCallRecordingstate(params: Conversations_putConversationsCallRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/calls/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get active cobrowse conversations for the logged in user
   *
   * `GET /api/v2/conversations/cobrowsesessions`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions
   */
  async getConversationsCobrowsesessions(options?: RequestOptions): Promise<Schemas.CobrowseConversationEntityListing> {
    return this.http.request<Schemas.CobrowseConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/cobrowsesessions",
    });
  }

  /**
   * Get cobrowse conversation
   *
   * `GET /api/v2/conversations/cobrowsesessions/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId-
   */
  async getConversationsCobrowsesession(params: Conversations_getConversationsCobrowsesessionParams, options?: RequestOptions): Promise<Schemas.CobrowseConversation> {
    return this.http.request<Schemas.CobrowseConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by disconnecting all of the participants
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PATCH /api/v2/conversations/cobrowsesessions/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId-
   */
  async patchConversationsCobrowsesession(params: Conversations_patchConversationsCobrowsesessionParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId-
   */
  async patchConversationsCobrowsesessionParticipant(params: Conversations_patchConversationsCobrowsesessionParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--attributes
   */
  async patchConversationsCobrowsesessionParticipantAttributes(params: Conversations_patchConversationsCobrowsesessionParticipantAttributesParams, options?: RequestOptions): Promise<Schemas.ParticipantAttributes> {
    return this.http.request<Schemas.ParticipantAttributes>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant's communication by disconnecting it.
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsCobrowsesessionParticipantCommunication(params: Conversations_patchConversationsCobrowsesessionParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsCobrowsesessionParticipantCommunicationWrapup(params: Conversations_getConversationsCobrowsesessionParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsCobrowsesessionParticipantCommunicationWrapup(params: Conversations_postConversationsCobrowsesessionParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified user and/or address
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--replace
   */
  async postConversationsCobrowsesessionParticipantReplace(params: Conversations_postConversationsCobrowsesessionParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapup
   */
  async getConversationsCobrowsesessionParticipantWrapup(params: Conversations_getConversationsCobrowsesessionParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationsCobrowsesessionParticipantWrapupcodes(params: Conversations_getConversationsCobrowsesessionParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PUT /api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-cobrowsesessions--conversationId--recordingstate
   */
  async putConversationsCobrowsesessionRecordingstate(params: Conversations_putConversationsCobrowsesessionRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/conversations/customattributes/schemas`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas
   */
  async getConversationsCustomattributesSchemas(options?: RequestOptions): Promise<Schemas.ConversationDataSchemaListing> {
    return this.http.request<Schemas.ConversationDataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/conversations/customattributes/schemas`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:schemaAdd
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-schemas
   */
  async postConversationsCustomattributesSchemas(params: Conversations_postConversationsCustomattributesSchemasParams, options?: RequestOptions): Promise<Schemas.ConversationDataSchema> {
    return this.http.request<Schemas.ConversationDataSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/customattributes/schemas",
      body: params.body,
    });
  }

  /**
   * Get the list of core types enabled for a specific namespace.
   *
   * `GET /api/v2/conversations/customattributes/schemas/coretypes`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes
   */
  async getConversationsCustomattributesSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/coretypes",
    });
  }

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes--coreTypeName-
   */
  async getConversationsCustomattributesSchemasCoretype(params: Conversations_getConversationsCustomattributesSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/conversations/customattributes/schemas/limits`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-limits
   */
  async getConversationsCustomattributesSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/conversations/customattributes/schemas/{schemaId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId-
   */
  async getConversationsCustomattributesSchema(params: Conversations_getConversationsCustomattributesSchemaParams, options?: RequestOptions): Promise<Schemas.ConversationDataSchema> {
    return this.http.request<Schemas.ConversationDataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/conversations/customattributes/schemas/{schemaId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:schemaEdit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-customattributes-schemas--schemaId-
   */
  async putConversationsCustomattributesSchema(params: Conversations_putConversationsCustomattributesSchemaParams, options?: RequestOptions): Promise<Schemas.ConversationDataSchema> {
    return this.http.request<Schemas.ConversationDataSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/customattributes/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Get all versions of a CCA schema
   *
   * `GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions
   */
  async getConversationsCustomattributesSchemaVersions(params: Conversations_getConversationsCustomattributesSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.ConversationDataSchemaListing> {
    return this.http.request<Schemas.ConversationDataSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:schemaView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions--versionId-
   */
  async getConversationsCustomattributesSchemaVersion(params: Conversations_getConversationsCustomattributesSchemaVersionParams, options?: RequestOptions): Promise<Schemas.ConversationDataSchema> {
    return this.http.request<Schemas.ConversationDataSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/conversations/customattributes/search`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
   */
  async postConversationsCustomattributesSearch(params: Conversations_postConversationsCustomattributesSearchParams, options?: RequestOptions): Promise<Schemas.JsonSearchResponse> {
    return this.http.request<Schemas.JsonSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/customattributes/search",
      body: params.body,
    });
  }

  /**
   * Get the logged-in user's active conversations and their Email participants state.
   *
   * This endpoint answers three questions:- Is the user involved in any active conversation? - Does that active conversation include Emails?  - Is the user directly participating in an Email within that conversation?
   *
   * `GET /api/v2/conversations/emails`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails
   */
  async getConversationsEmails(options?: RequestOptions): Promise<Schemas.EmailConversationEntityListing> {
    return this.http.request<Schemas.EmailConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails",
    });
  }

  /**
   * Create an email conversation
   *
   * If the direction of the request is INBOUND, this will create an external conversation with a third party provider. If the direction of the the request is OUTBOUND, this will create a conversation to send outbound emails on behalf of a queue.
   *
   * `POST /api/v2/conversations/emails`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:email:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails
   */
  async postConversationsEmails(params: Conversations_postConversationsEmailsParams, options?: RequestOptions): Promise<Schemas.EmailConversation> {
    return this.http.request<Schemas.EmailConversation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails",
      body: params.body,
    });
  }

  /**
   * Create an email conversation, per API
   *
   * `POST /api/v2/conversations/emails/agentless`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:agentlessEmail:send, conversation:email:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-agentless
   */
  async postConversationsEmailsAgentless(params: Conversations_postConversationsEmailsAgentlessParams, options?: RequestOptions): Promise<Schemas.AgentlessEmailSendResponseDto> {
    return this.http.request<Schemas.AgentlessEmailSendResponseDto>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/agentless",
      body: params.body,
    });
  }

  /**
   * Get email conversation
   *
   * `GET /api/v2/conversations/emails/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId-
   */
  async getConversationsEmail(params: Conversations_getConversationsEmailParams, options?: RequestOptions): Promise<Schemas.EmailConversation> {
    return this.http.request<Schemas.EmailConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by disconnecting all of the participants
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId-
   */
  async patchConversationsEmail(params: Conversations_patchConversationsEmailParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Create and initialize an email draft
   *
   * `POST /api/v2/conversations/emails/{conversationId}/draft`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailDraft:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--draft
   */
  async postConversationsEmailDraft(params: Conversations_postConversationsEmailDraftParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/draft",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update email draft headers or include message history
   *
   * Update email draft recipients (To, CC, BCC), subject, or custom override headers and include message history in the draft. Supports both user context and non-user context (OAuth client credentials). With user context: all operations are supported and the user must be an active participant on the conversation. Without user context: historyIncluded cannot be used.
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/draft`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailDraft:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--draft
   */
  async patchConversationsEmailDraft(params: Conversations_patchConversationsEmailDraftParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/draft",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Discard an email draft and reset to initial state
   *
   * `DELETE /api/v2/conversations/emails/{conversationId}/draft`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailDraft:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--draft
   */
  async deleteConversationsEmailDraft(params: Conversations_deleteConversationsEmailDraftParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/emails/{conversationId}/draft",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Send an email to an external conversation. An external conversation is one where the provider is not PureCloud based. This endpoint allows the sender of the external email to reply or send a new message to the existing conversation. The new message will be treated as part of the existing conversation and chained to it.
   *
   * `POST /api/v2/conversations/emails/{conversationId}/inboundmessages`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--inboundmessages
   */
  async postConversationsEmailInboundmessages(params: Conversations_postConversationsEmailInboundmessagesParams, options?: RequestOptions): Promise<Schemas.EmailConversation> {
    return this.http.request<Schemas.EmailConversation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/inboundmessages",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get conversation messages
   *
   * `GET /api/v2/conversations/emails/{conversationId}/messages`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages
   */
  async getConversationsEmailMessages(params: Conversations_getConversationsEmailMessagesParams, options?: RequestOptions): Promise<Schemas.EmailMessagePreviewListing> {
    return this.http.request<Schemas.EmailMessagePreviewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/messages",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Send an email reply
   *
   * `POST /api/v2/conversations/emails/{conversationId}/messages`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:email:send
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages
   */
  async postConversationsEmailMessages(params: Conversations_postConversationsEmailMessagesParams, options?: RequestOptions): Promise<Schemas.EmailMessageReply> {
    return this.http.request<Schemas.EmailMessageReply>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/messages",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get conversation draft reply
   *
   * `GET /api/v2/conversations/emails/{conversationId}/messages/draft`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages-draft
   */
  async getConversationsEmailMessagesDraft(params: Conversations_getConversationsEmailMessagesDraftParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update conversation draft reply
   *
   * `PUT /api/v2/conversations/emails/{conversationId}/messages/draft`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--messages-draft
   */
  async putConversationsEmailMessagesDraft(params: Conversations_putConversationsEmailMessagesDraftParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Reset conversation draft to its initial state and/or auto-fill draft content
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/messages/draft`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--messages-draft
   */
  async patchConversationsEmailMessagesDraft(params: Conversations_patchConversationsEmailMessagesDraftParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Copy attachments from an email message to the current draft.
   *
   * `POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-copy
   */
  async postConversationsEmailMessagesDraftAttachmentsCopy(params: Conversations_postConversationsEmailMessagesDraftAttachmentsCopyParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Create a URL to upload a message attachment file
   *
   * See https://developer.genesys.cloud/analyticsdatamanagement/uploads/upload-email-attachment-files for example usage.
   *
   * `POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailAttachment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-uploads
   */
  async postConversationsEmailMessagesDraftAttachmentsUploads(params: Conversations_postConversationsEmailMessagesDraftAttachmentsUploadsParams, options?: RequestOptions): Promise<Schemas.UploadAttachmentResponse> {
    return this.http.request<Schemas.UploadAttachmentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Delete attachment from draft
   *
   * `DELETE /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--messages-draft-attachments--attachmentId-
   */
  async deleteConversationsEmailMessagesDraftAttachment(params: Conversations_deleteConversationsEmailMessagesDraftAttachmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}",
      pathParams: { conversationId: params.conversationId, attachmentId: params.attachmentId },
    });
  }

  /**
   * Get conversation message
   *
   * `GET /api/v2/conversations/emails/{conversationId}/messages/{messageId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages--messageId-
   */
  async getConversationsEmailMessage(params: Conversations_getConversationsEmailMessageParams, options?: RequestOptions): Promise<Schemas.EmailMessage> {
    return this.http.request<Schemas.EmailMessage>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/messages/{messageId}",
      pathParams: { conversationId: params.conversationId, messageId: params.messageId },
    });
  }

  /**
   * Update conversation participant
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:email:park, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId-
   */
  async patchConversationsEmailParticipant(params: Conversations_patchConversationsEmailParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--attributes
   */
  async patchConversationsEmailParticipantAttributes(params: Conversations_patchConversationsEmailParticipantAttributesParams, options?: RequestOptions): Promise<Schemas.ParticipantAttributes> {
    return this.http.request<Schemas.ParticipantAttributes>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsEmailParticipantCommunication(params: Conversations_patchConversationsEmailParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsEmailParticipantCommunicationWrapup(params: Conversations_getConversationsEmailParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsEmailParticipantCommunicationWrapup(params: Conversations_postConversationsEmailParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Update conversation by setting its parking state
   *
   * `PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:email:park
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--parkingstate
   */
  async patchConversationsEmailParticipantParkingstate(params: Conversations_patchConversationsEmailParticipantParkingstateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified user and/or address
   *
   * `POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--replace
   */
  async postConversationsEmailParticipantReplace(params: Conversations_postConversationsEmailParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * `GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapup
   */
  async getConversationsEmailParticipantWrapup(params: Conversations_getConversationsEmailParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * `GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationsEmailParticipantWrapupcodes(params: Conversations_getConversationsEmailParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Reconnect the user to the most recently disconnected customer on a fully disconnected email conversation
   *
   * This request is not valid when using the Client Credentials OAuth grant.
   *
   * `POST /api/v2/conversations/emails/{conversationId}/reconnect`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:reconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--reconnect
   */
  async postConversationsEmailReconnect(params: Conversations_postConversationsEmailReconnectParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/reconnect",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/emails/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--recordingstate
   */
  async putConversationsEmailRecordingstate(params: Conversations_putConversationsEmailRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/emails/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get emails settings for a given conversation
   *
   * `GET /api/v2/conversations/emails/{conversationId}/settings`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--settings
   */
  async getConversationsEmailSettings(params: Conversations_getConversationsEmailSettingsParams, options?: RequestOptions): Promise<Schemas.EmailsSettings> {
    return this.http.request<Schemas.EmailsSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/{conversationId}/settings",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Request an on-demand summary for an email conversation.
   *
   * `POST /api/v2/conversations/emails/{conversationId}/summaries`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:emailSummary:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--summaries
   */
  async postConversationsEmailSummaries(params: Conversations_postConversationsEmailSummariesParams, options?: RequestOptions): Promise<Schemas.OnDemandEmailSummaryAcceptedResponse> {
    return this.http.request<Schemas.OnDemandEmailSummaryAcceptedResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/{conversationId}/summaries",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Create Fax Conversation
   *
   * `POST /api/v2/conversations/faxes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-faxes
   */
  async postConversationsFaxes(params: Conversations_postConversationsFaxesParams, options?: RequestOptions): Promise<Schemas.FaxSendResponse> {
    return this.http.request<Schemas.FaxSendResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/faxes",
      body: params.body,
    });
  }

  /**
   * Get the logged-in user's active conversations and their InternalMessage participants state.
   *
   * This endpoint answers three questions:- Is the user involved in any active conversation? - Does that active conversation include InternalMessages?  - Is the user directly participating in an InternalMessage within that conversation?
   *
   * `GET /api/v2/conversations/internalmessages`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:internalMessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages
   */
  async getConversationsInternalmessages(options?: RequestOptions): Promise<Schemas.InternalMessageConversationEntityListing> {
    return this.http.request<Schemas.InternalMessageConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/internalmessages",
    });
  }

  /**
   * Get internal message conversation
   *
   * `GET /api/v2/conversations/internalmessages/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:internalMessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages--conversationId-
   */
  async getConversationsInternalmessage(params: Conversations_getConversationsInternalmessageParams, options?: RequestOptions): Promise<Schemas.InternalMessageConversation> {
    return this.http.request<Schemas.InternalMessageConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/internalmessages/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get a list of key configurations data
   *
   * `GET /api/v2/conversations/keyconfigurations`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations
   */
  async getConversationsKeyconfigurations(options?: RequestOptions): Promise<Schemas.ConversationEncryptionConfigurationListing> {
    return this.http.request<Schemas.ConversationEncryptionConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/keyconfigurations",
    });
  }

  /**
   * Setup configurations for encryption key creation
   *
   * `POST /api/v2/conversations/keyconfigurations`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations
   */
  async postConversationsKeyconfigurations(params: Conversations_postConversationsKeyconfigurationsParams, options?: RequestOptions): Promise<Schemas.ConversationEncryptionConfiguration> {
    return this.http.request<Schemas.ConversationEncryptionConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/keyconfigurations",
      body: params.body,
    });
  }

  /**
   * Validate encryption key configurations without saving it
   *
   * `POST /api/v2/conversations/keyconfigurations/validate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations-validate
   */
  async postConversationsKeyconfigurationsValidate(params: Conversations_postConversationsKeyconfigurationsValidateParams, options?: RequestOptions): Promise<Schemas.ConversationEncryptionConfiguration> {
    return this.http.request<Schemas.ConversationEncryptionConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/keyconfigurations/validate",
      body: params.body,
    });
  }

  /**
   * Get the encryption key configurations
   *
   * `GET /api/v2/conversations/keyconfigurations/{keyconfigurationsId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations--keyconfigurationsId-
   */
  async getConversationsKeyconfiguration(params: Conversations_getConversationsKeyconfigurationParams, options?: RequestOptions): Promise<Schemas.ConversationEncryptionConfiguration> {
    return this.http.request<Schemas.ConversationEncryptionConfiguration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/keyconfigurations/{keyconfigurationsId}",
      pathParams: { keyconfigurationsId: params.keyconfigurationsId },
    });
  }

  /**
   * Update the encryption key configurations
   *
   * `PUT /api/v2/conversations/keyconfigurations/{keyconfigurationsId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-keyconfigurations--keyconfigurationsId-
   */
  async putConversationsKeyconfiguration(params: Conversations_putConversationsKeyconfigurationParams, options?: RequestOptions): Promise<Schemas.ConversationEncryptionConfiguration> {
    return this.http.request<Schemas.ConversationEncryptionConfiguration>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/keyconfigurations/{keyconfigurationsId}",
      pathParams: { keyconfigurationsId: params.keyconfigurationsId },
      body: params.body,
    });
  }

  /**
   * Get the logged-in user's active conversations and their Message participants state.
   *
   * This endpoint answers three questions:- Is the user involved in any active conversation? - Does that active conversation include Messages?  - Is the user directly participating in a Message within that conversation?
   *
   * `GET /api/v2/conversations/messages`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages
   */
  async getConversationsMessages(options?: RequestOptions): Promise<Schemas.MessageConversationEntityListing> {
    return this.http.request<Schemas.MessageConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages",
    });
  }

  /**
   * Create an outbound messaging conversation.
   *
   * If there is an existing conversation between the remote address and the address associated with the queue specified in createOutboundRequest then the result of this request depends on the state of that conversation and the useExistingConversation field of createOutboundRequest. If the existing conversation is in alerting or connected state, then the request will fail. If the existing conversation is disconnected but still within the conversation window then the request will fail unless useExistingConversation is set to true.
   *
   * `POST /api/v2/conversations/messages`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages
   */
  async postConversationsMessages(params: Conversations_postConversationsMessagesParams, options?: RequestOptions): Promise<Schemas.CreateOutboundMessagingConversationResponse> {
    return this.http.request<Schemas.CreateOutboundMessagingConversationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages",
      body: params.body,
    });
  }

  /**
   * Send an agentless outbound message
   *
   * Send an agentless (api participant) outbound message using a client credential grant. In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. If there is already a connected conversation between the 'fromAddress' and recipient specified, the 'useExistingActiveConversation' param can be used to barge in to the ongoing conversation.
   *
   * `POST /api/v2/conversations/messages/agentless`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-agentless
   */
  async postConversationsMessagesAgentless(params: Conversations_postConversationsMessagesAgentlessParams, options?: RequestOptions): Promise<Schemas.SendAgentlessOutboundMessageResponse | void> {
    return this.http.request<Schemas.SendAgentlessOutboundMessageResponse | void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/agentless",
      body: params.body,
    });
  }

  /**
   * Get a list of cached media items
   *
   * `GET /api/v2/conversations/messages/cachedmedia`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:cachedMedia:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia
   */
  async getConversationsMessagesCachedmedia(params: Conversations_getConversationsMessagesCachedmediaParams = {}, options?: RequestOptions): Promise<Schemas.CachedMediaItemEntityListing> {
    return this.http.request<Schemas.CachedMediaItemEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/cachedmedia",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a cached media item
   *
   * `GET /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:cachedMedia:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
   */
  async getConversationsMessagesCachedmediaCachedMediaItemId(params: Conversations_getConversationsMessagesCachedmediaCachedMediaItemIdParams, options?: RequestOptions): Promise<Schemas.CachedMediaItem> {
    return this.http.request<Schemas.CachedMediaItem>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}",
      pathParams: { cachedMediaItemId: params.cachedMediaItemId },
    });
  }

  /**
   * Remove a cached media item asychronously
   *
   * `DELETE /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:cachedMedia:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
   */
  async deleteConversationsMessagesCachedmediaCachedMediaItemId(params: Conversations_deleteConversationsMessagesCachedmediaCachedMediaItemIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}",
      pathParams: { cachedMediaItemId: params.cachedMediaItemId },
    });
  }

  /**
   * Send an inbound Open Message
   *
   * [This API is deprecated. Instead, use 1. POST /api/v2/conversations/messages/{integrationId}/inbound/open/event, if you want to send an inbound Open Event Message 2. POST /api/v2/conversations/messages/{integrationId}/inbound/open/message, if you want to send an inbound Open Message 3. POST /api/v2/conversations/messages/{integrationId}/inbound/open/receipt, to send an inbound Open Receipt Message]  In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. This will either generate a new Conversation, or be a part of an existing conversation. See https://developer.genesys.cloud/api/digital/openmessaging/ for example usage.
   *
   * `POST /api/v2/conversations/messages/inbound/open`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:receive
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-inbound-open
   */
  async postConversationsMessagesInboundOpen(params: Conversations_postConversationsMessagesInboundOpenParams, options?: RequestOptions): Promise<Schemas.OpenNormalizedMessage> {
    return this.http.request<Schemas.OpenNormalizedMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/inbound/open",
      body: params.body,
    });
  }

  /**
   * Get message conversation
   *
   * `GET /api/v2/conversations/messages/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId-
   */
  async getConversationsMessage(params: Conversations_getConversationsMessageParams, options?: RequestOptions): Promise<Schemas.MessageConversation> {
    return this.http.request<Schemas.MessageConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by disconnecting all of the participants
   *
   * `PATCH /api/v2/conversations/messages/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect, conversation:message:park
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId-
   */
  async patchConversationsMessage(params: Conversations_patchConversationsMessageParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messages/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Send message
   *
   * Send message on existing conversation/communication. Only one message body field can be accepted, per request. Example: 1 textBody, 1 mediaId, or 1 messageTemplate.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:message:create, conversation:webmessaging:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages
   */
  async postConversationsMessageCommunicationMessages(params: Conversations_postConversationsMessageCommunicationMessagesParams, options?: RequestOptions): Promise<Schemas.MessageData | void> {
    return this.http.request<Schemas.MessageData | void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get message media list by status
   *
   * `GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:messageMedia:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media
   */
  async getConversationsMessageCommunicationMessagesMedia(params: Conversations_getConversationsMessageCommunicationMessagesMediaParams, options?: RequestOptions): Promise<Schemas.MessageMediaListing> {
    return this.http.request<Schemas.MessageMediaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a URL to upload a message media file
   *
   * See https://developer.genesys.cloud/commdigital/digital/messagemediaupload/ for example usage.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:message:create, conversation:socialmedia:create, conversation:webmessaging:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media-uploads
   */
  async postConversationsMessageCommunicationMessagesMediaUploads(params: Conversations_postConversationsMessageCommunicationMessagesMediaUploadsParams, options?: RequestOptions): Promise<Schemas.MessageMediaUploadData> {
    return this.http.request<Schemas.MessageMediaUploadData>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get media
   *
   * See https://developer.genesys.cloud/commdigital/digital/messagemediaupload/ for example usage.
   *
   * `GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:view, conversation:webmessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media--mediaId-
   */
  async getConversationsMessageCommunicationMessagesMediaMediaId(params: Conversations_getConversationsMessageCommunicationMessagesMediaMediaIdParams, options?: RequestOptions): Promise<Schemas.MessageMediaData> {
    return this.http.request<Schemas.MessageMediaData>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, mediaId: params.mediaId },
    });
  }

  /**
   * Send a social media message
   *
   * Send a social media message on existing conversation/communication.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:socialmedia:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--socialmedia-messages
   */
  async postConversationsMessageCommunicationSocialmediaMessages(params: Conversations_postConversationsMessageCommunicationSocialmediaMessagesParams, options?: RequestOptions): Promise<Schemas.SocialMediaMessageData> {
    return this.http.request<Schemas.SocialMediaMessageData>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Send message typing event
   *
   * Send message typing event for existing conversation/communication.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:message:create, conversation:webmessaging:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--typing
   */
  async postConversationsMessageCommunicationTyping(params: Conversations_postConversationsMessageCommunicationTypingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get messages in batch
   *
   * The path parameter [conversationId] should contain the conversationId of the conversation being filtered. The body should contain the messageId(s) of messages being requested. For example: ["a3069a33b-bbb1-4703-9d68-061d9e9db96e", "55bc6be3-078c-4a49-a4e6-1e05776ed7e8"]. The max messages you can request in the body is 1,000. Best practice is to limit to only the messages you need in each request, rather than request large batches by default.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/messages/bulk`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:view, conversation:webmessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--messages-bulk
   */
  async postConversationsMessageMessagesBulk(params: Conversations_postConversationsMessageMessagesBulkParams, options?: RequestOptions): Promise<Schemas.TextMessageListing> {
    return this.http.request<Schemas.TextMessageListing>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/messages/bulk",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get conversation message
   *
   * `GET /api/v2/conversations/messages/{conversationId}/messages/{messageId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:view, conversation:webmessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--messages--messageId-
   */
  async getConversationsMessageMessage(params: Conversations_getConversationsMessageMessageParams, options?: RequestOptions): Promise<Schemas.MessageData> {
    return this.http.request<Schemas.MessageData>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/messages/{messageId}",
      pathParams: { conversationId: params.conversationId, messageId: params.messageId },
    });
  }

  /**
   * Update conversation participant
   *
   * `PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId-
   */
  async patchConversationsMessageParticipant(params: Conversations_patchConversationsMessageParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * `PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--attributes
   */
  async patchConversationsMessageParticipantAttributes(params: Conversations_patchConversationsMessageParticipantAttributesParams, options?: RequestOptions): Promise<Schemas.ParticipantAttributes> {
    return this.http.request<Schemas.ParticipantAttributes>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.
   *
   * `PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId-
   */
  async patchConversationsMessageParticipantCommunication(params: Conversations_patchConversationsMessageParticipantCommunicationParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Request an on-demand summary for a message communication.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:summary:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--summaries
   */
  async postConversationsMessageParticipantCommunicationSummaries(params: Conversations_postConversationsMessageParticipantCommunicationSummariesParams, options?: RequestOptions): Promise<Schemas.OnDemandSummaryAcceptedResponse> {
    return this.http.request<Schemas.OnDemandSummaryAcceptedResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsMessageParticipantCommunicationWrapup(params: Conversations_getConversationsMessageParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsMessageParticipantCommunicationWrapup(params: Conversations_postConversationsMessageParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Listen in on the conversation from the point of view of a given participant.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:monitor
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--monitor
   */
  async postConversationsMessageParticipantMonitor(params: Conversations_postConversationsMessageParticipantMonitorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update conversation by setting its parking state
   *
   * `PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:message:park
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--parkingstate
   */
  async patchConversationsMessageParticipantParkingstate(params: Conversations_patchConversationsMessageParticipantParkingstateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified user and/or address
   *
   * `POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--replace
   */
  async postConversationsMessageParticipantReplace(params: Conversations_postConversationsMessageParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * The User performing this action will takeover the conversation from the participant specified.
   *
   * This operation allows a user performing the action to take over a conversation from the participant specified. The user must be monitoring the participant and must have the necessary permissions to perform the takeover action.
   *
   * `POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:takeover
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--takeover
   */
  async postConversationsMessageParticipantTakeover(params: Conversations_postConversationsMessageParticipantTakeoverParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * `GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapup
   */
  async getConversationsMessageParticipantWrapup(params: Conversations_getConversationsMessageParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * `GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationsMessageParticipantWrapupcodes(params: Conversations_getConversationsMessageParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/messages/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messages--conversationId--recordingstate
   */
  async putConversationsMessageRecordingstate(params: Conversations_putConversationsMessageRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messages/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Send an inbound Open Event Message
   *
   * Send an inbound event message to an Open Messaging integration. In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. This will either generate a new Conversation, or be a part of an existing conversation. See https://developer.genesys.cloud/api/digital/openmessaging/ for example usage.
   *
   * `POST /api/v2/conversations/messages/{integrationId}/inbound/open/event`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-event
   */
  async postConversationsMessageInboundOpenEvent(params: Conversations_postConversationsMessageInboundOpenEventParams, options?: RequestOptions): Promise<Schemas.OpenEventNormalizedMessage> {
    return this.http.request<Schemas.OpenEventNormalizedMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{integrationId}/inbound/open/event",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Send inbound Open Message
   *
   * Send an inbound message to an Open Messaging integration. In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. This will either generate a new Conversation, or be a part of an existing conversation. See https://developer.genesys.cloud/api/digital/openmessaging/ for example usage.
   *
   * `POST /api/v2/conversations/messages/{integrationId}/inbound/open/message`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-message
   */
  async postConversationsMessageInboundOpenMessage(params: Conversations_postConversationsMessageInboundOpenMessageParams, options?: RequestOptions): Promise<Schemas.OpenMessageNormalizedMessage> {
    return this.http.request<Schemas.OpenMessageNormalizedMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{integrationId}/inbound/open/message",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Send an inbound Open Receipt Message
   *
   * Send an inbound open Receipt to an Open Messaging integration. In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. This will either generate a new Conversation, or be a part of an existing conversation. See https://developer.genesys.cloud/api/digital/openmessaging/ for example usage.
   *
   * `POST /api/v2/conversations/messages/{integrationId}/inbound/open/receipt`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-receipt
   */
  async postConversationsMessageInboundOpenReceipt(params: Conversations_postConversationsMessageInboundOpenReceiptParams, options?: RequestOptions): Promise<Schemas.OpenReceiptNormalizedMessage> {
    return this.http.request<Schemas.OpenReceiptNormalizedMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{integrationId}/inbound/open/receipt",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Send inbound Open Response
   *
   * Send an inbound response for a structured message to an Open Messaging integration. In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least messaging scope. This will be a part of an existing conversation. See https://developer.genesys.cloud/api/digital/openmessaging/ for example usage.
   *
   * `POST /api/v2/conversations/messages/{integrationId}/inbound/open/structured/response`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:message:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-structured-response
   */
  async postConversationsMessageInboundOpenStructuredResponse(params: Conversations_postConversationsMessageInboundOpenStructuredResponseParams, options?: RequestOptions): Promise<Schemas.OpenStructuredResponseNormalizedMessage> {
    return this.http.request<Schemas.OpenStructuredResponseNormalizedMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messages/{integrationId}/inbound/open/structured/response",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get message
   *
   * `GET /api/v2/conversations/messages/{messageId}/details`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:message:view, conversation:webmessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--messageId--details
   */
  async getConversationsMessageDetails(params: Conversations_getConversationsMessageDetailsParams, options?: RequestOptions): Promise<Schemas.MessageData> {
    return this.http.request<Schemas.MessageData>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messages/{messageId}/details",
      pathParams: { messageId: params.messageId },
    });
  }

  /**
   * Get Genesys Facebook App Id
   *
   * `GET /api/v2/conversations/messaging/facebook/app`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-app
   */
  async getConversationsMessagingFacebookApp(options?: RequestOptions): Promise<Schemas.FacebookAppCredentials> {
    return this.http.request<Schemas.FacebookAppCredentials>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/facebook/app",
    });
  }

  /**
   * Get a list of Facebook Permissions
   *
   * `GET /api/v2/conversations/messaging/facebook/permissions`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ANY): messaging:conversationInstagramIntegration:add, messaging:integration:add, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-permissions
   */
  async getConversationsMessagingFacebookPermissions(options?: RequestOptions): Promise<Schemas.FacebookPermissionEntityListing> {
    return this.http.request<Schemas.FacebookPermissionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/facebook/permissions",
    });
  }

  /**
   * Get Apple messaging integration identity resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionApple:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationIdParams, options?: RequestOptions): Promise<Schemas.AppleIdentityResolutionConfig> {
    return this.http.request<Schemas.AppleIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Create an identity resolution settings for a Apple messaging integration
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:identityResolutionApple:edit, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsAppleIntegrationIdParams, options?: RequestOptions): Promise<Schemas.AppleIdentityResolutionConfig> {
    return this.http.request<Schemas.AppleIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get Facebook messaging integration identity resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionFacebook:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationIdParams, options?: RequestOptions): Promise<Schemas.FacebookIdentityResolutionConfig> {
    return this.http.request<Schemas.FacebookIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Create an identity resolution settings for a Facebook messaging integration
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:identityResolutionFacebook:edit, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsFacebookIntegrationIdParams, options?: RequestOptions): Promise<Schemas.FacebookIdentityResolutionConfig> {
    return this.http.request<Schemas.FacebookIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get an Instagram integration identity resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionInstagram:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationIdParams, options?: RequestOptions): Promise<Schemas.InstagramIdentityResolutionConfig> {
    return this.http.request<Schemas.InstagramIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Create identity resolution settings for an Instagram messaging integration
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:identityResolutionInstagram:edit, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsInstagramIntegrationIdParams, options?: RequestOptions): Promise<Schemas.InstagramIdentityResolutionConfig> {
    return this.http.request<Schemas.InstagramIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get an open messaging integration Identity Resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionOpen:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationIdParams, options?: RequestOptions): Promise<Schemas.OpenMessagingIdentityResolutionConfig> {
    return this.http.request<Schemas.OpenMessagingIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Update an open messaging integration Identity Resolution settings
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:identityResolutionOpen:edit, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsOpenIntegrationIdParams, options?: RequestOptions): Promise<Schemas.OpenMessagingIdentityResolutionConfig> {
    return this.http.request<Schemas.OpenMessagingIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get X (Formally Twitter) messaging integration identity resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionX:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationIdParams, options?: RequestOptions): Promise<Schemas.TwitterIdentityResolutionConfig> {
    return this.http.request<Schemas.TwitterIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Create an identity resolution settings for an X (Formally Twitter) messaging integration
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:XIntegration:edit, messaging:identityResolutionX:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsTwitterIntegrationIdParams, options?: RequestOptions): Promise<Schemas.TwitterIdentityResolutionConfig> {
    return this.http.request<Schemas.TwitterIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get a whatsApp integration Identity Resolution settings
   *
   * `GET /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:identityResolutionWhatsApp:view, messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
   */
  async getConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationId(params: Conversations_getConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIdentityResolutionConfig> {
    return this.http.request<Schemas.WhatsAppIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Update a whatsApp integration Identity Resolution settings
   *
   * `PUT /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:identityResolutionWhatsApp:edit, messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
   */
  async putConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationId(params: Conversations_putConversationsMessagingIdentityresolutionIntegrationsWhatsappIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIdentityResolutionConfig> {
    return this.http.request<Schemas.WhatsAppIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get a list of Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations
   */
  async getConversationsMessagingIntegrations(params: Conversations_getConversationsMessagingIntegrationsParams = {}, options?: RequestOptions): Promise<Schemas.MessagingIntegrationEntityListing> {
    return this.http.request<Schemas.MessagingIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a list of Apple Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations/apple`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple
   */
  async getConversationsMessagingIntegrationsApple(params: Conversations_getConversationsMessagingIntegrationsAppleParams = {}, options?: RequestOptions): Promise<Schemas.AppleIntegrationEntityListing> {
    return this.http.request<Schemas.AppleIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/apple",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Apple Integration
   *
   * `POST /api/v2/conversations/messaging/integrations/apple`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:appleIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-apple
   */
  async postConversationsMessagingIntegrationsApple(params: Conversations_postConversationsMessagingIntegrationsAppleParams, options?: RequestOptions): Promise<Schemas.AppleIntegration> {
    return this.http.request<Schemas.AppleIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/apple",
      body: params.body,
    });
  }

  /**
   * Get an Apple messaging integration
   *
   * `GET /api/v2/conversations/messaging/integrations/apple/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple--integrationId-
   */
  async getConversationsMessagingIntegrationsAppleIntegrationId(params: Conversations_getConversationsMessagingIntegrationsAppleIntegrationIdParams, options?: RequestOptions): Promise<Schemas.AppleIntegration> {
    return this.http.request<Schemas.AppleIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/apple/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an Apple messaging integration
   *
   * `PATCH /api/v2/conversations/messaging/integrations/apple/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:appleIntegration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-apple--integrationId-
   */
  async patchConversationsMessagingIntegrationsAppleIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsAppleIntegrationIdParams, options?: RequestOptions): Promise<Schemas.AppleIntegration> {
    return this.http.request<Schemas.AppleIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/apple/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete an Apple messaging integration
   *
   * `DELETE /api/v2/conversations/messaging/integrations/apple/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-apple--integrationId-
   */
  async deleteConversationsMessagingIntegrationsAppleIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsAppleIntegrationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/apple/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of Facebook Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations/facebook`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook
   */
  async getConversationsMessagingIntegrationsFacebook(params: Conversations_getConversationsMessagingIntegrationsFacebookParams = {}, options?: RequestOptions): Promise<Schemas.FacebookIntegrationEntityListing> {
    return this.http.request<Schemas.FacebookIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/facebook",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Facebook Integration
   *
   * `POST /api/v2/conversations/messaging/integrations/facebook`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-facebook
   */
  async postConversationsMessagingIntegrationsFacebook(params: Conversations_postConversationsMessagingIntegrationsFacebookParams, options?: RequestOptions): Promise<Schemas.FacebookIntegration> {
    return this.http.request<Schemas.FacebookIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/facebook",
      body: params.body,
    });
  }

  /**
   * Get a Facebook messaging integration
   *
   * `GET /api/v2/conversations/messaging/integrations/facebook/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook--integrationId-
   */
  async getConversationsMessagingIntegrationsFacebookIntegrationId(params: Conversations_getConversationsMessagingIntegrationsFacebookIntegrationIdParams, options?: RequestOptions): Promise<Schemas.FacebookIntegration> {
    return this.http.request<Schemas.FacebookIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/facebook/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update Facebook messaging integration
   *
   * `PATCH /api/v2/conversations/messaging/integrations/facebook/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-facebook--integrationId-
   */
  async patchConversationsMessagingIntegrationsFacebookIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsFacebookIntegrationIdParams, options?: RequestOptions): Promise<Schemas.FacebookIntegration> {
    return this.http.request<Schemas.FacebookIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/facebook/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete a Facebook messaging integration
   *
   * `DELETE /api/v2/conversations/messaging/integrations/facebook/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-facebook--integrationId-
   */
  async deleteConversationsMessagingIntegrationsFacebookIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsFacebookIntegrationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/facebook/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of Instagram Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations/instagram`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram
   */
  async getConversationsMessagingIntegrationsInstagram(params: Conversations_getConversationsMessagingIntegrationsInstagramParams = {}, options?: RequestOptions): Promise<Schemas.InstagramIntegrationEntityListing> {
    return this.http.request<Schemas.InstagramIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/instagram",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Instagram Integration
   *
   * `POST /api/v2/conversations/messaging/integrations/instagram`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:conversationInstagramIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-instagram
   */
  async postConversationsMessagingIntegrationsInstagram(params: Conversations_postConversationsMessagingIntegrationsInstagramParams, options?: RequestOptions): Promise<Schemas.InstagramIntegration> {
    return this.http.request<Schemas.InstagramIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/instagram",
      body: params.body,
    });
  }

  /**
   * Get Instagram messaging integration
   *
   * `GET /api/v2/conversations/messaging/integrations/instagram/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram--integrationId-
   */
  async getConversationsMessagingIntegrationsInstagramIntegrationId(params: Conversations_getConversationsMessagingIntegrationsInstagramIntegrationIdParams, options?: RequestOptions): Promise<Schemas.InstagramIntegration> {
    return this.http.request<Schemas.InstagramIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/instagram/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update Instagram messaging integration
   *
   * `PATCH /api/v2/conversations/messaging/integrations/instagram/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-instagram--integrationId-
   */
  async patchConversationsMessagingIntegrationsInstagramIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsInstagramIntegrationIdParams, options?: RequestOptions): Promise<Schemas.InstagramIntegration> {
    return this.http.request<Schemas.InstagramIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/instagram/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete Instagram messaging integration
   *
   * `DELETE /api/v2/conversations/messaging/integrations/instagram/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-instagram--integrationId-
   */
  async deleteConversationsMessagingIntegrationsInstagramIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsInstagramIntegrationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/instagram/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of Open messaging integrations
   *
   * See https://developer.genesys.cloud/api/digital/openmessaging/ for more information.
   *
   * `GET /api/v2/conversations/messaging/integrations/open`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open
   */
  async getConversationsMessagingIntegrationsOpen(params: Conversations_getConversationsMessagingIntegrationsOpenParams = {}, options?: RequestOptions): Promise<Schemas.OpenIntegrationEntityListing> {
    return this.http.request<Schemas.OpenIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/open",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an Open messaging integration
   *
   * See https://developer.genesys.cloud/api/digital/openmessaging/ for more information.
   *
   * `POST /api/v2/conversations/messaging/integrations/open`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-open
   */
  async postConversationsMessagingIntegrationsOpen(params: Conversations_postConversationsMessagingIntegrationsOpenParams, options?: RequestOptions): Promise<Schemas.OpenIntegration> {
    return this.http.request<Schemas.OpenIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/open",
      body: params.body,
    });
  }

  /**
   * Get an Open messaging integration
   *
   * See https://developer.genesys.cloud/api/digital/openmessaging/ for more information.
   *
   * `GET /api/v2/conversations/messaging/integrations/open/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open--integrationId-
   */
  async getConversationsMessagingIntegrationsOpenIntegrationId(params: Conversations_getConversationsMessagingIntegrationsOpenIntegrationIdParams, options?: RequestOptions): Promise<Schemas.OpenIntegration> {
    return this.http.request<Schemas.OpenIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/open/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an Open messaging integration
   *
   * See https://developer.genesys.cloud/api/digital/openmessaging/ for more information.
   *
   * `PATCH /api/v2/conversations/messaging/integrations/open/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-open--integrationId-
   */
  async patchConversationsMessagingIntegrationsOpenIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsOpenIntegrationIdParams, options?: RequestOptions): Promise<Schemas.OpenIntegration> {
    return this.http.request<Schemas.OpenIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/open/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete an Open messaging integration
   *
   * See https://developer.genesys.cloud/api/digital/openmessaging/ for more information.
   *
   * `DELETE /api/v2/conversations/messaging/integrations/open/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-open--integrationId-
   */
  async deleteConversationsMessagingIntegrationsOpenIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsOpenIntegrationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/open/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of Twitter Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations/twitter`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter
   */
  async getConversationsMessagingIntegrationsTwitter(params: Conversations_getConversationsMessagingIntegrationsTwitterParams = {}, options?: RequestOptions): Promise<Schemas.TwitterIntegrationEntityListing> {
    return this.http.request<Schemas.TwitterIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/twitter",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Twitter Integration
   *
   * `POST /api/v2/conversations/messaging/integrations/twitter`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:XIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-twitter
   */
  async postConversationsMessagingIntegrationsTwitter(params: Conversations_postConversationsMessagingIntegrationsTwitterParams, options?: RequestOptions): Promise<Schemas.TwitterIntegration> {
    return this.http.request<Schemas.TwitterIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/twitter",
      body: params.body,
    });
  }

  /**
   * Get twitter oauth settings
   *
   * `GET /api/v2/conversations/messaging/integrations/twitter/oauth/settings`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:XIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter-oauth-settings
   */
  async getConversationsMessagingIntegrationsTwitterOauthSettings(options?: RequestOptions): Promise<Schemas.TwitterSignupOAuthSettings> {
    return this.http.request<Schemas.TwitterSignupOAuthSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/twitter/oauth/settings",
    });
  }

  /**
   * Get Twitter messaging integration
   *
   * `GET /api/v2/conversations/messaging/integrations/twitter/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter--integrationId-
   */
  async getConversationsMessagingIntegrationsTwitterIntegrationId(params: Conversations_getConversationsMessagingIntegrationsTwitterIntegrationIdParams, options?: RequestOptions): Promise<Schemas.TwitterIntegration> {
    return this.http.request<Schemas.TwitterIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/twitter/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a Twitter messaging integration
   *
   * `PATCH /api/v2/conversations/messaging/integrations/twitter/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:XIntegration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-twitter--integrationId-
   */
  async patchConversationsMessagingIntegrationsTwitterIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsTwitterIntegrationIdParams, options?: RequestOptions): Promise<Schemas.TwitterIntegration> {
    return this.http.request<Schemas.TwitterIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/twitter/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete Twitter messaging integration
   *
   * `DELETE /api/v2/conversations/messaging/integrations/twitter/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-twitter--integrationId-
   */
  async deleteConversationsMessagingIntegrationsTwitterIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsTwitterIntegrationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/twitter/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of WhatsApp Integrations
   *
   * `GET /api/v2/conversations/messaging/integrations/whatsapp`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp
   */
  async getConversationsMessagingIntegrationsWhatsapp(params: Conversations_getConversationsMessagingIntegrationsWhatsappParams = {}, options?: RequestOptions): Promise<Schemas.WhatsAppIntegrationEntityListing> {
    return this.http.request<Schemas.WhatsAppIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/whatsapp",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * [This API is deprecated. Use POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup instead] Create a WhatsApp Integration
   *
   * [This API is deprecated. Use POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup instead] You must be approved by WhatsApp to use this feature. Your approved e164-formatted phone number and valid WhatsApp certificate for your number are required. Your WhatsApp certificate must have valid base64 encoding. Please paste carefully and do not add any leading or trailing spaces. Do not alter any characters. An integration must be activated within 7 days of certificate generation. If you cannot complete the addition and activation of the number within 7 days, please obtain a new certificate before creating the integration. Integrations created with an invalid number or certificate may immediately incur additional integration fees. Please carefully enter your number and certificate as described.
   *
   * `POST /api/v2/conversations/messaging/integrations/whatsapp`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:whatsappIntegration:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp
   */
  async postConversationsMessagingIntegrationsWhatsapp(params: Conversations_postConversationsMessagingIntegrationsWhatsappParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration> {
    return this.http.request<Schemas.WhatsAppIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/whatsapp",
      body: params.body,
    });
  }

  /**
   * Create a WhatsApp Integration using the WhatsApp embedded signup flow
   *
   * Use the access token (Embedded Signup v2) or the OAuth code and session_info IDs (Embedded Signup v4) from the embedded signup flow. Creation is asynchronous; poll GET until createStatus is Completed. Embedded Signup v2: name is required; select an E.164 number from availablePhoneNumbers and pass it to PATCH. Embedded Signup v4: name is optional; activate with pin only.
   *
   * `POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:whatsappIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup
   */
  async postConversationsMessagingIntegrationsWhatsappEmbeddedsignup(params: Conversations_postConversationsMessagingIntegrationsWhatsappEmbeddedsignupParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration> {
    return this.http.request<Schemas.WhatsAppIntegration>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup",
      body: params.body,
    });
  }

  /**
   * Activate a WhatsApp messaging integration created using the WhatsApp embedded signup flow
   *
   * Supply the two-step verification PIN. Embedded Signup v2: phoneNumber (E.164 from availablePhoneNumbers) and pin. Embedded Signup v4: pin and name are required; the name replaces the temporary name the backend assigned at creation with the desired integration name. Poll GET until status is Active.
   *
   * `PATCH /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup--integrationId-
   */
  async patchConversationsMessagingIntegrationsWhatsappEmbeddedsignupIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsWhatsappEmbeddedsignupIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration> {
    return this.http.request<Schemas.WhatsAppIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get a WhatsApp messaging integration
   *
   * `GET /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
   */
  async getConversationsMessagingIntegrationsWhatsappIntegrationId(params: Conversations_getConversationsMessagingIntegrationsWhatsappIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration> {
    return this.http.request<Schemas.WhatsAppIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a WhatsApp messaging integration
   *
   * `PATCH /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
   */
  async patchConversationsMessagingIntegrationsWhatsappIntegrationId(params: Conversations_patchConversationsMessagingIntegrationsWhatsappIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration> {
    return this.http.request<Schemas.WhatsAppIntegration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Delete a WhatsApp messaging integration
   *
   * `DELETE /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
   */
  async deleteConversationsMessagingIntegrationsWhatsappIntegrationId(params: Conversations_deleteConversationsMessagingIntegrationsWhatsappIntegrationIdParams, options?: RequestOptions): Promise<Schemas.WhatsAppIntegration | void> {
    return this.http.request<Schemas.WhatsAppIntegration | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get twitter oauth settings to patch an integration
   *
   * `GET /api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:XIntegration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations--integrationId--twitter-oauth-settings
   */
  async getConversationsMessagingIntegrationTwitterOauthSettings(params: Conversations_getConversationsMessagingIntegrationTwitterOauthSettingsParams, options?: RequestOptions): Promise<Schemas.TwitterOAuthSettings> {
    return this.http.request<Schemas.TwitterOAuthSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Call Authentication provider callback to validate state and code
   *
   * `GET /api/v2/conversations/messaging/oauth/apple/callback`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-oauth-apple-callback
   */
  async getConversationsMessagingOauthAppleCallback(params: Conversations_getConversationsMessagingOauthAppleCallbackParams, options?: RequestOptions): Promise<Schemas.OAuthAppleAuthorizationResponse> {
    return this.http.request<Schemas.OAuthAppleAuthorizationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/oauth/apple/callback",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of messaging settings
   *
   * `GET /api/v2/conversations/messaging/settings`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:setting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings
   */
  async getConversationsMessagingSettings(params: Conversations_getConversationsMessagingSettingsParams = {}, options?: RequestOptions): Promise<Schemas.MessagingConfigListing> {
    return this.http.request<Schemas.MessagingConfigListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a messaging setting
   *
   * `POST /api/v2/conversations/messaging/settings`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:setting:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-settings
   */
  async postConversationsMessagingSettings(params: Conversations_postConversationsMessagingSettingsParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/settings",
      body: params.body,
    });
  }

  /**
   * Get the organization's default settings that will be used as the default when creating an integration.
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be assigned to it.
   *
   * `GET /api/v2/conversations/messaging/settings/default`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:setting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings-default
   */
  async getConversationsMessagingSettingsDefault(options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/settings/default",
    });
  }

  /**
   * Set the organization's default setting that may be applied to to integrations without settings
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be assigned to it.
   *
   * `PUT /api/v2/conversations/messaging/settings/default`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:setting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-settings-default
   */
  async putConversationsMessagingSettingsDefault(params: Conversations_putConversationsMessagingSettingsDefaultParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/settings/default",
      body: params.body,
    });
  }

  /**
   * Delete the organization's default setting, a global default will be applied to integrations without settings
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be assigned to it.
   *
   * `DELETE /api/v2/conversations/messaging/settings/default`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:setting:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings-default
   */
  async deleteConversationsMessagingSettingsDefault(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/settings/default",
    });
  }

  /**
   * Get a messaging setting
   *
   * `GET /api/v2/conversations/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:setting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings--messageSettingId-
   */
  async getConversationsMessagingSetting(params: Conversations_getConversationsMessagingSettingParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
    });
  }

  /**
   * Update a messaging setting
   *
   * `PATCH /api/v2/conversations/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:setting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-settings--messageSettingId-
   */
  async patchConversationsMessagingSetting(params: Conversations_patchConversationsMessagingSettingParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
      body: params.body,
    });
  }

  /**
   * Delete a messaging setting
   *
   * `DELETE /api/v2/conversations/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:setting:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings--messageSettingId-
   */
  async deleteConversationsMessagingSetting(params: Conversations_deleteConversationsMessagingSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
    });
  }

  /**
   * Get a list of Supported Content profiles
   *
   * `GET /api/v2/conversations/messaging/supportedcontent`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:supportedContent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent
   */
  async getConversationsMessagingSupportedcontent(params: Conversations_getConversationsMessagingSupportedcontentParams = {}, options?: RequestOptions): Promise<Schemas.SupportedContentListing> {
    return this.http.request<Schemas.SupportedContentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/supportedcontent",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Supported Content profile
   *
   * `POST /api/v2/conversations/messaging/supportedcontent`
   * OAuth Scopes: messaging
   * Permissions (ANY): messaging:supportedContent:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-supportedcontent
   */
  async postConversationsMessagingSupportedcontent(params: Conversations_postConversationsMessagingSupportedcontentParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/messaging/supportedcontent",
      body: params.body,
    });
  }

  /**
   * Get the organization's default supported content profile that will be used as the default when creating an integration.
   *
   * When an integration is created a supported content ID may be assigned to it. If the supported content ID is not supplied, the default supported content profile will be assigned to it.
   *
   * `GET /api/v2/conversations/messaging/supportedcontent/default`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:supportedContent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent-default
   */
  async getConversationsMessagingSupportedcontentDefault(options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/supportedcontent/default",
    });
  }

  /**
   * Set the organization's default supported content profile that may be assigned to an integration when it is created.
   *
   * When an integration is created a supported content ID may be assigned to it. If the supported content ID is not supplied, the default supported content profile will be assigned to it.
   *
   * `PUT /api/v2/conversations/messaging/supportedcontent/default`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:supportedContent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-supportedcontent-default
   */
  async putConversationsMessagingSupportedcontentDefault(params: Conversations_putConversationsMessagingSupportedcontentDefaultParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/supportedcontent/default",
      body: params.body,
    });
  }

  /**
   * Get a supported content profile
   *
   * `GET /api/v2/conversations/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging, messaging:readonly
   * Permissions (ALL): messaging:supportedContent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent--supportedContentId-
   */
  async getConversationsMessagingSupportedcontentSupportedContentId(params: Conversations_getConversationsMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
    });
  }

  /**
   * Update a supported content profile
   *
   * `PATCH /api/v2/conversations/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:supportedContent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-supportedcontent--supportedContentId-
   */
  async patchConversationsMessagingSupportedcontentSupportedContentId(params: Conversations_patchConversationsMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
      body: params.body,
    });
  }

  /**
   * Delete a supported content profile
   *
   * `DELETE /api/v2/conversations/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging
   * Permissions (ALL): messaging:supportedContent:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-supportedcontent--supportedContentId-
   */
  async deleteConversationsMessagingSupportedcontentSupportedContentId(params: Conversations_deleteConversationsMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
    });
  }

  /**
   * Get conversation threading window timeline for each messaging type
   *
   * Conversation messaging threading timeline is a setting defined for each messenger type in your organization. This setting will dictate whether a new message is added to the most recent existing conversation, or creates a new Conversation. If the existing Conversation is still in a connected state the threading timeline setting will never play a role. After the conversation is disconnected, if an inbound message is received or an outbound message is sent after the setting for threading timeline expires, a new conversation is created.
   *
   * `GET /api/v2/conversations/messaging/threadingtimeline`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:threadingTimeline:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-threadingtimeline
   */
  async getConversationsMessagingThreadingtimeline(options?: RequestOptions): Promise<Schemas.ConversationThreadingWindow> {
    return this.http.request<Schemas.ConversationThreadingWindow>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/messaging/threadingtimeline",
    });
  }

  /**
   * Update conversation threading window timeline for each messaging type
   *
   * PUT Conversation messaging threading timeline is intended to set the conversation threading settings for ALL messengerTypes. If you omit a messengerType in the request body then the setting for that messengerType will use the platform default value. The PUT replaces the existing setting(s) that were previously set for each messengerType.
   *
   * `PUT /api/v2/conversations/messaging/threadingtimeline`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:threadingTimeline:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-threadingtimeline
   */
  async putConversationsMessagingThreadingtimeline(params: Conversations_putConversationsMessagingThreadingtimelineParams, options?: RequestOptions): Promise<Schemas.ConversationThreadingWindow> {
    return this.http.request<Schemas.ConversationThreadingWindow>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/messaging/threadingtimeline",
      body: params.body,
    });
  }

  /**
   * Search conversations
   *
   * `POST /api/v2/conversations/participants/attributes/search`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:participant:attributesview
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
   */
  async postConversationsParticipantsAttributesSearch(params: Conversations_postConversationsParticipantsAttributesSearchParams, options?: RequestOptions): Promise<Schemas.JsonCursorSearchResponse> {
    return this.http.request<Schemas.JsonCursorSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/participants/attributes/search",
      body: params.body,
    });
  }

  /**
   * Get active screen monitoring conversations for the logged in user
   *
   * `GET /api/v2/conversations/screenmonitors`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:screenMonitor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors
   */
  async getConversationsScreenmonitors(options?: RequestOptions): Promise<Schemas.ScreenMonitoringConversationEntityListing> {
    return this.http.request<Schemas.ScreenMonitoringConversationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/screenmonitors",
    });
  }

  /**
   * Get screen monitoring conversation
   *
   * `GET /api/v2/conversations/screenmonitors/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:screenMonitor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors--conversationId-
   */
  async getConversationsScreenmonitor(params: Conversations_getConversationsScreenmonitorParams, options?: RequestOptions): Promise<Schemas.ScreenMonitoringConversation> {
    return this.http.request<Schemas.ScreenMonitoringConversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/screenmonitors/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `GET /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsScreenshareParticipantCommunicationWrapup(params: Conversations_getConversationsScreenshareParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `POST /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsScreenshareParticipantCommunicationWrapup(params: Conversations_postConversationsScreenshareParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * This endpoint is deprecated. Please see the article https://help.genesys.cloud/articles/deprecation-legacy-co-browse-and-screenshare/
   *
   * `PUT /api/v2/conversations/screenshares/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-screenshares--conversationId--recordingstate
   */
  async putConversationsScreenshareRecordingstate(params: Conversations_putConversationsScreenshareRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/screenshares/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get Settings
   *
   * `GET /api/v2/conversations/settings`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-settings
   */
  async getConversationsSettings(options?: RequestOptions): Promise<Schemas.Settings> {
    return this.http.request<Schemas.Settings>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/settings",
    });
  }

  /**
   * Update Settings
   *
   * `PATCH /api/v2/conversations/settings`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-settings
   */
  async patchConversationsSettings(params: Conversations_patchConversationsSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/settings",
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsSocialParticipantCommunicationWrapup(params: Conversations_getConversationsSocialParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsSocialParticipantCommunicationWrapup(params: Conversations_postConversationsSocialParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/socials/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-socials--conversationId--recordingstate
   */
  async putConversationsSocialRecordingstate(params: Conversations_putConversationsSocialRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/socials/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Generate a meetingId for a given conferenceId
   *
   * `POST /api/v2/conversations/videos/meetings`
   * OAuth Scopes: conversations
   * Permissions (ANY): video:video:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos-meetings
   */
  async postConversationsVideosMeetings(params: Conversations_postConversationsVideosMeetingsParams, options?: RequestOptions): Promise<Schemas.MeetingIdRecord> {
    return this.http.request<Schemas.MeetingIdRecord>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/videos/meetings",
      body: params.body,
    });
  }

  /**
   * Gets a record for a given meetingId
   *
   * `GET /api/v2/conversations/videos/meetings/{meetingId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): video:video:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos-meetings--meetingId-
   */
  async getConversationsVideosMeeting(params: Conversations_getConversationsVideosMeetingParams, options?: RequestOptions): Promise<Schemas.MeetingIdRecord> {
    return this.http.request<Schemas.MeetingIdRecord>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/videos/meetings/{meetingId}",
      pathParams: { meetingId: params.meetingId },
    });
  }

  /**
   * Get the wrap-up for this conversation communication.
   *
   * `GET /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async getConversationsVideoParticipantCommunicationWrapup(params: Conversations_getConversationsVideoParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Apply wrap-up for this conversation communication
   *
   * `POST /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
   */
  async postConversationsVideoParticipantCommunicationWrapup(params: Conversations_postConversationsVideoParticipantCommunicationWrapupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PUT /api/v2/conversations/videos/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-videos--conversationId--recordingstate
   */
  async putConversationsVideoRecordingstate(params: Conversations_putConversationsVideoRecordingstateParams, options?: RequestOptions): Promise<"ACTIVE" | "PAUSED" | "NONE"> {
    return this.http.request<"ACTIVE" | "PAUSED" | "NONE">({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/videos/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get conversation
   *
   * `GET /api/v2/conversations/{conversationId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:communication:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId-
   */
  async getConversation(params: Conversations_getConversationParams, options?: RequestOptions): Promise<Schemas.Conversation> {
    return this.http.request<Schemas.Conversation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a conversation by disconnecting all of the participants
   *
   * `DELETE /api/v2/conversations/{conversationId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId-
   */
  async deleteConversation(params: Conversations_deleteConversationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get the access attributes on a conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/accessattributes`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:accessAttributes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--accessattributes
   */
  async getConversationAccessattributes(params: Conversations_getConversationAccessattributesParams, options?: RequestOptions): Promise<Schemas.ConversationAccessAttributesResponse> {
    return this.http.request<Schemas.ConversationAccessAttributesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/accessattributes",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Set the access attributes on a conversation.
   *
   * `PUT /api/v2/conversations/{conversationId}/accessattributes`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:accessAttributes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--accessattributes
   */
  async putConversationAccessattributes(params: Conversations_putConversationAccessattributesParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/accessattributes",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Attempts to manually assign a specified conversation to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.
   *
   * `POST /api/v2/conversations/{conversationId}/assign`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:assign, conversation:call:pull, conversation:callback:assign, conversation:callback:pull, conversation:email:assign, conversation:email:pull, conversation:message:assign, conversation:message:pull, conversation:webchat:assign, conversation:webchat:pull
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--assign
   */
  async postConversationAssign(params: Conversations_postConversationAssignParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/assign",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Barge a conversation creating a barged in conference of connected participants.
   *
   * `POST /api/v2/conversations/{conversationId}/barge`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:call:barge
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--barge
   */
  async postConversationBarge(params: Conversations_postConversationBargeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/barge",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Creates a cobrowse session. Requires "conversation:cobrowse:add" (for web messaging) or "conversation:cobrowsevoice:add" permission.
   *
   * `POST /api/v2/conversations/{conversationId}/cobrowse`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:cobrowse:add, conversation:cobrowseVoice:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--cobrowse
   */
  async postConversationCobrowse(params: Conversations_postConversationCobrowseParams, options?: RequestOptions): Promise<Schemas.CobrowseWebMessagingSession> {
    return this.http.request<Schemas.CobrowseWebMessagingSession>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/cobrowse",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get information of all checklists associated with a conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists
   */
  async getConversationCommunicationAgentchecklists(params: Conversations_getConversationCommunicationAgentchecklistsParams, options?: RequestOptions): Promise<Schemas.AgentChecklistResponseList> {
    return this.http.request<Schemas.AgentChecklistResponseList>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
    });
  }

  /**
   * API invoked to finalize agent checklist evaluation.
   *
   * `POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:agentchecklist:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists-finalize
   */
  async postConversationCommunicationAgentchecklistsFinalize(params: Conversations_postConversationCommunicationAgentchecklistsFinalizeParams, options?: RequestOptions): Promise<Schemas.AgentChecklistResponseList> {
    return this.http.request<Schemas.AgentChecklistResponseList>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get checklist info for a single checklist.
   *
   * `GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
   */
  async getConversationCommunicationAgentchecklist(params: Conversations_getConversationCommunicationAgentchecklistParams, options?: RequestOptions): Promise<Schemas.AgentChecklistResponse> {
    return this.http.request<Schemas.AgentChecklistResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, agentChecklistId: params.agentChecklistId },
    });
  }

  /**
   * Agent Checklist activation API
   *
   * `POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:agentchecklist:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
   */
  async postConversationCommunicationAgentchecklist(params: Conversations_postConversationCommunicationAgentchecklistParams, options?: RequestOptions): Promise<Schemas.AgentChecklistResponse> {
    return this.http.request<Schemas.AgentChecklistResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, agentChecklistId: params.agentChecklistId },
      body: params.body,
    });
  }

  /**
   * API invoked to capture an agent action.
   *
   * `POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:agentchecklist:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--agentaction
   */
  async postConversationCommunicationAgentchecklistAgentaction(params: Conversations_postConversationCommunicationAgentchecklistAgentactionParams, options?: RequestOptions): Promise<Schemas.AgentChecklistResponse> {
    return this.http.request<Schemas.AgentChecklistResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, agentChecklistId: params.agentChecklistId },
      body: params.body,
    });
  }

  /**
   * Create inference job
   *
   * `POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:agentchecklist:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs
   */
  async postConversationCommunicationAgentchecklistJobs(params: Conversations_postConversationCommunicationAgentchecklistJobsParams, options?: RequestOptions): Promise<Schemas.ChecklistInferenceJobCreationResponse> {
    return this.http.request<Schemas.ChecklistInferenceJobCreationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, agentChecklistId: params.agentChecklistId },
      body: params.body,
    });
  }

  /**
   * Get inference job status
   *
   * `GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs--jobId-
   */
  async getConversationCommunicationAgentchecklistJob(params: Conversations_getConversationCommunicationAgentchecklistJobParams, options?: RequestOptions): Promise<Schemas.ChecklistInferenceJobResponse> {
    return this.http.request<Schemas.ChecklistInferenceJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, agentChecklistId: params.agentChecklistId, jobId: params.jobId },
    });
  }

  /**
   * Get messages for communication
   *
   * `GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:internalMessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages
   */
  async getConversationCommunicationInternalmessages(params: Conversations_getConversationCommunicationInternalmessagesParams, options?: RequestOptions): Promise<Schemas.InternalMessageDataEntityListing> {
    return this.http.request<Schemas.InternalMessageDataEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Send internal message
   *
   * Send a new internal message for an existing communication.
   *
   * `POST /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:internalMessaging:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--internalmessages
   */
  async postConversationCommunicationInternalmessages(params: Conversations_postConversationCommunicationInternalmessagesParams, options?: RequestOptions): Promise<Schemas.InternalMessageData> {
    return this.http.request<Schemas.InternalMessageData>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
      body: params.body,
    });
  }

  /**
   * Get message
   *
   * `GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:internalMessaging:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages--messageId-
   */
  async getConversationCommunicationInternalmessage(params: Conversations_getConversationCommunicationInternalmessageParams, options?: RequestOptions): Promise<Schemas.InternalMessageData> {
    return this.http.request<Schemas.InternalMessageData>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId, messageId: params.messageId },
    });
  }

  /**
   * Get a list of custom attributes for a conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/customattributes`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes
   */
  async getConversationCustomattributes(params: Conversations_getConversationCustomattributesParams, options?: RequestOptions): Promise<Schemas.CustomAttributesListing> {
    return this.http.request<Schemas.CustomAttributesListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/customattributes",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Create or update a single custom attributes record. Updating replaces all data with the provided fields.
   *
   * `PUT /api/v2/conversations/{conversationId}/customattributes`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes
   */
  async putConversationCustomattributes(params: Conversations_putConversationCustomattributesParams, options?: RequestOptions): Promise<Schemas.CustomAttributesIdResponse> {
    return this.http.request<Schemas.CustomAttributesIdResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/customattributes",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update a single custom attributes record by amending the data with only the provided fields.
   *
   * `PATCH /api/v2/conversations/{conversationId}/customattributes`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes
   */
  async patchConversationCustomattributes(params: Conversations_patchConversationCustomattributesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/customattributes",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Create or update a list of custom attributes records. Updating replaces all data with the provided fields.
   *
   * `PUT /api/v2/conversations/{conversationId}/customattributes/bulk`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes-bulk
   */
  async putConversationCustomattributesBulk(params: Conversations_putConversationCustomattributesBulkParams, options?: RequestOptions): Promise<Schemas.CustomAttributesBulkUpdateResponseMap> {
    return this.http.request<Schemas.CustomAttributesBulkUpdateResponseMap>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/customattributes/bulk",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update a list of custom attributes record by amending the data with only the provided fields.
   *
   * `PATCH /api/v2/conversations/{conversationId}/customattributes/bulk`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes-bulk
   */
  async patchConversationCustomattributesBulk(params: Conversations_patchConversationCustomattributesBulkParams, options?: RequestOptions): Promise<Schemas.CustomAttributesBulkUpdateResponseMap> {
    return this.http.request<Schemas.CustomAttributesBulkUpdateResponseMap>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/customattributes/bulk",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get custom attributes by id
   *
   * `GET /api/v2/conversations/{conversationId}/customattributes/{attributesId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes--attributesId-
   */
  async getConversationCustomattribute(params: Conversations_getConversationCustomattributeParams, options?: RequestOptions): Promise<Schemas.CustomAttributes> {
    return this.http.request<Schemas.CustomAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/customattributes/{attributesId}",
      pathParams: { conversationId: params.conversationId, attributesId: params.attributesId },
    });
  }

  /**
   * Delete a custom attributes record.
   *
   * `DELETE /api/v2/conversations/{conversationId}/customattributes/{attributesId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:customAttributes:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--customattributes--attributesId-
   */
  async deleteConversationCustomattribute(params: Conversations_deleteConversationCustomattributeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}/customattributes/{attributesId}",
      pathParams: { conversationId: params.conversationId, attributesId: params.attributesId },
    });
  }

  /**
   * Performs a full conversation teardown. Issues disconnect requests for any connected media. Applies a system wrap-up code to any participants that are pending wrap-up. This is not intended to be the normal way of ending interactions but is available in the event of problems with the application to allow a resynchronization of state across all components. It is recommended that users submit a support case if they are relying on this endpoint systematically as there is likely something that needs investigation.
   *
   * `POST /api/v2/conversations/{conversationId}/disconnect`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:disconnect
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--disconnect
   */
  async postConversationDisconnect(params: Conversations_postConversationDisconnectParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/disconnect",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Update a participant.
   *
   * Update conversation participant.
   *
   * `PATCH /api/v2/conversations/{conversationId}/participants/{participantId}`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId-
   */
  async patchConversationParticipant(params: Conversations_patchConversationParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Update the attributes on a conversation participant.
   *
   * `PATCH /api/v2/conversations/{conversationId}/participants/{participantId}/attributes`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId--attributes
   */
  async patchConversationParticipantAttributes(params: Conversations_patchConversationParticipantAttributesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/attributes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Create a new callback for the specified participant on the conversation.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/callbacks`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:callback:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--callbacks
   */
  async postConversationParticipantCallbacks(params: Conversations_postConversationParticipantCallbacksParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/callbacks",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Delete a code used to add a communication to this participant
   *
   * `DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--codes--addCommunicationCode-
   */
  async deleteConversationParticipantCode(params: Conversations_deleteConversationParticipantCodeParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, addCommunicationCode: params.addCommunicationCode },
    });
  }

  /**
   * Sends DTMF to the participant
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/digits`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--digits
   */
  async postConversationParticipantDigits(params: Conversations_postConversationParticipantDigitsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/digits",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Set flagged reason on conversation participant to indicate bad conversation quality.
   *
   * `PUT /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--participants--participantId--flaggedreason
   */
  async putConversationParticipantFlaggedreason(params: Conversations_putConversationParticipantFlaggedreasonParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Remove flagged reason from conversation participant.
   *
   * `DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--flaggedreason
   */
  async deleteConversationParticipantFlaggedreason(params: Conversations_deleteConversationParticipantFlaggedreasonParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Setup internal message communication with user
   *
   * The target user of the digital consultation must have the `conversation:internalMessaging:accept` permission.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:internalMessaging:setupWithUser
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--internalmessages-users-communications
   */
  async postConversationParticipantInternalmessagesUsersCommunications(params: Conversations_postConversationParticipantInternalmessagesUsersCommunicationsParams, options?: RequestOptions): Promise<Schemas.MessagingConferResponse> {
    return this.http.request<Schemas.MessagingConferResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant (Deprecated)
   *
   * This endpoint is deprecated. Use one of the following endpoints instead: /transfer, /replace/agent, /replace/queue, or /replace/contact/external.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace
   */
  async postConversationParticipantReplace(params: Conversations_postConversationParticipantReplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/replace",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified agent
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferAgent
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-agent
   */
  async postConversationParticipantReplaceAgent(params: Conversations_postConversationParticipantReplaceAgentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the an external contact
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternalContact
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-contact-external
   */
  async postConversationParticipantReplaceContactExternal(params: Conversations_postConversationParticipantReplaceContactExternalParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the an external contact (Deprecated)
   *
   * This endpoint is deprecated. Use /replace/contact/external endpoint instead.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/external`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternal
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-external
   */
  async postConversationParticipantReplaceExternal(params: Conversations_postConversationParticipantReplaceExternalParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/replace/external",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Replace this participant with the specified queue
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferQueue
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-queue
   */
  async postConversationParticipantReplaceQueue(params: Conversations_postConversationParticipantReplaceQueueParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get a list of secure sessions for this participant.
   *
   * `GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
   */
  async getConversationParticipantSecureivrsessions(params: Conversations_getConversationParticipantSecureivrsessionsParams, options?: RequestOptions): Promise<Schemas.SecureSessionEntityListing> {
    return this.http.request<Schemas.SecureSessionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Create secure IVR session. Only a participant in the conversation can invoke a secure IVR.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
   */
  async postConversationParticipantSecureivrsessions(params: Conversations_postConversationParticipantSecureivrsessionsParams, options?: RequestOptions): Promise<Schemas.SecureSession> {
    return this.http.request<Schemas.SecureSession>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Fetch info on a secure session
   *
   * `GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions--secureSessionId-
   */
  async getConversationParticipantSecureivrsession(params: Conversations_getConversationParticipantSecureivrsessionParams, options?: RequestOptions): Promise<Schemas.SecureSession> {
    return this.http.request<Schemas.SecureSession>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, secureSessionId: params.secureSessionId },
    });
  }

  /**
   * Replace this participant by another one using the address of the destination.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/transfer`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:communication:blindTransfer
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--transfer
   */
  async postConversationParticipantTransfer(params: Conversations_postConversationParticipantTransferParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/transfer",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      body: params.body,
    });
  }

  /**
   * Get the wrap-up for this conversation participant.
   *
   * `GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapup`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapup
   */
  async getConversationParticipantWrapup(params: Conversations_getConversationParticipantWrapupParams, options?: RequestOptions): Promise<Schemas.AssignedWrapupCode> {
    return this.http.request<Schemas.AssignedWrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/wrapup",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of wrapup codes for this conversation participant
   *
   * `GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes`
   * OAuth Scopes: conversations, conversations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapupcodes
   */
  async getConversationParticipantWrapupcodes(params: Conversations_getConversationParticipantWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Update a conversation by setting its recording state
   *
   * `PATCH /api/v2/conversations/{conversationId}/recordingstate`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:recording:pauseOthers
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--recordingstate
   */
  async patchConversationRecordingstate(params: Conversations_patchConversationRecordingstateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/recordingstate",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get the secure attributes on a conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/secureattributes`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:participant:attributesview
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--secureattributes
   */
  async getConversationSecureattributes(params: Conversations_getConversationSecureattributesParams, options?: RequestOptions): Promise<Schemas.ConversationSecureAttributes> {
    return this.http.request<Schemas.ConversationSecureAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/secureattributes",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Set the secure attributes on a conversation.
   *
   * `PUT /api/v2/conversations/{conversationId}/secureattributes`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:attributesedit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--secureattributes
   */
  async putConversationSecureattributes(params: Conversations_putConversationSecureattributesParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/secureattributes",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update the secure attributes on a conversation.
   *
   * `PATCH /api/v2/conversations/{conversationId}/secureattributes`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:participant:attributesedit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--secureattributes
   */
  async patchConversationSecureattributes(params: Conversations_patchConversationSecureattributesParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/secureattributes",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get all suggestions for a conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/suggestions`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:suggestion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions
   */
  async getConversationSuggestions(params: Conversations_getConversationSuggestionsParams, options?: RequestOptions): Promise<Schemas.SuggestionListing> {
    return this.http.request<Schemas.SuggestionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/suggestions",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Suggestion feedback.
   *
   * Google Agent Assist offering within Genesys will no longer be supported
   *
   * `POST /api/v2/conversations/{conversationId}/suggestions/feedback`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:suggestionFeedback:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions-feedback
   */
  async postConversationSuggestionsFeedback(params: Conversations_postConversationSuggestionsFeedbackParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/suggestions/feedback",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get Suggestion.
   *
   * `GET /api/v2/conversations/{conversationId}/suggestions/{suggestionId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:suggestion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions--suggestionId-
   */
  async getConversationSuggestion(params: Conversations_getConversationSuggestionParams, options?: RequestOptions): Promise<Schemas.Suggestion> {
    return this.http.request<Schemas.Suggestion>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/suggestions/{suggestionId}",
      pathParams: { conversationId: params.conversationId, suggestionId: params.suggestionId },
    });
  }

  /**
   * Update a suggestion.
   *
   * `PATCH /api/v2/conversations/{conversationId}/suggestions/{suggestionId}`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:suggestion:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--suggestions--suggestionId-
   */
  async patchConversationSuggestion(params: Conversations_patchConversationSuggestionParams, options?: RequestOptions): Promise<Schemas.Suggestion> {
    return this.http.request<Schemas.Suggestion>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/suggestions/{suggestionId}",
      pathParams: { conversationId: params.conversationId, suggestionId: params.suggestionId },
      body: params.body,
    });
  }

  /**
   * Save an engagement on the suggestion.
   *
   * `POST /api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:suggestionEngagement:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions--suggestionId--engagement
   */
  async postConversationSuggestionEngagement(params: Conversations_postConversationSuggestionEngagementParams, options?: RequestOptions): Promise<Schemas.SuggestionEngagement> {
    return this.http.request<Schemas.SuggestionEngagement>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement",
      pathParams: { conversationId: params.conversationId, suggestionId: params.suggestionId },
      body: params.body,
    });
  }

  /**
   * Get the summaries of the conversation.
   *
   * `GET /api/v2/conversations/{conversationId}/summaries`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:summary:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries
   */
  async getConversationSummaries(params: Conversations_getConversationSummariesParams, options?: RequestOptions): Promise<Schemas.ConversationSummariesGetResponse> {
    return this.http.request<Schemas.ConversationSummariesGetResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/summaries",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get a single conversation summary by ID.
   *
   * `GET /api/v2/conversations/{conversationId}/summaries/{summaryId}`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ALL): conversation:summary:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries--summaryId-
   */
  async getConversationSummary(params: Conversations_getConversationSummaryParams, options?: RequestOptions): Promise<Schemas.ConversationSummary> {
    return this.http.request<Schemas.ConversationSummary>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/summaries/{summaryId}",
      pathParams: { conversationId: params.conversationId, summaryId: params.summaryId },
    });
  }

  /**
   * Update agent's engagement for the summary.
   *
   * `PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:summaryEngagement:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--engagements
   */
  async patchConversationSummaryEngagements(params: Conversations_patchConversationSummaryEngagementsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements",
      pathParams: { conversationId: params.conversationId, summaryId: params.summaryId },
      body: params.body,
    });
  }

  /**
   * Submit feedback for the summary.
   *
   * `POST /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:summaryFeedback:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--summaries--summaryId--feedback
   */
  async postConversationSummaryFeedback(params: Conversations_postConversationSummaryFeedbackParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback",
      pathParams: { conversationId: params.conversationId, summaryId: params.summaryId },
      body: params.body,
    });
  }

  /**
   * Update the feedback for the summary.
   *
   * `PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback`
   * OAuth Scopes: conversations
   * Permissions (ALL): conversation:summaryFeedback:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--feedback
   */
  async patchConversationSummaryFeedback(params: Conversations_patchConversationSummaryFeedbackParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback",
      pathParams: { conversationId: params.conversationId, summaryId: params.summaryId },
      body: params.body,
    });
  }

  /**
   * Update the tags on a conversation.
   *
   * `PUT /api/v2/conversations/{conversationId}/tags`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:externalTag:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--tags
   */
  async putConversationTags(params: Conversations_putConversationTagsParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/tags",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Update the utilization label on a conversation. When there is no value provided, the system default label is applied
   *
   * `PATCH /api/v2/conversations/{conversationId}/utilizationlabel`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:utilizationLabel:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--utilizationlabel
   */
  async patchConversationUtilizationlabel(params: Conversations_patchConversationUtilizationlabelParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PATCH",
      path: "/api/v2/conversations/{conversationId}/utilizationlabel",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

}
