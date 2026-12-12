/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Architect (architect)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Architect_getArchitectCapabilitiesParams {
  query?: {
    /** Categories to return */
    expand?: ("actions" | "datatypes" | "dependencytypes" | "features" | "flowtypes" | "functions" | "languages" | "operators" | "organization")[];
    /** Language ID */
    language?: string[];
  };
}

export interface Architect_getArchitectDependencytrackingParams {
  query: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Object name to search for */
    name: string;
    /** Object type(s) to search for */
    objectType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Include resources each result item consumes */
    consumedResources?: boolean;
    /** Include resources that consume each result item */
    consumingResources?: boolean;
    /** Types of consumed resources to return, if consumed resources are requested */
    consumedResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Types of consuming resources to return, if consuming resources are requested */
    consumingResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
  };
}

export interface Architect_getArchitectDependencytrackingConsumedresourcesParams {
  query: {
    /** Consuming object ID */
    id: string;
    /** Consuming object version */
    version: string;
    /** Consuming object type.  Only versioned types are allowed here. */
    objectType: "ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE";
    /** Types of consumed resources to show. */
    resourceType?: string[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_getArchitectDependencytrackingConsumingresourcesParams {
  query: {
    /** Consumed object ID */
    id: string;
    /** Consumed object type */
    objectType: "ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE";
    /** Types of consuming resources to show.  Only versioned types are allowed here. */
    resourceType?: string[];
    /** Object version */
    version?: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Show only checkedIn or published flows */
    flowFilter?: "checkedIn" | "published";
  };
}

export interface Architect_getArchitectDependencytrackingDeletedresourceconsumersParams {
  query?: {
    /** Name to search for */
    name?: string;
    /** Object type(s) to search for */
    objectType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Show only checkedIn or published flows */
    flowFilter?: "checkedIn" | "published";
    /** Return consumed resources? */
    consumedResources?: boolean;
    /** Resource type(s) to return */
    consumedResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_getArchitectDependencytrackingObjectParams {
  query: {
    /** Object ID */
    id: string;
    /** Object version */
    version?: string;
    /** Object type */
    objectType?: "ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE";
    /** Include resources this item consumes */
    consumedResources?: boolean;
    /** Include resources that consume this item */
    consumingResources?: boolean;
    /** Types of consumed resources to return, if consumed resources are requested */
    consumedResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Types of consuming resources to return, if consuming resources are requested */
    consumingResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Indicate that this is going to look up a consumed resource object */
    consumedResourceRequest?: boolean;
  };
}

export interface Architect_getArchitectDependencytrackingTypesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_getArchitectDependencytrackingTypeParams {
  /** Type ID */
  typeId: string;
}

export interface Architect_getArchitectDependencytrackingUpdatedresourceconsumersParams {
  query?: {
    /** Name to search for */
    name?: string;
    /** Object type(s) to search for */
    objectType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Return consumed resources? */
    consumedResources?: boolean;
    /** Resource type(s) to return */
    consumedResourceType?: ("ACDLANGUAGE" | "ACDSKILL" | "ACDWRAPUPCODE" | "AGENTICVIRTUALAGENT" | "AGENTICVIRTUALAGENTVERSION" | "AUDIOCONNECTORBOT" | "BOTCONNECTORBOT" | "BOTCONNECTORINTEGRATION" | "BOTFLOW" | "BRIDGEACTION" | "BUSINESSPROCESSFLOW" | "COMMONMODULEFLOW" | "COMPOSERSCRIPT" | "CONTACTLIST" | "CONVERSATIONCUSTOMATTRIBUTESCHEMA" | "CONVERSATIONSUMMARYSETTING" | "CUSTOMERSEGMENT" | "DATAACTION" | "DATATABLE" | "DECISIONTABLE" | "DIALOGENGINEBOT" | "DIALOGENGINEBOTVERSION" | "DIALOGFLOWAGENT" | "DIALOGFLOWCXAGENT" | "DIGITALAUDIO" | "DIGITALBOTCONNECTOR" | "DIGITALBOTCONNECTORINTEGRATION" | "DIGITALBOTFLOW" | "DIVISION" | "EMAILROUTE" | "EMAILSENDFLOW" | "EMERGENCYGROUP" | "EXTERNALMCPSERVERINTEGRATION" | "EXTERNALMCPTOOL" | "FILE" | "FLOWACTION" | "FLOWDATATYPE" | "FLOWMILESTONE" | "FLOWOUTCOME" | "GRAMMAR" | "GROUP" | "GUIDE" | "GUIDEVERSION" | "IMAGE" | "INBOUNDCALLFLOW" | "INBOUNDCHATFLOW" | "INBOUNDEMAILFLOW" | "INBOUNDSHORTMESSAGEFLOW" | "INQUEUECALLFLOW" | "INQUEUEEMAILFLOW" | "INQUEUESHORTMESSAGEFLOW" | "IVRCONFIGURATION" | "KNOWLEDGEBASE" | "KNOWLEDGEBASEDOCUMENT" | "KNOWLEDGESETTING" | "LANGUAGE" | "LEXBOT" | "LEXBOTALIAS" | "LEXV2BOT" | "LEXV2BOTALIAS" | "NLUDOMAIN" | "NUANCEMIXBOT" | "NUANCEMIXINTEGRATION" | "OAUTHCLIENT" | "OUTBOUNDCALLFLOW" | "QUEUE" | "RECORDINGPOLICY" | "RESPONSE" | "RESPONSEASSET" | "SCHEDULE" | "SCHEDULEGROUP" | "SECUREACTION" | "SECURECALLFLOW" | "SMSPHONENUMBER" | "STTENGINE" | "SURVEYFORM" | "SURVEYFORMCONTEXT" | "SURVEYINVITEFLOW" | "SYSTEMPROMPT" | "TTSENGINE" | "TTSVOICE" | "USER" | "USERPROMPT" | "UTILIZATIONLABEL" | "VIDEO" | "VOICEFLOW" | "VOICEMAILFLOW" | "VOICESURVEYFLOW" | "WIDGET" | "WORKFLOW" | "WORKITEMFLOW" | "WORKTYPE")[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_getArchitectEmergencygroupsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name of the Emergency Group to filter by. */
    name?: string;
  };
}

export interface Architect_postArchitectEmergencygroupsParams {
  body: Schemas.EmergencyGroup;
}

export interface Architect_getArchitectEmergencygroupsDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID of the Emergency Groups to filter by. */
    id?: string[];
    /** Name of the Emergency Group to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_getArchitectEmergencygroupParams {
  /** Emergency group ID */
  emergencyGroupId: string;
}

export interface Architect_putArchitectEmergencygroupParams {
  /** Emergency group ID */
  emergencyGroupId: string;
  body: Schemas.EmergencyGroup;
}

export interface Architect_deleteArchitectEmergencygroupParams {
  /** Emergency group ID */
  emergencyGroupId: string;
}

export interface Architect_getArchitectGrammarsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: "description" | "id" | "name";
    /** Sort order */
    sortOrder?: "asc" | "desc";
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** Include grammar language file URLs */
    includeFileUrls?: boolean;
  };
}

export interface Architect_postArchitectGrammarsParams {
  body: Schemas.Grammar;
}

export interface Architect_getArchitectGrammarParams {
  /** grammar ID */
  grammarId: string;
  query?: {
    /** Include grammar language file URLs */
    includeFileUrls?: boolean;
  };
}

export interface Architect_patchArchitectGrammarParams {
  /** grammar ID */
  grammarId: string;
  body?: Schemas.Grammar;
}

export interface Architect_deleteArchitectGrammarParams {
  /** grammar ID */
  grammarId: string;
}

export interface Architect_postArchitectGrammarLanguagesParams {
  /** Grammar ID */
  grammarId: string;
  body: Schemas.GrammarLanguage;
}

export interface Architect_getArchitectGrammarLanguageParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_patchArchitectGrammarLanguageParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
  body?: Schemas.GrammarLanguageUpdate;
}

export interface Architect_deleteArchitectGrammarLanguageParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_postArchitectGrammarLanguageFilesDtmfParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
  /** query */
  body: Schemas.GrammarFileUploadRequest;
}

export interface Architect_deleteArchitectGrammarLanguageFilesDtmfParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_postArchitectGrammarLanguageFilesVoiceParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
  /** query */
  body: Schemas.GrammarFileUploadRequest;
}

export interface Architect_deleteArchitectGrammarLanguageFilesVoiceParams {
  /** Grammar ID */
  grammarId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_getArchitectIvrsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name of the IVR to filter by. */
    name?: string;
    /** The phone number of the IVR to filter by. */
    dnis?: string;
    /** The Schedule Group of the IVR to filter by. */
    scheduleGroup?: string;
    /** Which fields, if any, to expand */
    expand?: "identityresolution"[];
  };
}

export interface Architect_postArchitectIvrsParams {
  body: Schemas.IVR;
}

export interface Architect_getArchitectIvrsDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID of the IVR to filter by. */
    id?: string[];
    /** Name of the IVR to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_getArchitectIvrParams {
  /** IVR id */
  ivrId: string;
}

export interface Architect_putArchitectIvrParams {
  /** IVR id */
  ivrId: string;
  body: Schemas.IVR;
}

export interface Architect_deleteArchitectIvrParams {
  /** IVR id */
  ivrId: string;
}

export interface Architect_getArchitectIvrIdentityresolutionParams {
  /** IVR id */
  ivrId: string;
}

export interface Architect_putArchitectIvrIdentityresolutionParams {
  /** IVR id */
  ivrId: string;
  body: Schemas.IVRIdentityResolutionConfig;
}

export interface Architect_getArchitectPromptsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Name */
    name?: string[];
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Include the media URIs for each resource */
    includeMediaUris?: boolean;
    /** Include the resources for each system prompt */
    includeResources?: boolean;
    /** Filter the resources down to the provided languages */
    language?: string[];
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_postArchitectPromptsParams {
  body: Schemas.Prompt;
}

export interface Architect_deleteArchitectPromptsParams {
  query: {
    /** List of Prompt IDs */
    id: string[];
  };
}

export interface Architect_getArchitectPromptParams {
  /** Prompt ID */
  promptId: string;
  query?: {
    /** Include the media URIs for each resource */
    includeMediaUris?: boolean;
    /** Include the resources for each system prompt */
    includeResources?: boolean;
    /** Filter the resources down to the provided languages */
    language?: string[];
  };
}

export interface Architect_putArchitectPromptParams {
  /** Prompt ID */
  promptId: string;
  body: Schemas.Prompt;
}

export interface Architect_deleteArchitectPromptParams {
  /** Prompt ID */
  promptId: string;
  query?: {
    /** Whether or not to delete all the prompt resources */
    allResources?: boolean;
  };
}

export interface Architect_postArchitectPromptHistoryParams {
  /** Prompt ID */
  promptId: string;
}

export interface Architect_getArchitectPromptHistoryHistoryIdParams {
  /** Prompt ID */
  promptId: string;
  /** History request ID */
  historyId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort order */
    sortOrder?: string;
    /** Sort by */
    sortBy?: "action" | "timestamp" | "user";
    /** Flow actions to include (omit to include all) */
    action?: ("checkin" | "checkout" | "create" | "deactivate" | "debug" | "delete" | "publish" | "revert" | "save")[];
  };
}

export interface Architect_getArchitectPromptResourcesParams {
  /** Prompt ID */
  promptId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_postArchitectPromptResourcesParams {
  /** Prompt ID */
  promptId: string;
  body: Schemas.PromptAssetCreate;
}

export interface Architect_getArchitectPromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_putArchitectPromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
  body: Schemas.PromptAsset;
}

