/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Integrations (integrations)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Integrations_getIntegrationsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Comma-separated list of integration IDs to filter by (max 100) */
    ids?: string[];
    /** Filter integrations by integration type ID */
    integrationType?: string;
    /** Filter integrations by reported state (case-insensitive) */
    reportedState?: "ACTIVE" | "ACTIVATING" | "INACTIVE" | "DEACTIVATING" | "ERROR";
    /** Filter integrations by credential ID */
    credentialId?: string;
  };
}

export interface Integrations_postIntegrationsParams {
  /** Integration */
  body?: Schemas.CreateIntegrationRequest;
}

export interface Integrations_getIntegrationsActionsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Root level field name to sort on. */
    sortBy?: string;
    /** Direction to sort 'sortBy' field. */
    sortOrder?: "ASC" | "DESC";
    /** Filter by category name. */
    category?: string;
    /** Filter by partial or complete action name. */
    name?: string;
    /** Filter by action Id. Can be a comma separated list to request multiple actions.  Limit of 50 Ids. */
    ids?: string;
    /** Filter based on 'secure' configuration option. True will only return actions marked as secure. False will return only non-secure actions. Do not use filter if you want all Actions. */
    secure?: "true" | "false";
    /** Whether or not to include authentication actions in the response. These actions are not directly executable. Some integrations create them and will run them as needed to refresh authentication information for other actions. */
    includeAuthActions?: "true" | "false";
    /** Return config in response. */
    includeConfig?: "true" | "false";
  };
}

export interface Integrations_postIntegrationsActionsParams {
  /** Input used to create Action. */
  body: Schemas.PostActionInput;
}

export interface Integrations_getIntegrationsActionsCategoriesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Root level field name to sort on.  Only 'name' is supported on this endpoint. */
    sortBy?: string;
    /** Direction to sort 'sortBy' field. */
    sortOrder?: "ASC" | "DESC";
    /** Filter to only include secure actions. True will only include actions marked secured. False will include only unsecure actions. Do not use filter if you want all Actions. */
    secure?: "true" | "false";
  };
}

export interface Integrations_getIntegrationsActionsCertificatesParams {
  query?: {
    /** Indicates the validity of the certificate in question. */
    status?: "Current" | "Upcoming";
    /** Indicates the type of the certificate. */
    type?: "Client";
  };
}

export interface Integrations_getIntegrationsActionsDraftsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Root level field name to sort on. */
    sortBy?: string;
    /** Direction to sort 'sortBy' field. */
    sortOrder?: "ASC" | "DESC";
    /** Filter by category name. */
    category?: string;
    /** Filter by partial or complete action name. */
    name?: string;
    /** Filter by action Id. Can be a comma separated list to request multiple actions.  Limit of 50 Ids. */
    ids?: string;
    /** Filter based on 'secure' configuration option. True will only return actions marked as secure. False will return only non-secure actions. Do not use filter if you want all Actions. */
    secure?: "true" | "false";
    /** Whether or not to include authentication actions in the response. These actions are not directly executable. Some integrations create them and will run them as needed to refresh authentication information for other actions. */
    includeAuthActions?: "true" | "false";
    /** Return config in response. */
    includeConfig?: "true" | "false";
  };
}

export interface Integrations_postIntegrationsActionsDraftsParams {
  /** Input used to create Action Draft. */
  body: Schemas.PostActionInput;
}

export interface Integrations_getIntegrationsActionParams {
  /** actionId */
  actionId: string;
  query?: {
    /** Indicates a field in the response which should be expanded. */
    expand?: "contract";
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: "true" | "false";
    /** Return config in response. */
    includeConfig?: "true" | "false";
  };
}

export interface Integrations_patchIntegrationsActionParams {
  /** actionId */
  actionId: string;
  /** Input used to patch the Action. */
  body: Schemas.UpdateActionInput;
}

export interface Integrations_deleteIntegrationsActionParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_getIntegrationsActionDraftParams {
  /** actionId */
  actionId: string;
  query?: {
    /** Indicates a field in the response which should be expanded. */
    expand?: "contract";
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: "true" | "false";
    /** Return config in response. */
    includeConfig?: "true" | "false";
  };
}

export interface Integrations_postIntegrationsActionDraftParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_patchIntegrationsActionDraftParams {
  /** actionId */
  actionId: string;
  /** Input used to patch the Action Draft. */
  body: Schemas.UpdateDraftInput;
}

export interface Integrations_deleteIntegrationsActionDraftParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_getIntegrationsActionDraftFunctionParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_putIntegrationsActionDraftFunctionParams {
  /** actionId */
  actionId: string;
  /** Input used to update function settings. */
  body: Schemas.Function;
}

export interface Integrations_postIntegrationsActionDraftFunctionUploadParams {
  /** actionId */
  actionId: string;
  /** Input used to request URL upload. */
  body: Schemas.FunctionUploadRequest;
}

export interface Integrations_postIntegrationsActionDraftPublishParams {
  /** actionId */
  actionId: string;
  /** Input used to patch the Action. */
  body: Schemas.PublishDraftInput;
}

export interface Integrations_getIntegrationsActionDraftSchemaParams {
  /** actionId */
  actionId: string;
  /** Name of schema file to be retrieved for this draft. */
  fileName: string;
  query?: {
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: boolean;
  };
}

export interface Integrations_getIntegrationsActionDraftTemplateParams {
  /** actionId */
  actionId: string;
  /** Name of template file to be retrieved for this action draft. */
  fileName: string;
}

export interface Integrations_postIntegrationsActionDraftTestParams {
  /** actionId */
  actionId: string;
  /** Map of parameters used for variable substitution. */
  body: { [key: string]: { [key: string]: unknown } };
  query?: {
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: boolean;
  };
}

export interface Integrations_getIntegrationsActionDraftValidationParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_postIntegrationsActionExecuteParams {
  /** actionId */
  actionId: string;
  /** Map of parameters used for variable substitution. */
  body: { [key: string]: { [key: string]: unknown } };
  query?: {
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: boolean;
  };
}

export interface Integrations_getIntegrationsActionFunctionParams {
  /** actionId */
  actionId: string;
}

export interface Integrations_getIntegrationsActionSchemaParams {
  /** actionId */
  actionId: string;
  /** Name of schema file to be retrieved for this action. */
  fileName: string;
  query?: {
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: boolean;
  };
}

