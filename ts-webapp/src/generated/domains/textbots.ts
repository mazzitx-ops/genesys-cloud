/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Textbots (textbots)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Textbots_postTextbotsBotflowsSessionsParams {
  body: Schemas.TextBotFlowLaunchRequest;
}

export interface Textbots_postTextbotsBotflowsSessionTurnsParams {
  /** The bot flow session ID, typically obtained from 'POST /api/v2/textbots/botflows/sessions' */
  sessionId: string;
  body: Schemas.TextBotFlowTurnRequest;
}

export interface Textbots_postTextbotsBotsExecuteParams {
  body: Schemas.PostTextRequest;
}

export interface Textbots_getTextbotsBotsSearchParams {
  query?: {
    /** Bot types */
    botType?: ("GenesysBotConnector" | "GenesysDialogEngine" | "AmazonLex" | "GoogleDialogFlowES" | "GoogleDialogFlowCX" | "NuanceDlg" | "GenesysBotFlow" | "GenesysDigitalBotFlow" | "GenesysVoiceSurveyFlow" | "GenesysDigitalBotConnector")[];
    /** Bot name */
    botName?: string;
    /** Bot IDs. Maximum of 50 */
    botId?: string[];
    /** Include or exclude virtual agent flows, only applies to GenesysBotFlows or GenesysDigitalBotFlows */
    virtualAgentEnabled?: boolean;
    /** The maximum results to return. Maximum of 100 */
    pageSize?: number;
  };
}

/**
 * Textbots API (4 operations).
 * Chatbot Interactions
 */
export class TextbotsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Create an execution instance of a bot flow definition.
   *
   * The launch is asynchronous; use the returned instance ID to post turns to it using 'POST /api/v2/textbots/botflows/sessions/{sessionId}/turns'.
   *
   * `POST /api/v2/textbots/botflows/sessions`
   * OAuth Scopes: textbots
   * Permissions (ANY): textbots:botFlowSession:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions
   */
  async postTextbotsBotflowsSessions(params: Textbots_postTextbotsBotflowsSessionsParams, options?: RequestOptions): Promise<Schemas.TextBotFlowLaunchResponse> {
    return this.http.request<Schemas.TextBotFlowLaunchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/textbots/botflows/sessions",
      body: params.body,
    });
  }

  /**
   * Issue a bot flow turn event
   *
   * Send a turn event to an executing bot flow and produce the next action to take.
   *
   * `POST /api/v2/textbots/botflows/sessions/{sessionId}/turns`
   * OAuth Scopes: textbots
   * Permissions (ANY): textbots:botFlowSession:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions--sessionId--turns
   */
  async postTextbotsBotflowsSessionTurns(params: Textbots_postTextbotsBotflowsSessionTurnsParams, options?: RequestOptions): Promise<Schemas.TextBotFlowTurnResponse> {
    return this.http.request<Schemas.TextBotFlowTurnResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/textbots/botflows/sessions/{sessionId}/turns",
      pathParams: { sessionId: params.sessionId },
      body: params.body,
    });
  }

  /**
   * Send an intent to a bot to start a dialog/interact with it via text
   *
   * This will either start a bot with the given id or relay a communication to an existing bot session.
   *
   * `POST /api/v2/textbots/bots/execute`
   * OAuth Scopes: textbots
   * Permissions (ANY): textbots:session:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-bots-execute
   */
  async postTextbotsBotsExecute(params: Textbots_postTextbotsBotsExecuteParams, options?: RequestOptions): Promise<Schemas.PostTextResponse> {
    return this.http.request<Schemas.PostTextResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/textbots/bots/execute",
      body: params.body,
    });
  }

  /**
   * Find bots using the currently configured friendly name or ID.
   *
   * The name does allow case-insensitive partial string matches or by IDs (up to 50), but not both at the same time. Optionally you can limit the scope of the search by providing one or more bot types.  You can specify the maximum results to return, up to a limit of 100
   *
   * `GET /api/v2/textbots/bots/search`
   * OAuth Scopes: integrations, integrations:readonly
   * Permissions (ANY): integrations:integration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-textbots-bots-search
   */
  async getTextbotsBotsSearch(params: Textbots_getTextbotsBotsSearchParams = {}, options?: RequestOptions): Promise<Schemas.BotSearchResponseEntityListing> {
    return this.http.request<Schemas.BotSearchResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/textbots/bots/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { botType: "multi", botId: "multi" } as Record<string, CollectionFormat>,
    });
  }

}