export interface Architect_deleteArchitectPromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_deleteArchitectPromptResourceAudioParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_getArchitectSchedulegroupsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name of the Schedule Group to filter by. */
    name?: string;
    /** A comma-delimited list of Schedule IDs to filter by. */
    scheduleIds?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_postArchitectSchedulegroupsParams {
  body: Schemas.ScheduleGroup;
}

export interface Architect_getArchitectSchedulegroupsDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID of the schedule group to filter by. */
    id?: string[];
    /** Name of the schedule group to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_getArchitectSchedulegroupParams {
  /** Schedule group ID */
  scheduleGroupId: string;
}

export interface Architect_putArchitectSchedulegroupParams {
  /** Schedule group ID */
  scheduleGroupId: string;
  body: Schemas.ScheduleGroup;
}

export interface Architect_deleteArchitectSchedulegroupParams {
  /** Schedule group ID */
  scheduleGroupId: string;
}

export interface Architect_getArchitectSchedulesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name of the Schedule to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_postArchitectSchedulesParams {
  body: Schemas.Schedule;
}

export interface Architect_getArchitectSchedulesDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID of the schedule group to filter by. */
    id?: string[];
    /** Name of the schedule group to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Architect_getArchitectScheduleParams {
  /** Schedule ID */
  scheduleId: string;
}

export interface Architect_putArchitectScheduleParams {
  /** Schedule ID */
  scheduleId: string;
  body: Schemas.Schedule;
}

export interface Architect_deleteArchitectScheduleParams {
  /** Schedule ID */
  scheduleId: string;
}

export interface Architect_getArchitectSystempromptsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name */
    name?: string;
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** Include the media URIs for each resource */
    includeMediaUris?: boolean;
    /** Include the resources for each system prompt */
    includeResources?: boolean;
    /** Filter the resources down to the provided languages */
    language?: string[];
  };
}

export interface Architect_getArchitectSystempromptParams {
  /** promptId */
  promptId: string;
  query?: {
    /** Include the media URIs for each resource */
    includeMediaUris?: boolean;
    /** Include the resources for each system prompt */
    includeResources?: boolean;
    /** Filter the resources down to the provided languages */
    language?: string[];
  };
}

export interface Architect_postArchitectSystempromptHistoryParams {
  /** promptId */
  promptId: string;
}

export interface Architect_getArchitectSystempromptHistoryHistoryIdParams {
  /** promptId */
  promptId: string;
  /** History request ID */
  historyId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort order */
    sortOrder?: string;
    /** Sort by */
    sortBy?: "action" | "timestamp" | "user";
    /** Flow actions to include (omit to include all) */
    action?: ("checkin" | "checkout" | "create" | "deactivate" | "debug" | "delete" | "publish" | "revert" | "save")[];
  };
}

export interface Architect_getArchitectSystempromptResourcesParams {
  /** Prompt ID */
  promptId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface Architect_postArchitectSystempromptResourcesParams {
  /** Prompt ID */
  promptId: string;
  body: Schemas.SystemPromptAsset;
}

export interface Architect_getArchitectSystempromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_putArchitectSystempromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
  body: Schemas.SystemPromptAsset;
}

export interface Architect_deleteArchitectSystempromptResourceParams {
  /** Prompt ID */
  promptId: string;
  /** Language */
  languageCode: string;
}