export interface Integrations_getIntegrationsActionTemplateParams {
  /** actionId */
  actionId: string;
  /** Name of template file to be retrieved for this action. */
  fileName: string;
}

export interface Integrations_postIntegrationsActionTestParams {
  /** actionId */
  actionId: string;
  /** Map of parameters used for variable substitution. */
  body: { [key: string]: { [key: string]: unknown } };
  query?: {
    /** Indicates the response should be reformatted, based on Architect's flattening format. */
    flatten?: boolean;
  };
}

export interface Integrations_getIntegrationsBotconnectorIntegrationIdBotsParams {
  /** The integration ID for this group of bots */
  integrationId: string;
}

export interface Integrations_putIntegrationsBotconnectorIntegrationIdBotsParams {
  /** The integration ID for this group of bots */
  integrationId: string;
  body: Schemas.BotList;
}

export interface Integrations_getIntegrationsBotconnectorIntegrationIdBotsSummariesParams {
  /** The integration ID for this group of bots */
  integrationId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Integrations_getIntegrationsBotconnectorIntegrationIdBotParams {
  /** The integration ID for this group of bots */
  integrationId: string;
  /** The botID for this bot */
  botId: string;
  query?: {
    /** Specific Version */
    version?: string;
  };
}

export interface Integrations_getIntegrationsBotconnectorIntegrationIdBotVersionsParams {
  /** The integration ID for this bot group */
  integrationId: string;
  /** The botID for this bot */
  botId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Integrations_getIntegrationsClientappsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Integrations_getIntegrationsCredentialsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Integrations_postIntegrationsCredentialsParams {
  /** Credential */
  body?: Schemas.Credential;
}

export interface Integrations_getIntegrationsCredentialsListingParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Integrations_getIntegrationsCredentialParams {
  /** Credential ID */
  credentialId: string;
}

export interface Integrations_putIntegrationsCredentialParams {
  /** Credential ID */
  credentialId: string;
  /** Credential */
  body?: Schemas.Credential;
}

export interface Integrations_deleteIntegrationsCredentialParams {
  /** Credential ID */
  credentialId: string;
}

export interface Integrations_getIntegrationsSpeechAudioconnectorParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Integrations_getIntegrationsSpeechAudioconnectorIntegrationIdParams {
  /** The integration ID */
  integrationId: string;
}

export interface Integrations_getIntegrationsSpeechDialogflowAgentsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on agent name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechDialogflowAgentParams {
  /** The agent ID */
  agentId: string;
}

export interface Integrations_getIntegrationsSpeechDialogflowcxAgentsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on agent name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechDialogflowcxAgentParams {
  /** The agent ID */
  agentId: string;
}

export interface Integrations_getIntegrationsSpeechLexBotAliasParams {
  /** The alias ID */
  aliasId: string;
}

export interface Integrations_getIntegrationsSpeechLexBotBotIdAliasesParams {
  /** The bot ID */
  botId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on alias status */
    status?: "READY" | "FAILED" | "BUILDING" | "NOT_BUILT";
    /** Filter on alias name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechLexBotsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on bot name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechLexv2BotAliasParams {
  /** The Alias ID */
  aliasId: string;
}

export interface Integrations_getIntegrationsSpeechLexv2BotBotIdAliasesParams {
  /** The Bot ID */
  botId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on alias status */
    status?: "Creating" | "Available" | "Deleting" | "Failed";
    /** Filter on alias name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechLexv2BotsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on bot name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Limit bots to the ones configured for Genesys Cloud usage */
    onlyRegisteredBots?: boolean;
  };
}

export interface Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Limit bots to the ones configured for Genesys Cloud usage */
    onlyRegisteredBots?: boolean;
  };
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The asynchronous job ID */
  jobId: string;
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobResultsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The asynchronous job ID */
  jobId: string;
}

export interface Integrations_putIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchSettingsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  body: Schemas.NuanceBotLaunchSettings;
}

export interface Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchValidateParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  body: Schemas.BotExecutionConfiguration;
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The Nuance bot ID to get */
  botId: string;
  query?: {
    /** expand */
    expand?: ("variables" | "transferNodes" | "channels" | "locales")[];
    /** targetChannel */
    targetChannel?: "digital" | "voice";
  };
}

export interface Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotJobsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The Nuance bot ID */
  botId: string;
  /** targetChannel */
  body?: string;
  query?: {
    /** expand */
    expand?: ("variables" | "transferNodes" | "channels" | "locales")[];
  };
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotJobParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The Nuance bot ID */
  botId: string;
  /** The asynchronous job ID */
  jobId: string;
}

export interface Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotJobResultsParams {
  /** The integration ID for this group of bots */
  nuanceIntegrationId: string;
  /** The Nuance bot ID */
  botId: string;
  /** The asynchronous job ID */
  jobId: string;
}

export interface Integrations_getIntegrationsSpeechSttEnginesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter on engine name */
    name?: string;
  };
}

export interface Integrations_getIntegrationsSpeechSttEngineParams {
  /** The engine ID */
  engineId: string;
}

export interface Integrations_getIntegrationsSpeechTtsEnginesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Include voices for the engine */
    includeVoices?: boolean;
    /** Filter on engine name */
    name?: string;
    /** Filter on supported language. If includeVoices=true then the voices are also filtered. */
    language?: string;
  };
}

export interface Integrations_getIntegrationsSpeechTtsEngineParams {
  /** The engine ID */
  engineId: string;
  query?: {
    /** Include voices for the engine */
    includeVoices?: boolean;
  };
}

export interface Integrations_getIntegrationsSpeechTtsEngineVoicesParams {
  /** The engine ID */
  engineId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Integrations_getIntegrationsSpeechTtsEngineVoiceParams {
  /** The engine ID */
  engineId: string;
  /** The voice ID */
  voiceId: string;
}

export interface Integrations_putIntegrationsSpeechTtsSettingsParams {
  /** Updated TtsSettings */
  body: Schemas.TtsSettings;
}

export interface Integrations_getIntegrationsTypesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Integrations_getIntegrationsTypeParams {
  /** Integration Type Id */
  typeId: string;
}

export interface Integrations_getIntegrationsTypeConfigschemaParams {
  /** Integration Type Id */
  typeId: string;
  /** Config schema type */
  configType: "properties" | "advanced";
}

export interface Integrations_getIntegrationsUnifiedcommunicationsClientappsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Integrations_getIntegrationsUnifiedcommunicationsClientappParams {
  /** 3rd Party Service Type */
  ucIntegrationId: string;
}

export interface Integrations_putIntegrationsUnifiedcommunicationThirdpartypresencesParams {
  /** UC Integration ID */
  ucIntegrationId: string;
  /** List of User presences */
  body: Schemas.UCThirdPartyPresence[];
}

export interface Integrations_getIntegrationsUserappsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** The type of UserApp to filter by */
    appHost?: string;
  };
}