export interface Architect_getFlowsParams {
  query?: {
    /** Type */
    type?: ("bot" | "businessprocess" | "commonmodule" | "digitalbot" | "emailsend" | "inboundcall" | "inboundchat" | "inboundemail" | "inboundshortmessage" | "outboundcall" | "inqueuecall" | "inqueueemail" | "inqueueshortmessage" | "speech" | "securecall" | "surveyinvite" | "voice" | "voicemail" | "voicesurvey" | "workflow" | "workitem")[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID. Deprecated, use GET /api/v2/flows/lookup with the ids parameter instead */
    id?: string[];
    /** Name */
    name?: string;
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** Publish version ID */
    publishVersionId?: string;
    /** Editable by */
    editableBy?: string;
    /** Locked by */
    lockedBy?: string;
    /** Locked by client ID */
    lockedByClientId?: string;
    /** Secure */
    secure?: "any" | "checkedin" | "published";
    /** Include deleted */
    deleted?: boolean;
    /** Include variable schemas */
    includeSchemas?: boolean;
    /** Include/exclude virtual agent flows */
    virtualAgentEnabled?: boolean;
    /** Published after */
    publishedAfter?: string;
    /** Published before */
    publishedBefore?: string;
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_postFlowsParams {
  body: Schemas.Flow;
  query?: {
    /** Language */
    language?: string;
  };
}

export interface Architect_deleteFlowsParams {
  query: {
    /** List of Flow IDs */
    id: string[];
  };
}

export interface Architect_postFlowsActionsCheckinParams {
  query: {
    /** Flow ID */
    flow: string;
  };
}

export interface Architect_postFlowsActionsCheckoutParams {
  query: {
    /** Flow ID */
    flow: string;
  };
}

export interface Architect_postFlowsActionsDeactivateParams {
  query: {
    /** Flow ID */
    flow: string;
  };
}

export interface Architect_postFlowsActionsPublishParams {
  query: {
    /** Flow ID */
    flow: string;
    /** version */
    version?: string;
  };
}

export interface Architect_postFlowsActionsRevertParams {
  query: {
    /** Flow ID */
    flow: string;
  };
}

export interface Architect_postFlowsActionsUnlockParams {
  query: {
    /** Flow ID */
    flow: string;
  };
}

export interface Architect_getFlowsDatatablesParams {
  query?: {
    /** Expand instructions for the result */
    expand?: "schema";
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: "id" | "name";
    /** Sort order */
    sortOrder?: string;
    /** division ID(s) */
    divisionId?: string[];
    /** Filter by Name. The wildcard character * is supported within the filter. Matches are case-insensitive. */
    name?: string;
  };
}

export interface Architect_postFlowsDatatablesParams {
  /** datatable json-schema */
  body: Schemas.DataTable;
}

export interface Architect_getFlowsDatatablesDivisionviewsParams {
  query?: {
    /** Expand instructions for the result */
    expand?: "schema";
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: "id" | "name";
    /** Sort order */
    sortOrder?: string;
    /** division ID(s) */
    divisionId?: string[];
    /** Filter by Name. The wildcard character * is supported within the filter. Matches are case-insensitive. */
    name?: string;
  };
}

export interface Architect_getFlowsDatatablesDivisionviewParams {
  /** id of datatable */
  datatableId: string;
  query?: {
    /** Expand instructions for the result */
    expand?: "schema";
  };
}

export interface Architect_getFlowsDatatableParams {
  /** id of datatable */
  datatableId: string;
  query?: {
    /** Expand instructions for the result */
    expand?: "schema";
  };
}

export interface Architect_putFlowsDatatableParams {
  /** id of datatable */
  datatableId: string;
  /** datatable json-schema */
  body: Schemas.DataTable;
  query?: {
    /** Expand instructions for the result */
    expand?: "schema";
  };
}

export interface Architect_deleteFlowsDatatableParams {
  /** id of datatable */
  datatableId: string;
  query?: {
    /** force delete, even if in use */
    force?: boolean;
  };
}

export interface Architect_postFlowsDatatableExportJobsParams {
  /** id of datatable */
  datatableId: string;
}

export interface Architect_getFlowsDatatableExportJobParams {
  /** id of datatable */
  datatableId: string;
  /** id of export job */
  exportJobId: string;
}

export interface Architect_postFlowsDatatableImportCsvJobsParams {
  /** id of datatable */
  datatableId: string;
  /** import job information */
  body: Schemas.DataTableImportJob;
}

export interface Architect_getFlowsDatatableImportJobsParams {
  /** id of datatable */
  datatableId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Architect_postFlowsDatatableImportJobsParams {
  /** id of datatable */
  datatableId: string;
  /** import job information */
  body: Schemas.DataTableImportJob;
}

export interface Architect_getFlowsDatatableImportJobParams {
  /** id of datatable */
  datatableId: string;
  /** id of import job */
  importJobId: string;
}

export interface Architect_getFlowsDatatableRowsParams {
  /** id of datatable */
  datatableId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** If true returns just the key value of the row */
    showbrief?: boolean;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Architect_postFlowsDatatableRowsParams {
  /** id of datatable */
  datatableId: string;
  body: { [key: string]: { [key: string]: unknown } };
}

export interface Architect_getFlowsDatatableRowParams {
  /** id of datatable */
  datatableId: string;
  /** The key for the row */
  rowId: string;
  query?: {
    /** if true returns just the key field for the row */
    showbrief?: boolean;
  };
}

export interface Architect_putFlowsDatatableRowParams {
  /** id of datatable */
  datatableId: string;
  /** the key for the row */
  rowId: string;
  /** datatable row */
  body?: { [key: string]: { [key: string]: unknown } };
}

export interface Architect_deleteFlowsDatatableRowParams {
  /** id of datatable */
  datatableId: string;
  /** the key for the row */
  rowId: string;
}

export interface Architect_getFlowsDivisionviewsParams {
  query?: {
    /** Type */
    type?: ("bot" | "businessprocess" | "commonmodule" | "digitalbot" | "emailsend" | "inboundcall" | "inboundchat" | "inboundemail" | "inboundshortmessage" | "outboundcall" | "inqueuecall" | "inqueueemail" | "inqueueshortmessage" | "speech" | "securecall" | "surveyinvite" | "voice" | "voicemail" | "voicesurvey" | "workflow" | "workitem")[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** Publish version ID */
    publishVersionId?: string;
    /** Published after */
    publishedAfter?: string;
    /** Published before */
    publishedBefore?: string;
    /** division ID(s) */
    divisionId?: string[];
    /** Include variable schemas */
    includeSchemas?: boolean;
  };
}

export interface Architect_postFlowsExecutionsParams {
  body: Schemas.FlowExecutionLaunchRequest;
}

export interface Architect_getFlowsExecutionParams {
  /** flow execution ID */
  flowExecutionId: string;
}

export interface Architect_postFlowsExportJobsParams {
  body: Schemas.RegisterArchitectExportJob;
}

export interface Architect_getFlowsExportJobParams {
  /** Job ID */
  jobId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "messages"[];
  };
}

export interface Architect_postFlowsInstancesJobsParams {
  /** Requested Flow Ids */
  body: Schemas.ExecutionDataRequest;
  query?: {
    /** Expand various query types. */
    expand?: "bots" | "dataActions";
  };
}

export interface Architect_getFlowsInstancesJobParams {
  /** The asynchronous job ID */
  jobId: string;
}

export interface Architect_postFlowsInstancesQueryParams {
  /** query */
  body: Schemas.CriteriaQuery;
  query?: {
    /** indexes only */
    indexOnly?: boolean;
    /** number of results to return */
    pageSize?: number;
  };
}

export interface Architect_getFlowsInstancesQuerycapabilitiesParams {
  query?: {
    /** Expand various query types. */
    expand?: "flow" | "action";
  };
}

export interface Architect_patchFlowsInstancesSettingsExecutiondataParams {
  /** New Execution Data Setting */
  body: Schemas.ExecutionDataSettingsRequest;
}

export interface Architect_getFlowsInstancesSettingsLoglevelsParams {
  query?: {
    /** Expand instructions for the result */
    expand?: ("name" | "type" | "logLevelCharacteristics.characteristics")[];
    /** Page number */
    pageNumber?: number;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Architect_getFlowsInstancesSettingsLoglevelsDefaultParams {
  query?: {
    /** Expand instructions for the result */
    expand?: "logLevelCharacteristics.characteristics"[];
  };
}

export interface Architect_putFlowsInstancesSettingsLoglevelsDefaultParams {
  /** New LogLevel settings */
  body: Schemas.FlowLogLevelRequest;
  query?: {
    /** Expand instructions for the result */
    expand?: "logLevelCharacteristics.characteristics"[];
  };
}

export interface Architect_getFlowsInstanceParams {
  /** Instance ID */
  instanceId: string;
  query?: {
    /** Expand various details. */
    expand?: "bots" | "dataActions";
  };
}

export interface Architect_postFlowsJobsParams {
  body?: Schemas.RegisterArchitectJobRequest;
}

export interface Architect_getFlowsJobParams {
  /** Job ID */
  jobId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "messages"[];
  };
}

export interface Architect_getFlowsLookupParams {
  query: {
    /** Flow ID(s) */
    id: string[];
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface Architect_getFlowsMilestonesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_postFlowsMilestonesParams {
  body?: Schemas.FlowMilestone;
}

export interface Architect_getFlowsMilestonesDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_getFlowsMilestoneParams {
  /** flow milestone ID */
  milestoneId: string;
}

export interface Architect_putFlowsMilestoneParams {
  /** flow milestone ID */
  milestoneId: string;
  body?: Schemas.FlowMilestone;
}

export interface Architect_deleteFlowsMilestoneParams {
  /** flow milestone ID */
  milestoneId: string;
}

export interface Architect_getFlowsOutcomesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** Description */
    description?: string;
    /** Name or description */
    nameOrDescription?: string;
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_postFlowsOutcomesParams {
  body?: Schemas.FlowOutcome;
}

export interface Architect_getFlowsOutcomesDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID */
    id?: string[];
    /** Name */
    name?: string;
    /** division ID(s) */
    divisionId?: string[];
  };
}

export interface Architect_getFlowsOutcomeParams {
  /** flow outcome ID */
  flowOutcomeId: string;
}

export interface Architect_putFlowsOutcomeParams {
  /** flow outcome ID */
  flowOutcomeId: string;
  body?: Schemas.FlowOutcome;
}

export interface Architect_postFlowsValidateJobsParams {
  body: Schemas.RegisterArchitectValidateJob;
}

export interface Architect_getFlowsValidateJobParams {
  /** Job ID */
  jobId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "messages"[];
  };
}

export interface Architect_getFlowParams {
  /** Flow ID */
  flowId: string;
  query?: {
    /** Deleted flows */
    deleted?: boolean;
  };
}

export interface Architect_putFlowParams {
  /** Flow ID */
  flowId: string;
  body: Schemas.Flow;
}

export interface Architect_deleteFlowParams {
  /** Flow ID */
  flowId: string;
}

export interface Architect_postFlowHistoryParams {
  /** Flow ID */
  flowId: string;
}

export interface Architect_getFlowHistoryHistoryIdParams {
  /** Flow ID */
  flowId: string;
  /** History request ID */
  historyId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort order */
    sortOrder?: string;
    /** Sort by */
    sortBy?: "action" | "timestamp" | "user";
    /** Flow actions to include (omit to include all) */
    action?: ("checkin" | "checkout" | "create" | "deactivate" | "debug" | "delete" | "publish" | "revert" | "save")[];
  };
}

export interface Architect_getFlowInstancesSettingsLoglevelsParams {
  /** The flow id to get the loglevel for */
  flowId: string;
  query?: {
    /** Expand instructions for the result */
    expand?: ("name" | "type" | "logLevelCharacteristics.characteristics")[];
  };
}

export interface Architect_postFlowInstancesSettingsLoglevelsParams {
  /** The flow id to set the loglevel for */
  flowId: string;
  /** New LogLevel settings */
  body: Schemas.FlowLogLevelRequest;
  query?: {
    /** Expand instructions for the result */
    expand?: ("name" | "type" | "logLevelCharacteristics.characteristics")[];
  };
}

export interface Architect_putFlowInstancesSettingsLoglevelsParams {
  /** The flow id to edit the loglevel for */
  flowId: string;
  /** New LogLevel settings */
  body: Schemas.FlowLogLevelRequest;
  query?: {
    /** Expand instructions for the result */
    expand?: ("name" | "type" | "logLevelCharacteristics.characteristics")[];
  };
}

export interface Architect_deleteFlowInstancesSettingsLoglevelsParams {
  /** The flow id to delete the loglevel for */
  flowId: string;
}

export interface Architect_getFlowLatestconfigurationParams {
  /** Flow ID */
  flowId: string;
  query?: {
    /** Deleted flows */
    deleted?: boolean;
  };
}

export interface Architect_getFlowVersionsParams {
  /** Flow ID */
  flowId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Include Deleted flows */
    deleted?: boolean;
  };
}

export interface Architect_postFlowVersionsParams {
  /** Flow ID */
  flowId: string;
  body: { [key: string]: { [key: string]: unknown } };
}

export interface Architect_getFlowVersionParams {
  /** Flow ID */
  flowId: string;
  /** Version ID */
  versionId: string;
  query?: {
    /** Deleted flows */
    deleted?: string;
  };
}

export interface Architect_getFlowVersionConfigurationParams {
  /** Flow ID */
  flowId: string;
  /** Version ID */
  versionId: string;
  query?: {
    /** Deleted flows */
    deleted?: string;
  };
}

export interface Architect_getFlowVersionHealthParams {
  /** Flow ID. */
  flowId: string;
  /** Version ID. */
  versionId: string;
  query?: {
    /** Language to filter for */
    language?: "en-us" | "en-gb" | "en-au" | "en-za" | "en-nz" | "en-ie" | "fr-ca" | "fr-fr" | "es-us" | "es-es" | "es-mx" | "de-de" | "it-it" | "pt-br" | "pt-pt" | "nl-nl";
  };
}

export interface Architect_getFlowVersionIntentHealthParams {
  /** Flow ID. */
  flowId: string;
  /** Version ID. */
  versionId: string;
  /** Intent ID. */
  intentId: string;
  query: {
    /** Language to filter for */
    language: "en-us" | "en-gb" | "en-au" | "en-za" | "en-nz" | "en-ie" | "fr-ca" | "fr-fr" | "es-us" | "es-es" | "es-mx" | "de-de" | "it-it" | "pt-br" | "pt-pt" | "nl-nl";
  };
}

export interface Architect_getFlowVersionIntentUtteranceHealthParams {
  /** Flow ID. */
  flowId: string;
  /** Version ID. */
  versionId: string;
  /** Intent ID. */
  intentId: string;
  /** Utterance ID. */
  utteranceId: string;
  query: {
    /** Language to filter for */
    language: "en-us" | "en-gb" | "en-au" | "en-za" | "en-nz" | "en-ie" | "fr-ca" | "fr-fr" | "es-us" | "es-es" | "es-mx" | "de-de" | "it-it" | "pt-br" | "pt-pt" | "nl-nl";
  };
}

/**
 * Architect API (150 operations).
 * Flows, Prompts, IVR schedules, Dependency Tracking
 * @see https://developer.genesys.cloud/routing/architect/
 */
export class ArchitectApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get Architect capabilities such as actions, data types, flow types, functions, and languages
   *
   * `GET /api/v2/architect/capabilities`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:ui:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-capabilities
   */
  async getArchitectCapabilities(params: Architect_getArchitectCapabilitiesParams = {}, options?: RequestOptions): Promise<Schemas.Capabilities> {
    return this.http.request<Schemas.Capabilities>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/capabilities",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", language: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get Dependency Tracking objects that have a given display name
   *
   * `GET /api/v2/architect/dependencytracking`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking
   */
  async getArchitectDependencytracking(params: Architect_getArchitectDependencytrackingParams, options?: RequestOptions): Promise<Schemas.DependencyObjectEntityListing | void> {
    return this.http.request<Schemas.DependencyObjectEntityListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { objectType: "multi", consumedResourceType: "multi", consumingResourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get Dependency Tracking build status for an organization
   *
   * `GET /api/v2/architect/dependencytracking/build`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-build
   */
  async getArchitectDependencytrackingBuild(options?: RequestOptions): Promise<Schemas.DependencyStatus> {
    return this.http.request<Schemas.DependencyStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/build",
    });
  }

  /**
   * Rebuild Dependency Tracking data for an organization
   *
   * Asynchronous.  Notification topic: v2.architect.dependencytracking.build
   *
   * `POST /api/v2/architect/dependencytracking/build`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:dependencyTracking:rebuild
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-dependencytracking-build
   */
  async postArchitectDependencytrackingBuild(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/dependencytracking/build",
    });
  }

  /**
   * Get resources that are consumed by a given Dependency Tracking object
   *
   * `GET /api/v2/architect/dependencytracking/consumedresources`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumedresources
   */
  async getArchitectDependencytrackingConsumedresources(params: Architect_getArchitectDependencytrackingConsumedresourcesParams, options?: RequestOptions): Promise<Schemas.ConsumedResourcesEntityListing | void> {
    return this.http.request<Schemas.ConsumedResourcesEntityListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/consumedresources",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { resourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get resources that consume a given Dependency Tracking object
   *
   * `GET /api/v2/architect/dependencytracking/consumingresources`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumingresources
   */
  async getArchitectDependencytrackingConsumingresources(params: Architect_getArchitectDependencytrackingConsumingresourcesParams, options?: RequestOptions): Promise<Schemas.ConsumingResourcesEntityListing | void> {
    return this.http.request<Schemas.ConsumingResourcesEntityListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/consumingresources",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { resourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get Dependency Tracking objects that consume deleted resources
   *
   * `GET /api/v2/architect/dependencytracking/deletedresourceconsumers`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-deletedresourceconsumers
   */
  async getArchitectDependencytrackingDeletedresourceconsumers(params: Architect_getArchitectDependencytrackingDeletedresourceconsumersParams = {}, options?: RequestOptions): Promise<Schemas.DependencyObjectEntityListing | void> {
    return this.http.request<Schemas.DependencyObjectEntityListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/deletedresourceconsumers",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { objectType: "multi", consumedResourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Dependency Tracking object
   *
   * `GET /api/v2/architect/dependencytracking/object`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-object
   */
  async getArchitectDependencytrackingObject(params: Architect_getArchitectDependencytrackingObjectParams, options?: RequestOptions): Promise<Schemas.DependencyObject | void> {
    return this.http.request<Schemas.DependencyObject | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/object",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { consumedResourceType: "multi", consumingResourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get Dependency Tracking types.
   *
   * `GET /api/v2/architect/dependencytracking/types`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types
   */
  async getArchitectDependencytrackingTypes(params: Architect_getArchitectDependencytrackingTypesParams = {}, options?: RequestOptions): Promise<Schemas.DependencyTypeEntityListing> {
    return this.http.request<Schemas.DependencyTypeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/types",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Dependency Tracking type.
   *
   * `GET /api/v2/architect/dependencytracking/types/{typeId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types--typeId-
   */
  async getArchitectDependencytrackingType(params: Architect_getArchitectDependencytrackingTypeParams, options?: RequestOptions): Promise<Schemas.DependencyType> {
    return this.http.request<Schemas.DependencyType>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/types/{typeId}",
      pathParams: { typeId: params.typeId },
    });
  }

  /**
   * Get Dependency Tracking objects that depend on updated resources
   *
   * `GET /api/v2/architect/dependencytracking/updatedresourceconsumers`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:dependencyTracking:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-updatedresourceconsumers
   */
  async getArchitectDependencytrackingUpdatedresourceconsumers(params: Architect_getArchitectDependencytrackingUpdatedresourceconsumersParams = {}, options?: RequestOptions): Promise<Schemas.DependencyObjectEntityListing | void> {
    return this.http.request<Schemas.DependencyObjectEntityListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/dependencytracking/updatedresourceconsumers",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { objectType: "multi", consumedResourceType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a list of emergency groups.
   *
   * `GET /api/v2/architect/emergencygroups`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:emergencyGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups
   */
  async getArchitectEmergencygroups(params: Architect_getArchitectEmergencygroupsParams = {}, options?: RequestOptions): Promise<Schemas.EmergencyGroupListing> {
    return this.http.request<Schemas.EmergencyGroupListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/emergencygroups",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a new emergency group
   *
   * `POST /api/v2/architect/emergencygroups`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:emergencyGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-emergencygroups
   */
  async postArchitectEmergencygroups(params: Architect_postArchitectEmergencygroupsParams, options?: RequestOptions): Promise<Schemas.EmergencyGroup> {
    return this.http.request<Schemas.EmergencyGroup>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/emergencygroups",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic emergency group objects filterable by query parameters.
   *
   * This returns emergency groups consisting of name and division. If one or more IDs are specified, the search will fetch emergency groups that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/architect/emergencygroups/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:emergencyGroup:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups-divisionviews
   */
  async getArchitectEmergencygroupsDivisionviews(params: Architect_getArchitectEmergencygroupsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.EmergencyGroupDivisionViewEntityListing> {
    return this.http.request<Schemas.EmergencyGroupDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/emergencygroups/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets a emergency group by ID
   *
   * `GET /api/v2/architect/emergencygroups/{emergencyGroupId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:emergencyGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups--emergencyGroupId-
   */
  async getArchitectEmergencygroup(params: Architect_getArchitectEmergencygroupParams, options?: RequestOptions): Promise<Schemas.EmergencyGroup> {
    return this.http.request<Schemas.EmergencyGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/emergencygroups/{emergencyGroupId}",
      pathParams: { emergencyGroupId: params.emergencyGroupId },
    });
  }

  /**
   * Updates a emergency group by ID
   *
   * `PUT /api/v2/architect/emergencygroups/{emergencyGroupId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:emergencyGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-emergencygroups--emergencyGroupId-
   */
  async putArchitectEmergencygroup(params: Architect_putArchitectEmergencygroupParams, options?: RequestOptions): Promise<Schemas.EmergencyGroup> {
    return this.http.request<Schemas.EmergencyGroup>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/emergencygroups/{emergencyGroupId}",
      pathParams: { emergencyGroupId: params.emergencyGroupId },
      body: params.body,
    });
  }

  /**
   * Deletes a emergency group by ID
   *
   * `DELETE /api/v2/architect/emergencygroups/{emergencyGroupId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:emergencyGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-emergencygroups--emergencyGroupId-
   */
  async deleteArchitectEmergencygroup(params: Architect_deleteArchitectEmergencygroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/emergencygroups/{emergencyGroupId}",
      pathParams: { emergencyGroupId: params.emergencyGroupId },
    });
  }

  /**
   * Get a pageable list of grammars, filtered by query parameters
   *
   * Multiple IDs can be specified, in which case all matching grammars will be returned, and no other parameters will be evaluated.
   *
   * `GET /api/v2/architect/grammars`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:grammar:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars
   */
  async getArchitectGrammars(params: Architect_getArchitectGrammarsParams = {}, options?: RequestOptions): Promise<Schemas.GrammarListing> {
    return this.http.request<Schemas.GrammarListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/grammars",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new grammar
   *
   * `POST /api/v2/architect/grammars`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars
   */
  async postArchitectGrammars(params: Architect_postArchitectGrammarsParams, options?: RequestOptions): Promise<Schemas.Grammar> {
    return this.http.request<Schemas.Grammar>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/grammars",
      body: params.body,
    });
  }