export interface Integrations_postIntegrationsWebhookEventsParams {
  /** The token of the webhook to be invoked */
  tokenId: string;
  /** Webhook Invocation Payload */
  body: { [key: string]: { [key: string]: unknown } };
}

export interface Integrations_getIntegrationParams {
  /** Integration Id */
  integrationId: string;
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Integrations_patchIntegrationParams {
  /** Integration Id */
  integrationId: string;
  /** Integration Update */
  body?: Schemas.Integration;
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Integrations_deleteIntegrationParams {
  /** Integration Id */
  integrationId: string;
}

export interface Integrations_getIntegrationConfigCurrentParams {
  /** Integration Id */
  integrationId: string;
}

export interface Integrations_putIntegrationConfigCurrentParams {
  /** Integration Id */
  integrationId: string;
  /** Integration Configuration */
  body?: Schemas.IntegrationConfiguration;
}

/**
 * Integrations API (86 operations).
 * @see https://developer.genesys.cloud/platform/integrations/
 */
export class IntegrationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * List integrations
   *
   * `GET /api/v2/integrations`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations
   */
  async getIntegrations(params: Integrations_getIntegrationsParams = {}, options?: RequestOptions): Promise<Schemas.IntegrationEntityListing> {
    return this.http.request<Schemas.IntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an integration.
   *
   * `POST /api/v2/integrations`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations
   */
  async postIntegrations(params: Integrations_postIntegrationsParams = {}, options?: RequestOptions): Promise<Schemas.Integration> {
    return this.http.request<Schemas.Integration>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations",
      body: params.body,
    });
  }