  /**
   * Get a grammar
   *
   * Returns a specified grammar
   *
   * `GET /api/v2/architect/grammars/{grammarId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:grammar:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId-
   */
  async getArchitectGrammar(params: Architect_getArchitectGrammarParams, options?: RequestOptions): Promise<Schemas.Grammar> {
    return this.http.request<Schemas.Grammar>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/grammars/{grammarId}",
      pathParams: { grammarId: params.grammarId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Updates a grammar
   *
   * `PATCH /api/v2/architect/grammars/{grammarId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId-
   */
  async patchArchitectGrammar(params: Architect_patchArchitectGrammarParams, options?: RequestOptions): Promise<Schemas.Grammar> {
    return this.http.request<Schemas.Grammar>({
      ...options,
      method: "PATCH",
      path: "/api/v2/architect/grammars/{grammarId}",
      pathParams: { grammarId: params.grammarId },
      body: params.body,
    });
  }

  /**
   * Delete a grammar.
   *
   * `DELETE /api/v2/architect/grammars/{grammarId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId-
   */
  async deleteArchitectGrammar(params: Architect_deleteArchitectGrammarParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/grammars/{grammarId}",
      pathParams: { grammarId: params.grammarId },
    });
  }

  /**
   * Create a new language for a given grammar
   *
   * `POST /api/v2/architect/grammars/{grammarId}/languages`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages
   */
  async postArchitectGrammarLanguages(params: Architect_postArchitectGrammarLanguagesParams, options?: RequestOptions): Promise<Schemas.GrammarLanguage> {
    return this.http.request<Schemas.GrammarLanguage>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/grammars/{grammarId}/languages",
      pathParams: { grammarId: params.grammarId },
      body: params.body,
    });
  }

  /**
   * Get a grammar language.
   *
   * `GET /api/v2/architect/grammars/{grammarId}/languages/{languageCode}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:grammar:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId--languages--languageCode-
   */
  async getArchitectGrammarLanguage(params: Architect_getArchitectGrammarLanguageParams, options?: RequestOptions): Promise<Schemas.GrammarLanguage> {
    return this.http.request<Schemas.GrammarLanguage>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
    });
  }

  /**
   * Updates a grammar language
   *
   * `PATCH /api/v2/architect/grammars/{grammarId}/languages/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId--languages--languageCode-
   */
  async patchArchitectGrammarLanguage(params: Architect_patchArchitectGrammarLanguageParams, options?: RequestOptions): Promise<Schemas.GrammarLanguage> {
    return this.http.request<Schemas.GrammarLanguage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Delete specified grammar language
   *
   * `DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode-
   */
  async deleteArchitectGrammarLanguage(params: Architect_deleteArchitectGrammarLanguageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
    });
  }

  /**
   * Creates a presigned URL for uploading a grammar DTMF mode file
   *
   * `POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
   */
  async postArchitectGrammarLanguageFilesDtmf(params: Architect_postArchitectGrammarLanguageFilesDtmfParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Clear the DTMF mode file for the grammar language if there is one
   *
   * `DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
   */
  async deleteArchitectGrammarLanguageFilesDtmf(params: Architect_deleteArchitectGrammarLanguageFilesDtmfParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
    });
  }

  /**
   * Creates a presigned URL for uploading a grammar voice mode file
   *
   * `POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
   */
  async postArchitectGrammarLanguageFilesVoice(params: Architect_postArchitectGrammarLanguageFilesVoiceParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Clear the voice mode file for the grammar language if there is one
   *
   * `DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:grammar:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
   */
  async deleteArchitectGrammarLanguageFilesVoice(params: Architect_deleteArchitectGrammarLanguageFilesVoiceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice",
      pathParams: { grammarId: params.grammarId, languageCode: params.languageCode },
    });
  }

  /**
   * Get IVR configs.
   *
   * `GET /api/v2/architect/ivrs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:callRoute:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs
   */
  async getArchitectIvrs(params: Architect_getArchitectIvrsParams = {}, options?: RequestOptions): Promise<Schemas.IVREntityListing> {
    return this.http.request<Schemas.IVREntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/ivrs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create IVR config.
   *
   * `POST /api/v2/architect/ivrs`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:callRoute:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-ivrs
   */
  async postArchitectIvrs(params: Architect_postArchitectIvrsParams, options?: RequestOptions): Promise<Schemas.IVR> {
    return this.http.request<Schemas.IVR>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/ivrs",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic ivr configuration information objects filterable by query parameters.
   *
   * `GET /api/v2/architect/ivrs/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:callRoute:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs-divisionviews
   */
  async getArchitectIvrsDivisionviews(params: Architect_getArchitectIvrsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.IVRDivisionViewEntityListing> {
    return this.http.request<Schemas.IVRDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/ivrs/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get an IVR config.
   *
   * `GET /api/v2/architect/ivrs/{ivrId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:callRoute:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId-
   */
  async getArchitectIvr(params: Architect_getArchitectIvrParams, options?: RequestOptions): Promise<Schemas.IVR> {
    return this.http.request<Schemas.IVR>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/ivrs/{ivrId}",
      pathParams: { ivrId: params.ivrId },
    });
  }

  /**
   * Update an IVR Config.
   *
   * `PUT /api/v2/architect/ivrs/{ivrId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:callRoute:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId-
   */
  async putArchitectIvr(params: Architect_putArchitectIvrParams, options?: RequestOptions): Promise<Schemas.IVR> {
    return this.http.request<Schemas.IVR>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/ivrs/{ivrId}",
      pathParams: { ivrId: params.ivrId },
      body: params.body,
    });
  }

  /**
   * Delete an IVR Config.
   *
   * `DELETE /api/v2/architect/ivrs/{ivrId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:callRoute:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-ivrs--ivrId-
   */
  async deleteArchitectIvr(params: Architect_deleteArchitectIvrParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/ivrs/{ivrId}",
      pathParams: { ivrId: params.ivrId },
    });
  }

  /**
   * Get an IVR IdentityResolutionConfig.
   *
   * `GET /api/v2/architect/ivrs/{ivrId}/identityresolution`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:callRoute:view, routing:identityResolutionIvr:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId--identityresolution
   */
  async getArchitectIvrIdentityresolution(params: Architect_getArchitectIvrIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.IVRIdentityResolutionConfig> {
    return this.http.request<Schemas.IVRIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/ivrs/{ivrId}/identityresolution",
      pathParams: { ivrId: params.ivrId },
    });
  }

  /**
   * Update an IVR IdentityResolutionConfig.
   *
   * `PUT /api/v2/architect/ivrs/{ivrId}/identityresolution`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:callRoute:edit, routing:identityResolutionIvr:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId--identityresolution
   */
  async putArchitectIvrIdentityresolution(params: Architect_putArchitectIvrIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.IVRIdentityResolutionConfig> {
    return this.http.request<Schemas.IVRIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/ivrs/{ivrId}/identityresolution",
      pathParams: { ivrId: params.ivrId },
      body: params.body,
    });
  }

  /**
   * Get a pageable list of user prompts
   *
   * The returned list is pageable, and query parameters can be used for filtering.  Multiple names can be specified, in which case all matching prompts will be returned, and no other filters will be evaluated.
   *
   * `GET /api/v2/architect/prompts`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts
   */
  async getArchitectPrompts(params: Architect_getArchitectPromptsParams = {}, options?: RequestOptions): Promise<Schemas.PromptEntityListing> {
    return this.http.request<Schemas.PromptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/prompts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { name: "multi", language: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new user prompt
   *
   * `POST /api/v2/architect/prompts`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts
   */
  async postArchitectPrompts(params: Architect_postArchitectPromptsParams, options?: RequestOptions): Promise<Schemas.Prompt> {
    return this.http.request<Schemas.Prompt>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/prompts",
      body: params.body,
    });
  }

  /**
   * Batch-delete a list of prompts
   *
   * Multiple IDs can be specified, in which case all specified prompts will be deleted.  Asynchronous.  Notification topic: v2.architect.prompts.{promptId}
   *
   * `DELETE /api/v2/architect/prompts`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts
   */
  async deleteArchitectPrompts(params: Architect_deleteArchitectPromptsParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/prompts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get specified user prompt
   *
   * `GET /api/v2/architect/prompts/{promptId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId-
   */
  async getArchitectPrompt(params: Architect_getArchitectPromptParams, options?: RequestOptions): Promise<Schemas.Prompt> {
    return this.http.request<Schemas.Prompt>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/prompts/{promptId}",
      pathParams: { promptId: params.promptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { language: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update specified user prompt
   *
   * `PUT /api/v2/architect/prompts/{promptId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId-
   */
  async putArchitectPrompt(params: Architect_putArchitectPromptParams, options?: RequestOptions): Promise<Schemas.Prompt> {
    return this.http.request<Schemas.Prompt>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/prompts/{promptId}",
      pathParams: { promptId: params.promptId },
      body: params.body,
    });
  }

  /**
   * Delete specified user prompt
   *
   * `DELETE /api/v2/architect/prompts/{promptId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId-
   */
  async deleteArchitectPrompt(params: Architect_deleteArchitectPromptParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/prompts/{promptId}",
      pathParams: { promptId: params.promptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Generate prompt history
   *
   * Asynchronous.  Notification topic: v2.architect.prompts.{promptId}
   *
   * `POST /api/v2/architect/prompts/{promptId}/history`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--history
   */
  async postArchitectPromptHistory(params: Architect_postArchitectPromptHistoryParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/prompts/{promptId}/history",
      pathParams: { promptId: params.promptId },
    });
  }

  /**
   * Get generated prompt history
   *
   * `GET /api/v2/architect/prompts/{promptId}/history/{historyId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--history--historyId-
   */
  async getArchitectPromptHistoryHistoryId(params: Architect_getArchitectPromptHistoryHistoryIdParams, options?: RequestOptions): Promise<Schemas.HistoryListing> {
    return this.http.request<Schemas.HistoryListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/prompts/{promptId}/history/{historyId}",
      pathParams: { promptId: params.promptId, historyId: params.historyId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { action: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a pageable list of user prompt resources
   *
   * The returned list is pageable, and query parameters can be used for filtering.
   *
   * `GET /api/v2/architect/prompts/{promptId}/resources`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources
   */
  async getArchitectPromptResources(params: Architect_getArchitectPromptResourcesParams, options?: RequestOptions): Promise<Schemas.PromptAssetEntityListing> {
    return this.http.request<Schemas.PromptAssetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/prompts/{promptId}/resources",
      pathParams: { promptId: params.promptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new user prompt resource
   *
   * `POST /api/v2/architect/prompts/{promptId}/resources`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--resources
   */
  async postArchitectPromptResources(params: Architect_postArchitectPromptResourcesParams, options?: RequestOptions): Promise<Schemas.PromptAsset> {
    return this.http.request<Schemas.PromptAsset>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/prompts/{promptId}/resources",
      pathParams: { promptId: params.promptId },
      body: params.body,
    });
  }

  /**
   * Get specified user prompt resource
   *
   * `GET /api/v2/architect/prompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:userPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources--languageCode-
   */
  async getArchitectPromptResource(params: Architect_getArchitectPromptResourceParams, options?: RequestOptions): Promise<Schemas.PromptAsset> {
    return this.http.request<Schemas.PromptAsset>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/prompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
    });
  }

  /**
   * Update specified user prompt resource
   *
   * `PUT /api/v2/architect/prompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId--resources--languageCode-
   */
  async putArchitectPromptResource(params: Architect_putArchitectPromptResourceParams, options?: RequestOptions): Promise<Schemas.PromptAsset> {
    return this.http.request<Schemas.PromptAsset>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/prompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Delete specified user prompt resource
   *
   * `DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode-
   */
  async deleteArchitectPromptResource(params: Architect_deleteArchitectPromptResourceParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/prompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
    });
  }

  /**
   * Delete specified user prompt resource audio
   *
   * `DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:userPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode--audio
   */
  async deleteArchitectPromptResourceAudio(params: Architect_deleteArchitectPromptResourceAudioParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
    });
  }

  /**
   * Get a list of schedule groups.
   *
   * `GET /api/v2/architect/schedulegroups`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:scheduleGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups
   */
  async getArchitectSchedulegroups(params: Architect_getArchitectSchedulegroupsParams = {}, options?: RequestOptions): Promise<Schemas.ScheduleGroupEntityListing> {
    return this.http.request<Schemas.ScheduleGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedulegroups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a new schedule group
   *
   * `POST /api/v2/architect/schedulegroups`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:scheduleGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedulegroups
   */
  async postArchitectSchedulegroups(params: Architect_postArchitectSchedulegroupsParams, options?: RequestOptions): Promise<Schemas.ScheduleGroup> {
    return this.http.request<Schemas.ScheduleGroup>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/schedulegroups",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic schedule group configuration information objects filterable by query parameters.
   *
   * `GET /api/v2/architect/schedulegroups/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:scheduleGroup:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups-divisionviews
   */
  async getArchitectSchedulegroupsDivisionviews(params: Architect_getArchitectSchedulegroupsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ScheduleGroupDivisionViewEntityListing> {
    return this.http.request<Schemas.ScheduleGroupDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedulegroups/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets a schedule group by ID
   *
   * `GET /api/v2/architect/schedulegroups/{scheduleGroupId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:scheduleGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups--scheduleGroupId-
   */
  async getArchitectSchedulegroup(params: Architect_getArchitectSchedulegroupParams, options?: RequestOptions): Promise<Schemas.ScheduleGroup> {
    return this.http.request<Schemas.ScheduleGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedulegroups/{scheduleGroupId}",
      pathParams: { scheduleGroupId: params.scheduleGroupId },
    });
  }

  /**
   * Updates a schedule group by ID
   *
   * `PUT /api/v2/architect/schedulegroups/{scheduleGroupId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:scheduleGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedulegroups--scheduleGroupId-
   */
  async putArchitectSchedulegroup(params: Architect_putArchitectSchedulegroupParams, options?: RequestOptions): Promise<Schemas.ScheduleGroup> {
    return this.http.request<Schemas.ScheduleGroup>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/schedulegroups/{scheduleGroupId}",
      pathParams: { scheduleGroupId: params.scheduleGroupId },
      body: params.body,
    });
  }

  /**
   * Deletes a schedule group by ID
   *
   * `DELETE /api/v2/architect/schedulegroups/{scheduleGroupId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:scheduleGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedulegroups--scheduleGroupId-
   */
  async deleteArchitectSchedulegroup(params: Architect_deleteArchitectSchedulegroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/schedulegroups/{scheduleGroupId}",
      pathParams: { scheduleGroupId: params.scheduleGroupId },
    });
  }

  /**
   * Get a list of schedules.
   *
   * `GET /api/v2/architect/schedules`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules
   */
  async getArchitectSchedules(params: Architect_getArchitectSchedulesParams = {}, options?: RequestOptions): Promise<Schemas.ScheduleEntityListing> {
    return this.http.request<Schemas.ScheduleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedules",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new schedule.
   *
   * `POST /api/v2/architect/schedules`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:schedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedules
   */
  async postArchitectSchedules(params: Architect_postArchitectSchedulesParams, options?: RequestOptions): Promise<Schemas.Schedule> {
    return this.http.request<Schemas.Schedule>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/schedules",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic schedule configuration information objects filterable by query parameters.
   *
   * `GET /api/v2/architect/schedules/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:schedule:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules-divisionviews
   */
  async getArchitectSchedulesDivisionviews(params: Architect_getArchitectSchedulesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ScheduleDivisionViewEntityListing> {
    return this.http.request<Schemas.ScheduleDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedules/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a schedule by ID
   *
   * `GET /api/v2/architect/schedules/{scheduleId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): routing:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules--scheduleId-
   */
  async getArchitectSchedule(params: Architect_getArchitectScheduleParams, options?: RequestOptions): Promise<Schemas.Schedule> {
    return this.http.request<Schemas.Schedule>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/schedules/{scheduleId}",
      pathParams: { scheduleId: params.scheduleId },
    });
  }

  /**
   * Update schedule by ID
   *
   * `PUT /api/v2/architect/schedules/{scheduleId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedules--scheduleId-
   */
  async putArchitectSchedule(params: Architect_putArchitectScheduleParams, options?: RequestOptions): Promise<Schemas.Schedule> {
    return this.http.request<Schemas.Schedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/schedules/{scheduleId}",
      pathParams: { scheduleId: params.scheduleId },
      body: params.body,
    });
  }

  /**
   * Delete a schedule by id
   *
   * `DELETE /api/v2/architect/schedules/{scheduleId}`
   * OAuth Scopes: architect
   * Permissions (ALL): routing:schedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedules--scheduleId-
   */
  async deleteArchitectSchedule(params: Architect_deleteArchitectScheduleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/schedules/{scheduleId}",
      pathParams: { scheduleId: params.scheduleId },
    });
  }

  /**
   * Get System Prompts
   *
   * `GET /api/v2/architect/systemprompts`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts
   */
  async getArchitectSystemprompts(params: Architect_getArchitectSystempromptsParams = {}, options?: RequestOptions): Promise<Schemas.SystemPromptEntityListing> {
    return this.http.request<Schemas.SystemPromptEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/systemprompts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { language: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a system prompt
   *
   * `GET /api/v2/architect/systemprompts/{promptId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId-
   */
  async getArchitectSystemprompt(params: Architect_getArchitectSystempromptParams, options?: RequestOptions): Promise<Schemas.SystemPrompt> {
    return this.http.request<Schemas.SystemPrompt>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/systemprompts/{promptId}",
      pathParams: { promptId: params.promptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { language: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Generate system prompt history
   *
   * Asynchronous.  Notification topic: v2.architect.systemprompts.{systemPromptId}
   *
   * `POST /api/v2/architect/systemprompts/{promptId}/history`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--history
   */
  async postArchitectSystempromptHistory(params: Architect_postArchitectSystempromptHistoryParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/systemprompts/{promptId}/history",
      pathParams: { promptId: params.promptId },
    });
  }

  /**
   * Get generated prompt history
   *
   * `GET /api/v2/architect/systemprompts/{promptId}/history/{historyId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--history--historyId-
   */
  async getArchitectSystempromptHistoryHistoryId(params: Architect_getArchitectSystempromptHistoryHistoryIdParams, options?: RequestOptions): Promise<Schemas.HistoryListing> {
    return this.http.request<Schemas.HistoryListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/systemprompts/{promptId}/history/{historyId}",
      pathParams: { promptId: params.promptId, historyId: params.historyId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { action: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get system prompt resources.
   *
   * `GET /api/v2/architect/systemprompts/{promptId}/resources`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources
   */
  async getArchitectSystempromptResources(params: Architect_getArchitectSystempromptResourcesParams, options?: RequestOptions): Promise<Schemas.SystemPromptAssetEntityListing> {
    return this.http.request<Schemas.SystemPromptAssetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/systemprompts/{promptId}/resources",
      pathParams: { promptId: params.promptId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create system prompt resource override.
   *
   * `POST /api/v2/architect/systemprompts/{promptId}/resources`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:systemPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--resources
   */
  async postArchitectSystempromptResources(params: Architect_postArchitectSystempromptResourcesParams, options?: RequestOptions): Promise<Schemas.SystemPromptAsset> {
    return this.http.request<Schemas.SystemPromptAsset>({
      ...options,
      method: "POST",
      path: "/api/v2/architect/systemprompts/{promptId}/resources",
      pathParams: { promptId: params.promptId },
      body: params.body,
    });
  }

  /**
   * Get a system prompt resource.
   *
   * `GET /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:systemPrompt:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources--languageCode-
   */
  async getArchitectSystempromptResource(params: Architect_getArchitectSystempromptResourceParams, options?: RequestOptions): Promise<Schemas.SystemPromptAsset> {
    return this.http.request<Schemas.SystemPromptAsset>({
      ...options,
      method: "GET",
      path: "/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
    });
  }

  /**
   * Updates a system prompt resource override.
   *
   * `PUT /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:systemPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-systemprompts--promptId--resources--languageCode-
   */
  async putArchitectSystempromptResource(params: Architect_putArchitectSystempromptResourceParams, options?: RequestOptions): Promise<Schemas.SystemPromptAsset> {
    return this.http.request<Schemas.SystemPromptAsset>({
      ...options,
      method: "PUT",
      path: "/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Delete a system prompt resource override.
   *
   * `DELETE /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:systemPrompt:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-systemprompts--promptId--resources--languageCode-
   */
  async deleteArchitectSystempromptResource(params: Architect_deleteArchitectSystempromptResourceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}",
      pathParams: { promptId: params.promptId, languageCode: params.languageCode },
    });
  }

  /**
   * Get a pageable list of flows, filtered by query parameters
   *
   * If one or more IDs are specified, the search will fetch flows that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/flows`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows
   */
  async getFlows(params: Architect_getFlowsParams = {}, options?: RequestOptions): Promise<Schemas.FlowEntityListing> {
    return this.http.request<Schemas.FlowEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { type: "multi", id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create flow
   *
   * `POST /api/v2/flows`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows
   */
  async postFlows(params: Architect_postFlowsParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "POST",
      path: "/api/v2/flows",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Batch-delete a list of flows
   *
   * Multiple IDs can be specified, in which case all specified flows will be deleted.  Asynchronous.  Notification topic: v2.flows.{flowId}
   *
   * `DELETE /api/v2/flows`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows
   */
  async deleteFlows(params: Architect_deleteFlowsParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Check-in flow
   *
   * Asynchronous.  Notification topic: v2.flows.{flowId}
   *
   * `POST /api/v2/flows/actions/checkin`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:edit, architect:flow:unlock
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkin
   */
  async postFlowsActionsCheckin(params: Architect_postFlowsActionsCheckinParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/checkin",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Check-out flow
   *
   * `POST /api/v2/flows/actions/checkout`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkout
   */
  async postFlowsActionsCheckout(params: Architect_postFlowsActionsCheckoutParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/checkout",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Deactivate flow
   *
   * `POST /api/v2/flows/actions/deactivate`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-deactivate
   */
  async postFlowsActionsDeactivate(params: Architect_postFlowsActionsDeactivateParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/deactivate",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Publish flow
   *
   * Asynchronous.  Notification topic: v2.flows.{flowId}
   *
   * `POST /api/v2/flows/actions/publish`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:publish, architect:flow:unlock
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-publish
   */
  async postFlowsActionsPublish(params: Architect_postFlowsActionsPublishParams, options?: RequestOptions): Promise<Schemas.Operation | void> {
    return this.http.request<Schemas.Operation | void>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/publish",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Revert flow
   *
   * `POST /api/v2/flows/actions/revert`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-revert
   */
  async postFlowsActionsRevert(params: Architect_postFlowsActionsRevertParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/revert",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Unlock flow
   *
   * Allows for unlocking a flow in the case where there is no flow configuration available, and thus a check-in will not unlock the flow. The user must have Architect Admin permissions to perform this action.
   *
   * `POST /api/v2/flows/actions/unlock`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:unlock
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-unlock
   */
  async postFlowsActionsUnlock(params: Architect_postFlowsActionsUnlockParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/actions/unlock",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve a list of datatables for the org
   *
   * Returns a metadata list of the datatables associated with this org, including datatableId, name and description.
   *
   * `GET /api/v2/flows/datatables`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables
   */
  async getFlowsDatatables(params: Architect_getFlowsDatatablesParams = {}, options?: RequestOptions): Promise<Schemas.DataTablesDomainEntityListing> {
    return this.http.request<Schemas.DataTablesDomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new datatable with the specified json-schema definition
   *
   * This will create a new datatable with fields that match the property definitions in the JSON schema.  The schema's title field will be overridden by the name field in the DataTable object.  See also http://json-schema.org/
   *
   * `POST /api/v2/flows/datatables`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables
   */
  async postFlowsDatatables(params: Architect_postFlowsDatatablesParams, options?: RequestOptions): Promise<Schemas.DataTable> {
    return this.http.request<Schemas.DataTable>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/datatables",
      body: params.body,
    });
  }

  /**
   * Retrieve a list of datatables for the org
   *
   * Returns a metadata list of the datatables associated with this org, including datatableId, name and description.
   *
   * `GET /api/v2/flows/datatables/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:datatable:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews
   */
  async getFlowsDatatablesDivisionviews(params: Architect_getFlowsDatatablesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.DataTablesDomainEntityListing> {
    return this.http.request<Schemas.DataTablesDomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns a specific datatable by id
   *
   * Given a datatableId returns the datatable object and schema associated with it.
   *
   * `GET /api/v2/flows/datatables/divisionviews/{datatableId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:datatable:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews--datatableId-
   */
  async getFlowsDatatablesDivisionview(params: Architect_getFlowsDatatablesDivisionviewParams, options?: RequestOptions): Promise<Schemas.DataTable> {
    return this.http.request<Schemas.DataTable>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/divisionviews/{datatableId}",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns a specific datatable by id
   *
   * Given a datatableId returns the datatable object and schema associated with it.
   *
   * `GET /api/v2/flows/datatables/{datatableId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId-
   */
  async getFlowsDatatable(params: Architect_getFlowsDatatableParams, options?: RequestOptions): Promise<Schemas.DataTable> {
    return this.http.request<Schemas.DataTable>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Updates a specific datatable by id
   *
   * Updates a schema for a datatable with the given datatableId -updates allow only new fields to be added in the schema, no changes or removals of existing fields.
   *
   * `PUT /api/v2/flows/datatables/{datatableId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId-
   */
  async putFlowsDatatable(params: Architect_putFlowsDatatableParams, options?: RequestOptions): Promise<Schemas.DataTable> {
    return this.http.request<Schemas.DataTable>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/datatables/{datatableId}",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * deletes a specific datatable by id
   *
   * Deletes an entire datatable (including the schema and data) with a given datatableId
   *
   * `DELETE /api/v2/flows/datatables/{datatableId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId-
   */
  async deleteFlowsDatatable(params: Architect_deleteFlowsDatatableParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/datatables/{datatableId}",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Begin an export process for exporting all rows from a datatable
   *
   * Create an export job for exporting rows. The caller can then poll for status of the export using the token returned in the response
   *
   * `POST /api/v2/flows/datatables/{datatableId}/export/jobs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--export-jobs
   */
  async postFlowsDatatableExportJobs(params: Architect_postFlowsDatatableExportJobsParams, options?: RequestOptions): Promise<Schemas.DataTableExportJob> {
    return this.http.request<Schemas.DataTableExportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/datatables/{datatableId}/export/jobs",
      pathParams: { datatableId: params.datatableId },
    });
  }

  /**
   * Returns the state information about an export job
   *
   * Returns the state information about an export job.
   *
   * `GET /api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--export-jobs--exportJobId-
   */
  async getFlowsDatatableExportJob(params: Architect_getFlowsDatatableExportJobParams, options?: RequestOptions): Promise<Schemas.DataTableExportJob> {
    return this.http.request<Schemas.DataTableExportJob>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}",
      pathParams: { datatableId: params.datatableId, exportJobId: params.exportJobId },
    });
  }

  /**
   * Begin an import process for importing rows from a CSV file into a datatable. CSV file is uploaded by performing a PUT request against the URL in the returned 'uploadURI' field. Headers for the PUT request must contain all headers contained in the returned 'uploadHeaders' field.
   *
   * Create an import job for importing rows from a CSV file. The caller can then poll for status of the import using the token returned in the response
   *
   * `POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-csv-jobs
   */
  async postFlowsDatatableImportCsvJobs(params: Architect_postFlowsDatatableImportCsvJobsParams, options?: RequestOptions): Promise<Schemas.DataTableImportJob> {
    return this.http.request<Schemas.DataTableImportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/datatables/{datatableId}/import/csv/jobs",
      pathParams: { datatableId: params.datatableId },
      body: params.body,
    });
  }

  /**
   * Get all recent import jobs
   *
   * `GET /api/v2/flows/datatables/{datatableId}/import/jobs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:edit, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs
   */
  async getFlowsDatatableImportJobs(params: Architect_getFlowsDatatableImportJobsParams, options?: RequestOptions): Promise<Schemas.DataTableImportEntityListing> {
    return this.http.request<Schemas.DataTableImportEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}/import/jobs",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Begin an import process for importing rows into a datatable. Apps should migrate to use POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs instead
   *
   * Create an import job for importing rows. The caller can then poll for status of the import using the token returned in the response
   *
   * `POST /api/v2/flows/datatables/{datatableId}/import/jobs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-jobs
   */
  async postFlowsDatatableImportJobs(params: Architect_postFlowsDatatableImportJobsParams, options?: RequestOptions): Promise<Schemas.DataTableImportJob> {
    return this.http.request<Schemas.DataTableImportJob>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/datatables/{datatableId}/import/jobs",
      pathParams: { datatableId: params.datatableId },
      body: params.body,
    });
  }

  /**
   * Returns the state information about an import job
   *
   * Returns the state information about an import job.
   *
   * `GET /api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs--importJobId-
   */
  async getFlowsDatatableImportJob(params: Architect_getFlowsDatatableImportJobParams, options?: RequestOptions): Promise<Schemas.DataTableImportJob> {
    return this.http.request<Schemas.DataTableImportJob>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}",
      pathParams: { datatableId: params.datatableId, importJobId: params.importJobId },
    });
  }

  /**
   * Returns the rows for the datatable with the given id
   *
   * Returns all of the rows for the datatable with the given datatableId.  By default this will just be a truncated list returning the key for each row. Set showBrief to false to return all of the row contents.
   *
   * `GET /api/v2/flows/datatables/{datatableId}/rows`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows
   */
  async getFlowsDatatableRows(params: Architect_getFlowsDatatableRowsParams, options?: RequestOptions): Promise<Schemas.DataTableRowEntityListing> {
    return this.http.request<Schemas.DataTableRowEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}/rows",
      pathParams: { datatableId: params.datatableId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new row entry for the datatable.
   *
   * Will add the passed in row entry to the datatable with the given datatableId after verifying it against the schema.  When building the request body within API Explorer, Pro mode should be used. The DataTableRow should be a json-ized' stream of key -> value pairs
   * {
   *     "Field1": "XYZZY",
   *     "Field2": false,
   *     "KEY": "27272"
   * }
   *
   * `POST /api/v2/flows/datatables/{datatableId}/rows`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:add, architect:datatableRow:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--rows
   */
  async postFlowsDatatableRows(params: Architect_postFlowsDatatableRowsParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/datatables/{datatableId}/rows",
      pathParams: { datatableId: params.datatableId },
      body: params.body,
    });
  }

  /**
   * Returns a specific row for the datatable
   *
   * Given a datatableId and a rowId (the value of the key field) this will return the full row contents for that rowId.
   *
   * `GET /api/v2/flows/datatables/{datatableId}/rows/{rowId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:datatable:view, architect:datatableRow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows--rowId-
   */
  async getFlowsDatatableRow(params: Architect_getFlowsDatatableRowParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/datatables/{datatableId}/rows/{rowId}",
      pathParams: { datatableId: params.datatableId, rowId: params.rowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a row entry
   *
   * Updates a row with the given rowId (the value of the key field) to the new values.  When building the request body within API Explorer, Pro mode should be used. The DataTableRow should be a json-ized' stream of key -> value pairs
   * {
   *     "Field1": "XYZZY",
   *     "Field2": false,
   *     "KEY": "27272"
   * }
   *
   * `PUT /api/v2/flows/datatables/{datatableId}/rows/{rowId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:edit, architect:datatableRow:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId--rows--rowId-
   */
  async putFlowsDatatableRow(params: Architect_putFlowsDatatableRowParams, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/datatables/{datatableId}/rows/{rowId}",
      pathParams: { datatableId: params.datatableId, rowId: params.rowId },
      body: params.body,
    });
  }

  /**
   * Delete a row entry
   *
   * Deletes a row with a given rowId (the value of the key field).
   *
   * `DELETE /api/v2/flows/datatables/{datatableId}/rows/{rowId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:datatable:delete, architect:datatableRow:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId--rows--rowId-
   */
  async deleteFlowsDatatableRow(params: Architect_deleteFlowsDatatableRowParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/datatables/{datatableId}/rows/{rowId}",
      pathParams: { datatableId: params.datatableId, rowId: params.rowId },
    });
  }

  /**
   * Get a pageable list of basic flow information objects filterable by query parameters.
   *
   * This returns a simplified version of /flow consisting of name and type. If one or more IDs are specified, the search will fetch flows that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/flows/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flow:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-divisionviews
   */
  async getFlowsDivisionviews(params: Architect_getFlowsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.FlowDivisionViewEntityListing> {
    return this.http.request<Schemas.FlowDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { type: "multi", id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Launch an instance of a flow definition, for flow types that support it such as the 'workflow' type.
   *
   * The launch is asynchronous, it returns as soon as the flow starts. You can use the returned ID to query its status if you need.
   *
   * `POST /api/v2/flows/executions`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:launch
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-executions
   */
  async postFlowsExecutions(params: Architect_postFlowsExecutionsParams, options?: RequestOptions): Promise<Schemas.FlowExecutionLaunchResponse> {
    return this.http.request<Schemas.FlowExecutionLaunchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/executions",
      body: params.body,
    });
  }

  /**
   * Get a flow execution's details. Flow execution details are available for several days after the flow is started.
   *
   * `GET /api/v2/flows/executions/{flowExecutionId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowExecution:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-executions--flowExecutionId-
   */
  async getFlowsExecution(params: Architect_getFlowsExecutionParams, options?: RequestOptions): Promise<Schemas.FlowRuntimeExecution> {
    return this.http.request<Schemas.FlowRuntimeExecution>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/executions/{flowExecutionId}",
      pathParams: { flowExecutionId: params.flowExecutionId },
    });
  }

  /**
   * Register Architect Export Job
   *
   * `POST /api/v2/flows/export/jobs`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:jobExport:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-export-jobs
   */
  async postFlowsExportJobs(params: Architect_postFlowsExportJobsParams, options?: RequestOptions): Promise<Schemas.RegisterArchitectExportJobResponse> {
    return this.http.request<Schemas.RegisterArchitectExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/export/jobs",
      body: params.body,
    });
  }

  /**
   * Fetch Architect Export Job Status
   *
   * `GET /api/v2/flows/export/jobs/{jobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:jobExport:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-export-jobs--jobId-
   */
  async getFlowsExportJob(params: Architect_getFlowsExportJobParams, options?: RequestOptions): Promise<Schemas.ArchitectExportJobStateResponse> {
    return this.http.request<Schemas.ArchitectExportJobStateResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/export/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Start a process (job) that will prepare a list of execution data IDs for download.
   *
   * Returns a JobResult object that contains an ID that can be used to check status and/or download links when the process (job) is complete.
   *
   * `POST /api/v2/flows/instances/jobs`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowInstance:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-jobs
   */
  async postFlowsInstancesJobs(params: Architect_postFlowsInstancesJobsParams, options?: RequestOptions): Promise<Schemas.GetFlowExecutionDataJobResult> {
    return this.http.request<Schemas.GetFlowExecutionDataJobResult>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/instances/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the status and/or results of an asynchronous flow execution data retrieval job
   *
   * `GET /api/v2/flows/instances/jobs/{jobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowInstance:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-jobs--jobId-
   */
  async getFlowsInstancesJob(params: Architect_getFlowsInstancesJobParams, options?: RequestOptions): Promise<Schemas.GetFlowExecutionDataJobResult> {
    return this.http.request<Schemas.GetFlowExecutionDataJobResult>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query the database of existing flow histories to look for particular flow criteria
   *
   * Returns a list of matching flow histories up to 200 max.
   *
   * `POST /api/v2/flows/instances/query`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowInstance:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-query
   */
  async postFlowsInstancesQuery(params: Architect_postFlowsInstancesQueryParams, options?: RequestOptions): Promise<Schemas.FlowResultEntityListing> {
    return this.http.request<Schemas.FlowResultEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/instances/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Retrieve a list of capabilities that the org can use to query for execution data
   *
   * Returns the queryable parameters that can be used to build a query for execution data.
   *
   * `GET /api/v2/flows/instances/querycapabilities`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowInstance:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-querycapabilities
   */
  async getFlowsInstancesQuerycapabilities(params: Architect_getFlowsInstancesQuerycapabilitiesParams = {}, options?: RequestOptions): Promise<Schemas.FlowsQueryCriteriaResponse> {
    return this.http.request<Schemas.FlowsQueryCriteriaResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/querycapabilities",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the execution history enabled setting.
   *
   * `GET /api/v2/flows/instances/settings/executiondata`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowinstanceexecutiondata:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-executiondata
   */
  async getFlowsInstancesSettingsExecutiondata(options?: RequestOptions): Promise<Schemas.ExecutionDataFlowSettingsResponse> {
    return this.http.request<Schemas.ExecutionDataFlowSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/settings/executiondata",
    });
  }

  /**
   * Edit the execution history enabled setting.
   *
   * `PATCH /api/v2/flows/instances/settings/executiondata`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flowinstanceexecutiondata:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-flows-instances-settings-executiondata
   */
  async patchFlowsInstancesSettingsExecutiondata(params: Architect_patchFlowsInstancesSettingsExecutiondataParams, options?: RequestOptions): Promise<Schemas.ExecutionDataFlowSettingsResponse> {
    return this.http.request<Schemas.ExecutionDataFlowSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/flows/instances/settings/executiondata",
      body: params.body,
    });
  }

  /**
   * Retrieve a list of LogLevels for the organization.
   *
   * Returns a paged set of LogLevels per flow id
   *
   * `GET /api/v2/flows/instances/settings/loglevels`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flow:search, architect:flowLogLevel:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels
   */
  async getFlowsInstancesSettingsLoglevels(params: Architect_getFlowsInstancesSettingsLoglevelsParams = {}, options?: RequestOptions): Promise<Schemas.FlowSettingsResponseEntityListing> {
    return this.http.request<Schemas.FlowSettingsResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/settings/loglevels",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets the available flow log level characteristics for this organization.
   *
   * Log levels can be customized and this returns the set of available characteristics that can be enabled/disabled.
   *
   * `GET /api/v2/flows/instances/settings/loglevels/characteristics`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowLogLevel:view, architect:flowLogLevelDefault:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-characteristics
   */
  async getFlowsInstancesSettingsLoglevelsCharacteristics(options?: RequestOptions): Promise<Schemas.FlowLogLevelCharacteristicsDefinitions> {
    return this.http.request<Schemas.FlowLogLevelCharacteristicsDefinitions>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/settings/loglevels/characteristics",
    });
  }

  /**
   * Returns the flow default log level.
   *
   * Returns the flow default log level which will be used if no specific flow id log level is found.
   *
   * `GET /api/v2/flows/instances/settings/loglevels/default`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowLogLevelDefault:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-default
   */
  async getFlowsInstancesSettingsLoglevelsDefault(params: Architect_getFlowsInstancesSettingsLoglevelsDefaultParams = {}, options?: RequestOptions): Promise<Schemas.FlowSettingsResponse> {
    return this.http.request<Schemas.FlowSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/settings/loglevels/default",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Edit the flow default log level.
   *
   * `PUT /api/v2/flows/instances/settings/loglevels/default`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flowLogLevelDefault:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-instances-settings-loglevels-default
   */
  async putFlowsInstancesSettingsLoglevelsDefault(params: Architect_putFlowsInstancesSettingsLoglevelsDefaultParams, options?: RequestOptions): Promise<Schemas.FlowSettingsResponse> {
    return this.http.request<Schemas.FlowSettingsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/instances/settings/loglevels/default",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Resets the org log level to default, base
   *
   * `DELETE /api/v2/flows/instances/settings/loglevels/default`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flowLogLevelDefault:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-instances-settings-loglevels-default
   */
  async deleteFlowsInstancesSettingsLoglevelsDefault(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/instances/settings/loglevels/default",
    });
  }

  /**
   * Start a process (job) to prepare a download of a singular flow execution data instance by Id
   *
   * Returns a JobResult object that contains an ID that can be used to check status and/or download links when the process (job) is complete.
   *
   * `GET /api/v2/flows/instances/{instanceId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flowInstance:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances--instanceId-
   */
  async getFlowsInstance(params: Architect_getFlowsInstanceParams, options?: RequestOptions): Promise<Schemas.GetFlowExecutionDataJobResult> {
    return this.http.request<Schemas.GetFlowExecutionDataJobResult>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/instances/{instanceId}",
      pathParams: { instanceId: params.instanceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Register Architect Job. Returns a URL where a file, such as an Architect flow YAML file, can be PUT which will then initiate the job.
   *
   * `POST /api/v2/flows/jobs`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:job:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-jobs
   */
  async postFlowsJobs(params: Architect_postFlowsJobsParams = {}, options?: RequestOptions): Promise<Schemas.RegisterArchitectJobResponse> {
    return this.http.request<Schemas.RegisterArchitectJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/jobs",
      body: params.body,
    });
  }

  /**
   * Fetch Architect Job Status
   *
   * `GET /api/v2/flows/jobs/{jobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-jobs--jobId-
   */
  async getFlowsJob(params: Architect_getFlowsJobParams, options?: RequestOptions): Promise<Schemas.ArchitectJobStateResponse> {
    return this.http.request<Schemas.ArchitectJobStateResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Look up flows by ID
   *
   * Returns only flows matching the specified ID(s). Returns an empty listing if no flows match the given IDs.
   *
   * `GET /api/v2/flows/lookup`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-lookup
   */
  async getFlowsLookup(params: Architect_getFlowsLookupParams, options?: RequestOptions): Promise<Schemas.FlowEntityListing> {
    return this.http.request<Schemas.FlowEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/lookup",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a pageable list of flow milestones, filtered by query parameters
   *
   * Multiple IDs can be specified, in which case all matching flow milestones will be returned, and no other parameters will be evaluated.
   *
   * `GET /api/v2/flows/milestones`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowMilestone:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones
   */
  async getFlowsMilestones(params: Architect_getFlowsMilestonesParams = {}, options?: RequestOptions): Promise<Schemas.FlowMilestoneListing> {
    return this.http.request<Schemas.FlowMilestoneListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/milestones",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a flow milestone
   *
   * `POST /api/v2/flows/milestones`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowMilestone:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-milestones
   */
  async postFlowsMilestones(params: Architect_postFlowsMilestonesParams = {}, options?: RequestOptions): Promise<Schemas.FlowMilestone> {
    return this.http.request<Schemas.FlowMilestone>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/milestones",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic flow milestone information objects filterable by query parameters.
   *
   * This returns flow milestones consisting of name and division. If one or more IDs are specified, the search will fetch flow milestones that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/flows/milestones/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowMilestone:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones-divisionviews
   */
  async getFlowsMilestonesDivisionviews(params: Architect_getFlowsMilestonesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.FlowMilestoneDivisionViewEntityListing> {
    return this.http.request<Schemas.FlowMilestoneDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/milestones/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a flow milestone
   *
   * Returns a specified flow milestone
   *
   * `GET /api/v2/flows/milestones/{milestoneId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowMilestone:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones--milestoneId-
   */
  async getFlowsMilestone(params: Architect_getFlowsMilestoneParams, options?: RequestOptions): Promise<Schemas.FlowMilestone> {
    return this.http.request<Schemas.FlowMilestone>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/milestones/{milestoneId}",
      pathParams: { milestoneId: params.milestoneId },
    });
  }

  /**
   * Updates a flow milestone
   *
   * `PUT /api/v2/flows/milestones/{milestoneId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowMilestone:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-milestones--milestoneId-
   */
  async putFlowsMilestone(params: Architect_putFlowsMilestoneParams, options?: RequestOptions): Promise<Schemas.FlowMilestone> {
    return this.http.request<Schemas.FlowMilestone>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/milestones/{milestoneId}",
      pathParams: { milestoneId: params.milestoneId },
      body: params.body,
    });
  }

  /**
   * Delete a flow milestone.
   *
   * `DELETE /api/v2/flows/milestones/{milestoneId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowMilestone:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-milestones--milestoneId-
   */
  async deleteFlowsMilestone(params: Architect_deleteFlowsMilestoneParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/milestones/{milestoneId}",
      pathParams: { milestoneId: params.milestoneId },
    });
  }

  /**
   * Get a pageable list of flow outcomes, filtered by query parameters
   *
   * Multiple IDs can be specified, in which case all matching flow outcomes will be returned, and no other parameters will be evaluated.
   *
   * `GET /api/v2/flows/outcomes`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowOutcome:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes
   */
  async getFlowsOutcomes(params: Architect_getFlowsOutcomesParams = {}, options?: RequestOptions): Promise<Schemas.FlowOutcomeListing> {
    return this.http.request<Schemas.FlowOutcomeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/outcomes",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a flow outcome
   *
   * Asynchronous.  Notification topic: v2.flows.outcomes.{flowOutcomeId}
   *
   * `POST /api/v2/flows/outcomes`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowOutcome:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-outcomes
   */
  async postFlowsOutcomes(params: Architect_postFlowsOutcomesParams = {}, options?: RequestOptions): Promise<Schemas.FlowOutcome> {
    return this.http.request<Schemas.FlowOutcome>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/outcomes",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic flow outcome information objects filterable by query parameters.
   *
   * This returns flow outcomes consisting of name and division. If one or more IDs are specified, the search will fetch flow outcomes that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/flows/outcomes/divisionviews`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowOutcome:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes-divisionviews
   */
  async getFlowsOutcomesDivisionviews(params: Architect_getFlowsOutcomesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.FlowOutcomeDivisionViewEntityListing> {
    return this.http.request<Schemas.FlowOutcomeDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/outcomes/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a flow outcome
   *
   * Returns a specified flow outcome
   *
   * `GET /api/v2/flows/outcomes/{flowOutcomeId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowOutcome:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes--flowOutcomeId-
   */
  async getFlowsOutcome(params: Architect_getFlowsOutcomeParams, options?: RequestOptions): Promise<Schemas.FlowOutcome> {
    return this.http.request<Schemas.FlowOutcome>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/outcomes/{flowOutcomeId}",
      pathParams: { flowOutcomeId: params.flowOutcomeId },
    });
  }

  /**
   * Updates a flow outcome
   *
   * Updates a flow outcome.  Asynchronous.  Notification topic: v2.flowoutcomes.{flowoutcomeId}
   *
   * `PUT /api/v2/flows/outcomes/{flowOutcomeId}`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowOutcome:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-outcomes--flowOutcomeId-
   */
  async putFlowsOutcome(params: Architect_putFlowsOutcomeParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/outcomes/{flowOutcomeId}",
      pathParams: { flowOutcomeId: params.flowOutcomeId },
      body: params.body,
    });
  }

  /**
   * Register Architect Validate Job
   *
   * `POST /api/v2/flows/validate/jobs`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:jobValidate:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-validate-jobs
   */
  async postFlowsValidateJobs(params: Architect_postFlowsValidateJobsParams, options?: RequestOptions): Promise<Schemas.RegisterArchitectValidateJobResponse> {
    return this.http.request<Schemas.RegisterArchitectValidateJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/validate/jobs",
      body: params.body,
    });
  }

  /**
   * Fetch Architect Validate Job Status
   *
   * `GET /api/v2/flows/validate/jobs/{jobId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:jobValidate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-validate-jobs--jobId-
   */
  async getFlowsValidateJob(params: Architect_getFlowsValidateJobParams, options?: RequestOptions): Promise<Schemas.ArchitectValidateJobStateResponse> {
    return this.http.request<Schemas.ArchitectValidateJobStateResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/validate/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get flow
   *
   * `GET /api/v2/flows/{flowId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId-
   */
  async getFlow(params: Architect_getFlowParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update flow
   *
   * `PUT /api/v2/flows/{flowId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId-
   */
  async putFlow(params: Architect_putFlowParams, options?: RequestOptions): Promise<Schemas.Flow> {
    return this.http.request<Schemas.Flow>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/{flowId}",
      pathParams: { flowId: params.flowId },
      body: params.body,
    });
  }

  /**
   * Delete flow
   *
   * `DELETE /api/v2/flows/{flowId}`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId-
   */
  async deleteFlow(params: Architect_deleteFlowParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/{flowId}",
      pathParams: { flowId: params.flowId },
    });
  }

  /**
   * Generate flow history
   *
   * Asynchronous.  Notification topic: v2.flows.{flowId}
   *
   * `POST /api/v2/flows/{flowId}/history`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--history
   */
  async postFlowHistory(params: Architect_postFlowHistoryParams, options?: RequestOptions): Promise<Schemas.Operation> {
    return this.http.request<Schemas.Operation>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/{flowId}/history",
      pathParams: { flowId: params.flowId },
    });
  }

  /**
   * Get generated flow history
   *
   * `GET /api/v2/flows/{flowId}/history/{historyId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--history--historyId-
   */
  async getFlowHistoryHistoryId(params: Architect_getFlowHistoryHistoryIdParams, options?: RequestOptions): Promise<Schemas.HistoryListing> {
    return this.http.request<Schemas.HistoryListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/history/{historyId}",
      pathParams: { flowId: params.flowId, historyId: params.historyId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { action: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Retrieves the log level for a flow by flow id.
   *
   * `GET /api/v2/flows/{flowId}/instances/settings/loglevels`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ALL): architect:flowLogLevel:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--instances-settings-loglevels
   */
  async getFlowInstancesSettingsLoglevels(params: Architect_getFlowInstancesSettingsLoglevelsParams, options?: RequestOptions): Promise<Schemas.FlowSettingsResponse> {
    return this.http.request<Schemas.FlowSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/instances/settings/loglevels",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Set the logLevel for a particular flow id
   *
   * Assigns a new loglevel to a flow id
   *
   * `POST /api/v2/flows/{flowId}/instances/settings/loglevels`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowLogLevel:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--instances-settings-loglevels
   */
  async postFlowInstancesSettingsLoglevels(params: Architect_postFlowInstancesSettingsLoglevelsParams, options?: RequestOptions): Promise<Schemas.FlowSettingsResponse> {
    return this.http.request<Schemas.FlowSettingsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/{flowId}/instances/settings/loglevels",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Edit the logLevel for a particular flow id
   *
   * Updates the loglevel for a flow id
   *
   * `PUT /api/v2/flows/{flowId}/instances/settings/loglevels`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowLogLevel:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId--instances-settings-loglevels
   */
  async putFlowInstancesSettingsLoglevels(params: Architect_putFlowInstancesSettingsLoglevelsParams, options?: RequestOptions): Promise<Schemas.FlowSettingsResponse> {
    return this.http.request<Schemas.FlowSettingsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/flows/{flowId}/instances/settings/loglevels",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Deletes a log level for a flow by flow id.
   *
   * Deletes the associated log level for a flow by flow id
   *
   * `DELETE /api/v2/flows/{flowId}/instances/settings/loglevels`
   * OAuth Scopes: architect
   * Permissions (ALL): architect:flowLogLevel:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId--instances-settings-loglevels
   */
  async deleteFlowInstancesSettingsLoglevels(params: Architect_deleteFlowInstancesSettingsLoglevelsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/flows/{flowId}/instances/settings/loglevels",
      pathParams: { flowId: params.flowId },
    });
  }

  /**
   * Get the latest configuration for flow
   *
   * `GET /api/v2/flows/{flowId}/latestconfiguration`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--latestconfiguration
   */
  async getFlowLatestconfiguration(params: Architect_getFlowLatestconfigurationParams, options?: RequestOptions): Promise<{ [key: string]: unknown }> {
    return this.http.request<{ [key: string]: unknown }>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/latestconfiguration",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get flow version list
   *
   * `GET /api/v2/flows/{flowId}/versions`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions
   */
  async getFlowVersions(params: Architect_getFlowVersionsParams, options?: RequestOptions): Promise<Schemas.FlowVersionEntityListing> {
    return this.http.request<Schemas.FlowVersionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions",
      pathParams: { flowId: params.flowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create flow version
   *
   * `POST /api/v2/flows/{flowId}/versions`
   * OAuth Scopes: architect
   * Permissions (ANY): architect:flow:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--versions
   */
  async postFlowVersions(params: Architect_postFlowVersionsParams, options?: RequestOptions): Promise<Schemas.FlowVersion> {
    return this.http.request<Schemas.FlowVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/flows/{flowId}/versions",
      pathParams: { flowId: params.flowId },
      body: params.body,
    });
  }

  /**
   * Get flow version
   *
   * `GET /api/v2/flows/{flowId}/versions/{versionId}`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId-
   */
  async getFlowVersion(params: Architect_getFlowVersionParams, options?: RequestOptions): Promise<Schemas.FlowVersion> {
    return this.http.request<Schemas.FlowVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions/{versionId}",
      pathParams: { flowId: params.flowId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get flow version configuration
   *
   * `GET /api/v2/flows/{flowId}/versions/{versionId}/configuration`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--configuration
   */
  async getFlowVersionConfiguration(params: Architect_getFlowVersionConfigurationParams, options?: RequestOptions): Promise<{ [key: string]: unknown }> {
    return this.http.request<{ [key: string]: unknown }>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions/{versionId}/configuration",
      pathParams: { flowId: params.flowId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get overall health scores for all intents present in the NLU domain version associated with the bot flow version.
   *
   * `GET /api/v2/flows/{flowId}/versions/{versionId}/health`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--health
   */
  async getFlowVersionHealth(params: Architect_getFlowVersionHealthParams, options?: RequestOptions): Promise<Schemas.FlowHealth> {
    return this.http.request<Schemas.FlowHealth>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions/{versionId}/health",
      pathParams: { flowId: params.flowId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get health scores and other health metrics for a specific intent. This includes the health metrics for each utterance in an intent.
   *
   * `GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--health
   */
  async getFlowVersionIntentHealth(params: Architect_getFlowVersionIntentHealthParams, options?: RequestOptions): Promise<Schemas.FlowHealthIntent> {
    return this.http.request<Schemas.FlowHealthIntent>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health",
      pathParams: { flowId: params.flowId, versionId: params.versionId, intentId: params.intentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get health metrics associated with a specific utterance of an intent.
   *
   * `GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): architect:flow:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--utterances--utteranceId--health
   */
  async getFlowVersionIntentUtteranceHealth(params: Architect_getFlowVersionIntentUtteranceHealthParams, options?: RequestOptions): Promise<Schemas.FlowHealthUtterance> {
    return this.http.request<Schemas.FlowHealthUtterance>({
      ...options,
      method: "GET",
      path: "/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health",
      pathParams: { flowId: params.flowId, versionId: params.versionId, intentId: params.intentId, utteranceId: params.utteranceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