  /**
   * Retrieves all actions associated with filters passed in via query param.
   *
   * `GET /api/v2/integrations/actions`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions
   */
  async getIntegrationsActions(params: Integrations_getIntegrationsActionsParams = {}, options?: RequestOptions): Promise<Schemas.ActionEntityListing> {
    return this.http.request<Schemas.ActionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new Action. Not supported for 'Function Integration' actions. Function integrations must be created as drafts to allow managing of uploading required ZIP function package before they may be used as a published action.
   *
   * `POST /api/v2/integrations/actions`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions
   */
  async postIntegrationsActions(params: Integrations_postIntegrationsActionsParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions",
      body: params.body,
    });
  }

  /**
   * Retrieves all categories of available Actions
   *
   * `GET /api/v2/integrations/actions/categories`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-categories
   */
  async getIntegrationsActionsCategories(params: Integrations_getIntegrationsActionsCategoriesParams = {}, options?: RequestOptions): Promise<Schemas.CategoryEntityListing> {
    return this.http.request<Schemas.CategoryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/categories",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieves the available mTLS client certificates in use. This endpoint will return inconsistent results while a certificate rotation is in progress.
   *
   * `GET /api/v2/integrations/actions/certificates`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:actionCertificate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates
   */
  async getIntegrationsActionsCertificates(params: Integrations_getIntegrationsActionsCertificatesParams = {}, options?: RequestOptions): Promise<Schemas.ActionCertificateListing> {
    return this.http.request<Schemas.ActionCertificateListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/certificates",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieves basic info about trusted root CA certificates
   *
   * `GET /api/v2/integrations/actions/certificates/truststore`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:actionCertificate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates-truststore
   */
  async getIntegrationsActionsCertificatesTruststore(options?: RequestOptions): Promise<Schemas.TrustedCertificates> {
    return this.http.request<Schemas.TrustedCertificates>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/certificates/truststore",
    });
  }

  /**
   * Retrieves all action drafts associated with the filters passed in via query param.
   *
   * `GET /api/v2/integrations/actions/drafts`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-drafts
   */
  async getIntegrationsActionsDrafts(params: Integrations_getIntegrationsActionsDraftsParams = {}, options?: RequestOptions): Promise<Schemas.ActionEntityListing> {
    return this.http.request<Schemas.ActionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/drafts",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new Draft
   *
   * `POST /api/v2/integrations/actions/drafts`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions-drafts
   */
  async postIntegrationsActionsDrafts(params: Integrations_postIntegrationsActionsDraftsParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/drafts",
      body: params.body,
    });
  }

  /**
   * Get action function settings for Action
   *
   * `GET /api/v2/integrations/actions/functions/runtimes`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:actionFunction:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-functions-runtimes
   */
  async getIntegrationsActionsFunctionsRuntimes(options?: RequestOptions): Promise<Schemas.FunctionRuntime[]> {
    return this.http.request<Schemas.FunctionRuntime[]>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/functions/runtimes",
    });
  }

  /**
   * Retrieves a single Action matching id.
   *
   * `GET /api/v2/integrations/actions/{actionId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId-
   */
  async getIntegrationsAction(params: Integrations_getIntegrationsActionParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}",
      pathParams: { actionId: params.actionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Patch an Action
   *
   * `PATCH /api/v2/integrations/actions/{actionId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId-
   */
  async patchIntegrationsAction(params: Integrations_patchIntegrationsActionParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "PATCH",
      path: "/api/v2/integrations/actions/{actionId}",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Delete an Action
   *
   * `DELETE /api/v2/integrations/actions/{actionId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId-
   */
  async deleteIntegrationsAction(params: Integrations_deleteIntegrationsActionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/integrations/actions/{actionId}",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Retrieve a Draft
   *
   * `GET /api/v2/integrations/actions/{actionId}/draft`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft
   */
  async getIntegrationsActionDraft(params: Integrations_getIntegrationsActionDraftParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/draft",
      pathParams: { actionId: params.actionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new Draft from existing Action
   *
   * `POST /api/v2/integrations/actions/{actionId}/draft`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft
   */
  async postIntegrationsActionDraft(params: Integrations_postIntegrationsActionDraftParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/draft",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Update an existing Draft
   *
   * `PATCH /api/v2/integrations/actions/{actionId}/draft`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId--draft
   */
  async patchIntegrationsActionDraft(params: Integrations_patchIntegrationsActionDraftParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "PATCH",
      path: "/api/v2/integrations/actions/{actionId}/draft",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Delete a Draft
   *
   * `DELETE /api/v2/integrations/actions/{actionId}/draft`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId--draft
   */
  async deleteIntegrationsActionDraft(params: Integrations_deleteIntegrationsActionDraftParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/integrations/actions/{actionId}/draft",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Get draft function settings for Action
   *
   * `GET /api/v2/integrations/actions/{actionId}/draft/function`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:actionFunction:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-function
   */
  async getIntegrationsActionDraftFunction(params: Integrations_getIntegrationsActionDraftFunctionParams, options?: RequestOptions): Promise<Schemas.FunctionConfig> {
    return this.http.request<Schemas.FunctionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/draft/function",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Update draft function settings.
   *
   * `PUT /api/v2/integrations/actions/{actionId}/draft/function`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:actionFunction:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-actions--actionId--draft-function
   */
  async putIntegrationsActionDraftFunction(params: Integrations_putIntegrationsActionDraftFunctionParams, options?: RequestOptions): Promise<Schemas.FunctionConfig> {
    return this.http.request<Schemas.FunctionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/actions/{actionId}/draft/function",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Create upload presigned URL for draft function package file.
   *
   * `POST /api/v2/integrations/actions/{actionId}/draft/function/upload`
   * OAuth Scopes: upload
   * Permissions (ANY): integrations:actionFunction:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
   */
  async postIntegrationsActionDraftFunctionUpload(params: Integrations_postIntegrationsActionDraftFunctionUploadParams, options?: RequestOptions): Promise<Schemas.FunctionUploadResponse> {
    return this.http.request<Schemas.FunctionUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/draft/function/upload",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Publish a Draft and make it the active Action configuration
   *
   * `POST /api/v2/integrations/actions/{actionId}/draft/publish`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-publish
   */
  async postIntegrationsActionDraftPublish(params: Integrations_postIntegrationsActionDraftPublishParams, options?: RequestOptions): Promise<Schemas.Action> {
    return this.http.request<Schemas.Action>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/draft/publish",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Retrieve schema for a Draft based on filename.
   *
   * `GET /api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-schemas--fileName-
   */
  async getIntegrationsActionDraftSchema(params: Integrations_getIntegrationsActionDraftSchemaParams, options?: RequestOptions): Promise<Schemas.JsonSchemaDocument> {
    return this.http.request<Schemas.JsonSchemaDocument>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}",
      pathParams: { actionId: params.actionId, fileName: params.fileName },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve templates for a Draft based on filename.
   *
   * `GET /api/v2/integrations/actions/{actionId}/draft/templates/{fileName}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-templates--fileName-
   */
  async getIntegrationsActionDraftTemplate(params: Integrations_getIntegrationsActionDraftTemplateParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/draft/templates/{fileName}",
      pathParams: { actionId: params.actionId, fileName: params.fileName },
      accept: "text/plain",
    });
  }

  /**
   * Test the execution of a draft. Responses will show execution steps broken out with intermediate results to help in debugging.
   *
   * `POST /api/v2/integrations/actions/{actionId}/draft/test`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:action:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-test
   */
  async postIntegrationsActionDraftTest(params: Integrations_postIntegrationsActionDraftTestParams, options?: RequestOptions): Promise<Schemas.TestExecutionResult> {
    return this.http.request<Schemas.TestExecutionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/draft/test",
      pathParams: { actionId: params.actionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Validate current Draft configuration.
   *
   * `GET /api/v2/integrations/actions/{actionId}/draft/validation`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:action:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-validation
   */
  async getIntegrationsActionDraftValidation(params: Integrations_getIntegrationsActionDraftValidationParams, options?: RequestOptions): Promise<Schemas.DraftValidationResult> {
    return this.http.request<Schemas.DraftValidationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/draft/validation",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Execute Action and return response from 3rd party.  Responses will follow the schemas defined on the Action for success and error.
   *
   * `POST /api/v2/integrations/actions/{actionId}/execute`
   * OAuth Scopes: integrations
   * Permissions (ANY): bridge:actions:execute, integrations:action:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--execute
   */
  async postIntegrationsActionExecute(params: Integrations_postIntegrationsActionExecuteParams, options?: RequestOptions): Promise<{ [key: string]: unknown }> {
    return this.http.request<{ [key: string]: unknown }>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/execute",
      pathParams: { actionId: params.actionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get published function settings for Action
   *
   * `GET /api/v2/integrations/actions/{actionId}/function`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:actionFunction:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--function
   */
  async getIntegrationsActionFunction(params: Integrations_getIntegrationsActionFunctionParams, options?: RequestOptions): Promise<Schemas.FunctionConfig> {
    return this.http.request<Schemas.FunctionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/function",
      pathParams: { actionId: params.actionId },
    });
  }

  /**
   * Retrieve schema for an action based on filename.
   *
   * `GET /api/v2/integrations/actions/{actionId}/schemas/{fileName}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--schemas--fileName-
   */
  async getIntegrationsActionSchema(params: Integrations_getIntegrationsActionSchemaParams, options?: RequestOptions): Promise<Schemas.JsonSchemaDocument> {
    return this.http.request<Schemas.JsonSchemaDocument>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/schemas/{fileName}",
      pathParams: { actionId: params.actionId, fileName: params.fileName },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve text of templates for an action based on filename.
   *
   * `GET /api/v2/integrations/actions/{actionId}/templates/{fileName}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--templates--fileName-
   */
  async getIntegrationsActionTemplate(params: Integrations_getIntegrationsActionTemplateParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/actions/{actionId}/templates/{fileName}",
      pathParams: { actionId: params.actionId, fileName: params.fileName },
      accept: "text/plain",
    });
  }

  /**
   * Test the execution of an action. Responses will show execution steps broken out with intermediate results to help in debugging.
   *
   * `POST /api/v2/integrations/actions/{actionId}/test`
   * OAuth Scopes: integrations
   * Permissions (ANY): bridge:actions:execute, integrations:action:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--test
   */
  async postIntegrationsActionTest(params: Integrations_postIntegrationsActionTestParams, options?: RequestOptions): Promise<Schemas.TestExecutionResult> {
    return this.http.request<Schemas.TestExecutionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/test",
      pathParams: { actionId: params.actionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a list of botConnector bots for this integration
   *
   * `GET /api/v2/integrations/botconnector/{integrationId}/bots`
   * OAuth Scopes: textbots, textbots:readonly
   * Permissions (ANY): integration:botconnector:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots
   */
  async getIntegrationsBotconnectorIntegrationIdBots(params: Integrations_getIntegrationsBotconnectorIntegrationIdBotsParams, options?: RequestOptions): Promise<Schemas.BotList> {
    return this.http.request<Schemas.BotList>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/botconnector/{integrationId}/bots",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Set a list of botConnector bots plus versions for this integration
   *
   * `PUT /api/v2/integrations/botconnector/{integrationId}/bots`
   * OAuth Scopes: textbots
   * Permissions (ANY): integration:botconnector:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-botconnector--integrationId--bots
   */
  async putIntegrationsBotconnectorIntegrationIdBots(params: Integrations_putIntegrationsBotconnectorIntegrationIdBotsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/botconnector/{integrationId}/bots",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

  /**
   * Get a summary list of botConnector bots for this integration
   *
   * `GET /api/v2/integrations/botconnector/{integrationId}/bots/summaries`
   * OAuth Scopes: textbots, textbots:readonly
   * Permissions (ANY): integration:botconnector:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots-summaries
   */
  async getIntegrationsBotconnectorIntegrationIdBotsSummaries(params: Integrations_getIntegrationsBotconnectorIntegrationIdBotsSummariesParams, options?: RequestOptions): Promise<Schemas.BotConnectorBotSummaryEntityListing> {
    return this.http.request<Schemas.BotConnectorBotSummaryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/botconnector/{integrationId}/bots/summaries",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a specific botConnector bot, plus versions, for this integration
   *
   * `GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}`
   * OAuth Scopes: textbots, textbots:readonly
   * Permissions (ANY): integration:botconnector:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId-
   */
  async getIntegrationsBotconnectorIntegrationIdBot(params: Integrations_getIntegrationsBotconnectorIntegrationIdBotParams, options?: RequestOptions): Promise<Schemas.BotConnectorBot> {
    return this.http.request<Schemas.BotConnectorBot>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/botconnector/{integrationId}/bots/{botId}",
      pathParams: { integrationId: params.integrationId, botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of bot versions for a bot
   *
   * `GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions`
   * OAuth Scopes: textbots, textbots:readonly
   * Permissions (ANY): integration:botconnector:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId--versions
   */
  async getIntegrationsBotconnectorIntegrationIdBotVersions(params: Integrations_getIntegrationsBotconnectorIntegrationIdBotVersionsParams, options?: RequestOptions): Promise<Schemas.BotConnectorBotVersionSummaryEntityListing> {
    return this.http.request<Schemas.BotConnectorBotVersionSummaryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions",
      pathParams: { integrationId: params.integrationId, botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * List permitted client app integrations for the logged in user
   *
   * `GET /api/v2/integrations/clientapps`
   * OAuth Scopes: integrations, integrations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-clientapps
   */
  async getIntegrationsClientapps(params: Integrations_getIntegrationsClientappsParams = {}, options?: RequestOptions): Promise<Schemas.ClientAppEntityListing> {
    return this.http.request<Schemas.ClientAppEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/clientapps",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * List multiple sets of credentials
   *
   * This endpoint is deprecated. Please see the Listing API (GET /api/v2/integrations/credentials/listing)
   *
   * `GET /api/v2/integrations/credentials`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials
   */
  async getIntegrationsCredentials(params: Integrations_getIntegrationsCredentialsParams = {}, options?: RequestOptions): Promise<Schemas.CredentialInfoListing> {
    return this.http.request<Schemas.CredentialInfoListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/credentials",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a set of credentials
   *
   * `POST /api/v2/integrations/credentials`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-credentials
   */
  async postIntegrationsCredentials(params: Integrations_postIntegrationsCredentialsParams = {}, options?: RequestOptions): Promise<Schemas.CredentialInfo> {
    return this.http.request<Schemas.CredentialInfo>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/credentials",
      body: params.body,
    });
  }

  /**
   * List multiple sets of credentials using cursor-based paging
   *
   * `GET /api/v2/integrations/credentials/listing`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-listing
   */
  async getIntegrationsCredentialsListing(params: Integrations_getIntegrationsCredentialsListingParams = {}, options?: RequestOptions): Promise<Schemas.CredentialInfoCursorListing> {
    return this.http.request<Schemas.CredentialInfoCursorListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/credentials/listing",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * List all credential types
   *
   * `GET /api/v2/integrations/credentials/types`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-types
   */
  async getIntegrationsCredentialsTypes(options?: RequestOptions): Promise<Schemas.CredentialType[]> {
    return this.http.request<Schemas.CredentialType[]>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/credentials/types",
    });
  }

  /**
   * Get a single credential with sensitive fields redacted
   *
   * `GET /api/v2/integrations/credentials/{credentialId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials--credentialId-
   */
  async getIntegrationsCredential(params: Integrations_getIntegrationsCredentialParams, options?: RequestOptions): Promise<Schemas.Credential> {
    return this.http.request<Schemas.Credential>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/credentials/{credentialId}",
      pathParams: { credentialId: params.credentialId },
    });
  }

  /**
   * Update a set of credentials
   *
   * `PUT /api/v2/integrations/credentials/{credentialId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-credentials--credentialId-
   */
  async putIntegrationsCredential(params: Integrations_putIntegrationsCredentialParams, options?: RequestOptions): Promise<Schemas.CredentialInfo> {
    return this.http.request<Schemas.CredentialInfo>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/credentials/{credentialId}",
      pathParams: { credentialId: params.credentialId },
      body: params.body,
    });
  }

  /**
   * Delete a set of credentials
   *
   * `DELETE /api/v2/integrations/credentials/{credentialId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-credentials--credentialId-
   */
  async deleteIntegrationsCredential(params: Integrations_deleteIntegrationsCredentialParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/integrations/credentials/{credentialId}",
      pathParams: { credentialId: params.credentialId },
    });
  }

  /**
   * Get a list of Audio Connector integrations
   *
   * `GET /api/v2/integrations/speech/audioconnector`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector
   */
  async getIntegrationsSpeechAudioconnector(params: Integrations_getIntegrationsSpeechAudioconnectorParams = {}, options?: RequestOptions): Promise<Schemas.AudioConnectorIntegrationEntityListing> {
    return this.http.request<Schemas.AudioConnectorIntegrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/audioconnector",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get an Audio Connector integration
   *
   * `GET /api/v2/integrations/speech/audioconnector/{integrationId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector--integrationId-
   */
  async getIntegrationsSpeechAudioconnectorIntegrationId(params: Integrations_getIntegrationsSpeechAudioconnectorIntegrationIdParams, options?: RequestOptions): Promise<Schemas.AudioConnectorIntegration> {
    return this.http.request<Schemas.AudioConnectorIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/audioconnector/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get a list of Dialogflow agents in the customers' Google accounts
   *
   * `GET /api/v2/integrations/speech/dialogflow/agents`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents
   */
  async getIntegrationsSpeechDialogflowAgents(params: Integrations_getIntegrationsSpeechDialogflowAgentsParams = {}, options?: RequestOptions): Promise<Schemas.DialogflowAgentSummaryEntityListing> {
    return this.http.request<Schemas.DialogflowAgentSummaryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/dialogflow/agents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a Dialogflow agent
   *
   * `GET /api/v2/integrations/speech/dialogflow/agents/{agentId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents--agentId-
   */
  async getIntegrationsSpeechDialogflowAgent(params: Integrations_getIntegrationsSpeechDialogflowAgentParams, options?: RequestOptions): Promise<Schemas.DialogflowAgent> {
    return this.http.request<Schemas.DialogflowAgent>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/dialogflow/agents/{agentId}",
      pathParams: { agentId: params.agentId },
    });
  }

  /**
   * Get a list of Dialogflow CX agents in the customers' Google accounts
   *
   * `GET /api/v2/integrations/speech/dialogflowcx/agents`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents
   */
  async getIntegrationsSpeechDialogflowcxAgents(params: Integrations_getIntegrationsSpeechDialogflowcxAgentsParams = {}, options?: RequestOptions): Promise<Schemas.DialogflowCXAgentSummaryEntityListing> {
    return this.http.request<Schemas.DialogflowCXAgentSummaryEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/dialogflowcx/agents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a Dialogflow CX agent
   *
   * `GET /api/v2/integrations/speech/dialogflowcx/agents/{agentId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents--agentId-
   */
  async getIntegrationsSpeechDialogflowcxAgent(params: Integrations_getIntegrationsSpeechDialogflowcxAgentParams, options?: RequestOptions): Promise<Schemas.DialogflowCXAgent> {
    return this.http.request<Schemas.DialogflowCXAgent>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/dialogflowcx/agents/{agentId}",
      pathParams: { agentId: params.agentId },
    });
  }

  /**
   * Get details about a Lex bot alias
   *
   * `GET /api/v2/integrations/speech/lex/bot/alias/{aliasId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot-alias--aliasId-
   */
  async getIntegrationsSpeechLexBotAlias(params: Integrations_getIntegrationsSpeechLexBotAliasParams, options?: RequestOptions): Promise<Schemas.LexBotAlias> {
    return this.http.request<Schemas.LexBotAlias>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lex/bot/alias/{aliasId}",
      pathParams: { aliasId: params.aliasId },
    });
  }

  /**
   * Get a list of aliases for a bot in the customer's AWS accounts
   *
   * `GET /api/v2/integrations/speech/lex/bot/{botId}/aliases`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot--botId--aliases
   */
  async getIntegrationsSpeechLexBotBotIdAliases(params: Integrations_getIntegrationsSpeechLexBotBotIdAliasesParams, options?: RequestOptions): Promise<Schemas.LexBotAliasEntityListing> {
    return this.http.request<Schemas.LexBotAliasEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lex/bot/{botId}/aliases",
      pathParams: { botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of Lex bots in the customers' AWS accounts
   *
   * `GET /api/v2/integrations/speech/lex/bots`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bots
   */
  async getIntegrationsSpeechLexBots(params: Integrations_getIntegrationsSpeechLexBotsParams = {}, options?: RequestOptions): Promise<Schemas.LexBotEntityListing> {
    return this.http.request<Schemas.LexBotEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lex/bots",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a Lex V2 bot alias
   *
   * `GET /api/v2/integrations/speech/lexv2/bot/alias/{aliasId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot-alias--aliasId-
   */
  async getIntegrationsSpeechLexv2BotAlias(params: Integrations_getIntegrationsSpeechLexv2BotAliasParams, options?: RequestOptions): Promise<Schemas.LexV2BotAlias> {
    return this.http.request<Schemas.LexV2BotAlias>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lexv2/bot/alias/{aliasId}",
      pathParams: { aliasId: params.aliasId },
    });
  }

  /**
   * Get a list of aliases for a Lex V2 bot
   *
   * `GET /api/v2/integrations/speech/lexv2/bot/{botId}/aliases`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot--botId--aliases
   */
  async getIntegrationsSpeechLexv2BotBotIdAliases(params: Integrations_getIntegrationsSpeechLexv2BotBotIdAliasesParams, options?: RequestOptions): Promise<Schemas.LexV2BotAliasEntityListing> {
    return this.http.request<Schemas.LexV2BotAliasEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lexv2/bot/{botId}/aliases",
      pathParams: { botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of Lex V2 bots
   *
   * `GET /api/v2/integrations/speech/lexv2/bots`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bots
   */
  async getIntegrationsSpeechLexv2Bots(params: Integrations_getIntegrationsSpeechLexv2BotsParams = {}, options?: RequestOptions): Promise<Schemas.LexV2BotEntityListing> {
    return this.http.request<Schemas.LexV2BotEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/lexv2/bots",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of Nuance bots available in the specified Integration
   *
   * If the 'onlyRegisteredBots' param is set, the returned data will only include the Nuance bots which have configured client secrets within the Integration,  otherwise all of the Nuance bots available to the Integration's configured discovery credentials are returned.
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBots(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsParams, options?: RequestOptions): Promise<Schemas.NuanceBotEntityListing> {
    return this.http.request<Schemas.NuanceBotEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of Nuance bots in the specified Integration asynchronously
   *
   * `POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs
   */
  async postIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobs(params: Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobsParams, options?: RequestOptions): Promise<Schemas.AsyncJob> {
    return this.http.request<Schemas.AsyncJob>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the status of an asynchronous Nuance bots GET job
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId-
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJob(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobParams, options?: RequestOptions): Promise<Schemas.AsyncJob> {
    return this.http.request<Schemas.AsyncJob>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, jobId: params.jobId },
    });
  }

  /**
   * Get the result of an asynchronous Nuance bots GET job
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId--results
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobResults(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotsJobResultsParams, options?: RequestOptions): Promise<Schemas.NuanceBotEntityListing> {
    return this.http.request<Schemas.NuanceBotEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, jobId: params.jobId },
    });
  }

  /**
   * Update the Nuance bot list for the specific bots made available to Genesys Cloud in the specified Integration
   *
   * `PUT /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-settings
   */
  async putIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchSettings(params: Integrations_putIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId },
      body: params.body,
    });
  }

  /**
   * Try out a single credential for a Nuance bot to know if the secret is correct
   *
   * `POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-validate
   */
  async postIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchValidate(params: Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotsLaunchValidateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId },
      body: params.body,
    });
  }

  /**
   * Get a Nuance bot in the specified Integration
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId-
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBot(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotParams, options?: RequestOptions): Promise<Schemas.NuanceBot> {
    return this.http.request<Schemas.NuanceBot>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Nuance bot in the specified Integration asynchronously
   *
   * `POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs
   */
  async postIntegrationsSpeechNuanceNuanceIntegrationIdBotJobs(params: Integrations_postIntegrationsSpeechNuanceNuanceIntegrationIdBotJobsParams, options?: RequestOptions): Promise<Schemas.AsyncJob> {
    return this.http.request<Schemas.AsyncJob>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, botId: params.botId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Get the status of an asynchronous Nuance bot GET job
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId-
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBotJob(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotJobParams, options?: RequestOptions): Promise<Schemas.AsyncJob> {
    return this.http.request<Schemas.AsyncJob>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, botId: params.botId, jobId: params.jobId },
    });
  }

  /**
   * Get the result of an asynchronous Nuance bot GET job
   *
   * `GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId--results
   */
  async getIntegrationsSpeechNuanceNuanceIntegrationIdBotJobResults(params: Integrations_getIntegrationsSpeechNuanceNuanceIntegrationIdBotJobResultsParams, options?: RequestOptions): Promise<Schemas.NuanceBot> {
    return this.http.request<Schemas.NuanceBot>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results",
      pathParams: { nuanceIntegrationId: params.nuanceIntegrationId, botId: params.botId, jobId: params.jobId },
    });
  }

  /**
   * Get a list of STT engines enabled for org
   *
   * `GET /api/v2/integrations/speech/stt/engines`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines
   */
  async getIntegrationsSpeechSttEngines(params: Integrations_getIntegrationsSpeechSttEnginesParams = {}, options?: RequestOptions): Promise<Schemas.SttEngineEntityListing> {
    return this.http.request<Schemas.SttEngineEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/stt/engines",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a STT engine
   *
   * `GET /api/v2/integrations/speech/stt/engines/{engineId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines--engineId-
   */
  async getIntegrationsSpeechSttEngine(params: Integrations_getIntegrationsSpeechSttEngineParams, options?: RequestOptions): Promise<Schemas.SttEngineEntity> {
    return this.http.request<Schemas.SttEngineEntity>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/stt/engines/{engineId}",
      pathParams: { engineId: params.engineId },
    });
  }

  /**
   * Get a list of TTS engines enabled for org
   *
   * `GET /api/v2/integrations/speech/tts/engines`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines
   */
  async getIntegrationsSpeechTtsEngines(params: Integrations_getIntegrationsSpeechTtsEnginesParams = {}, options?: RequestOptions): Promise<Schemas.TtsEngineEntityListing> {
    return this.http.request<Schemas.TtsEngineEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/tts/engines",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a TTS engine
   *
   * `GET /api/v2/integrations/speech/tts/engines/{engineId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId-
   */
  async getIntegrationsSpeechTtsEngine(params: Integrations_getIntegrationsSpeechTtsEngineParams, options?: RequestOptions): Promise<Schemas.TtsEngineEntity> {
    return this.http.request<Schemas.TtsEngineEntity>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/tts/engines/{engineId}",
      pathParams: { engineId: params.engineId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of voices for a TTS engine
   *
   * `GET /api/v2/integrations/speech/tts/engines/{engineId}/voices`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices
   */
  async getIntegrationsSpeechTtsEngineVoices(params: Integrations_getIntegrationsSpeechTtsEngineVoicesParams, options?: RequestOptions): Promise<Schemas.TtsVoiceEntityListing> {
    return this.http.request<Schemas.TtsVoiceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/tts/engines/{engineId}/voices",
      pathParams: { engineId: params.engineId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about a specific voice for a TTS engine
   *
   * `GET /api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices--voiceId-
   */
  async getIntegrationsSpeechTtsEngineVoice(params: Integrations_getIntegrationsSpeechTtsEngineVoiceParams, options?: RequestOptions): Promise<Schemas.TtsVoiceEntity> {
    return this.http.request<Schemas.TtsVoiceEntity>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}",
      pathParams: { engineId: params.engineId, voiceId: params.voiceId },
    });
  }

  /**
   * Get TTS settings for an org
   *
   * `GET /api/v2/integrations/speech/tts/settings`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-settings
   */
  async getIntegrationsSpeechTtsSettings(options?: RequestOptions): Promise<Schemas.TtsSettings> {
    return this.http.request<Schemas.TtsSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/speech/tts/settings",
    });
  }

  /**
   * Update TTS settings for an org
   *
   * `PUT /api/v2/integrations/speech/tts/settings`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-tts-settings
   */
  async putIntegrationsSpeechTtsSettings(params: Integrations_putIntegrationsSpeechTtsSettingsParams, options?: RequestOptions): Promise<Schemas.TtsSettings> {
    return this.http.request<Schemas.TtsSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/speech/tts/settings",
      body: params.body,
    });
  }

  /**
   * List integration types
   *
   * `GET /api/v2/integrations/types`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types
   */
  async getIntegrationsTypes(params: Integrations_getIntegrationsTypesParams = {}, options?: RequestOptions): Promise<Schemas.IntegrationTypeEntityListing> {
    return this.http.request<Schemas.IntegrationTypeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/types",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get integration type.
   *
   * `GET /api/v2/integrations/types/{typeId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId-
   */
  async getIntegrationsType(params: Integrations_getIntegrationsTypeParams, options?: RequestOptions): Promise<Schemas.IntegrationType> {
    return this.http.request<Schemas.IntegrationType>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/types/{typeId}",
      pathParams: { typeId: params.typeId },
    });
  }

  /**
   * Get properties config schema for an integration type.
   *
   * `GET /api/v2/integrations/types/{typeId}/configschemas/{configType}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId--configschemas--configType-
   */
  async getIntegrationsTypeConfigschema(params: Integrations_getIntegrationsTypeConfigschemaParams, options?: RequestOptions): Promise<Schemas.JsonSchemaDocument> {
    return this.http.request<Schemas.JsonSchemaDocument>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/types/{typeId}/configschemas/{configType}",
      pathParams: { typeId: params.typeId, configType: params.configType },
    });
  }

  /**
   * List UC integration client application configurations.
   *
   * This endpoint returns basic UI configuration data for all Unified Communications integrations client applications enabled.
   *
   * `GET /api/v2/integrations/unifiedcommunications/clientapps`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integration:unifiedCommunications:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps
   */
  async getIntegrationsUnifiedcommunicationsClientapps(params: Integrations_getIntegrationsUnifiedcommunicationsClientappsParams = {}, options?: RequestOptions): Promise<Schemas.UnifiedCommunicationsIntegrationListing> {
    return this.http.request<Schemas.UnifiedCommunicationsIntegrationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/unifiedcommunications/clientapps",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * UC integration client application configuration.
   *
   * This endpoint returns basic UI configuration data for the specified Unified Communications integration client application.
   *
   * `GET /api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integration:unifiedCommunications:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps--ucIntegrationId-
   */
  async getIntegrationsUnifiedcommunicationsClientapp(params: Integrations_getIntegrationsUnifiedcommunicationsClientappParams, options?: RequestOptions): Promise<Schemas.UnifiedCommunicationsIntegration> {
    return this.http.request<Schemas.UnifiedCommunicationsIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}",
      pathParams: { ucIntegrationId: params.ucIntegrationId },
    });
  }

  /**
   * Bulk integration presence ingestion
   *
   * This endpoint accepts bulk presence updates from a 3rd-party presence integration and maps the 3rd-party user to a Genesys Cloud user via the matching email address. The 3rd-party presence value will be mapped to a Genesys Cloud organization presence definition value.
   *
   * `PUT /api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences`
   * OAuth Scopes: presence
   * Permissions (ANY): integration:presence:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-unifiedcommunications--ucIntegrationId--thirdpartypresences
   */
  async putIntegrationsUnifiedcommunicationThirdpartypresences(params: Integrations_putIntegrationsUnifiedcommunicationThirdpartypresencesParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences",
      pathParams: { ucIntegrationId: params.ucIntegrationId },
      body: params.body,
    });
  }

  /**
   * List permitted user app integrations for the logged in user
   *
   * `GET /api/v2/integrations/userapps`
   * OAuth Scopes: integrations, integrations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-userapps
   */
  async getIntegrationsUserapps(params: Integrations_getIntegrationsUserappsParams = {}, options?: RequestOptions): Promise<Schemas.UserAppEntityListing> {
    return this.http.request<Schemas.UserAppEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/userapps",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Invoke Webhook
   *
   * `POST /api/v2/integrations/webhooks/{tokenId}/events`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-webhooks--tokenId--events
   */
  async postIntegrationsWebhookEvents(params: Integrations_postIntegrationsWebhookEventsParams, options?: RequestOptions): Promise<Schemas.WebhookInvocationResponse> {
    return this.http.request<Schemas.WebhookInvocationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/webhooks/{tokenId}/events",
      pathParams: { tokenId: params.tokenId },
      body: params.body,
    });
  }

  /**
   * Get integration.
   *
   * `GET /api/v2/integrations/{integrationId}`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId-
   */
  async getIntegration(params: Integrations_getIntegrationParams, options?: RequestOptions): Promise<Schemas.Integration> {
    return this.http.request<Schemas.Integration>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an integration.
   *
   * `PATCH /api/v2/integrations/{integrationId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations--integrationId-
   */
  async patchIntegration(params: Integrations_patchIntegrationParams, options?: RequestOptions): Promise<Schemas.Integration> {
    return this.http.request<Schemas.Integration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/integrations/{integrationId}",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Delete integration.
   *
   * `DELETE /api/v2/integrations/{integrationId}`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations--integrationId-
   */
  async deleteIntegration(params: Integrations_deleteIntegrationParams, options?: RequestOptions): Promise<Schemas.Integration> {
    return this.http.request<Schemas.Integration>({
      ...options,
      method: "DELETE",
      path: "/api/v2/integrations/{integrationId}",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Get integration configuration.
   *
   * `GET /api/v2/integrations/{integrationId}/config/current`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId--config-current
   */
  async getIntegrationConfigCurrent(params: Integrations_getIntegrationConfigCurrentParams, options?: RequestOptions): Promise<Schemas.IntegrationConfiguration> {
    return this.http.request<Schemas.IntegrationConfiguration>({
      ...options,
      method: "GET",
      path: "/api/v2/integrations/{integrationId}/config/current",
      pathParams: { integrationId: params.integrationId },
    });
  }

  /**
   * Update integration configuration.
   *
   * `PUT /api/v2/integrations/{integrationId}/config/current`
   * OAuth Scopes: integrations
   * Permissions (ANY): integrations:integration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations--integrationId--config-current
   */
  async putIntegrationConfigCurrent(params: Integrations_putIntegrationConfigCurrentParams, options?: RequestOptions): Promise<Schemas.IntegrationConfiguration> {
    return this.http.request<Schemas.IntegrationConfiguration>({
      ...options,
      method: "PUT",
      path: "/api/v2/integrations/{integrationId}/config/current",
      pathParams: { integrationId: params.integrationId },
      body: params.body,
    });
  }

}
