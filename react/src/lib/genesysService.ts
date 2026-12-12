import {
  GenesysHttpClient,
  UserOAuthTokenProvider,
  clearPKCESession,
  collectAll,
  getStoredPKCETokens,
  loginPKCEGrant,
  paginateByPageNumber,
  type GenesysRegionInput,
  type OAuthTokenSet,
} from "@mazzitx-ops/genesys-cloud/core";
import { AnalyticsApi } from "@mazzitx-ops/genesys-cloud/domains/analytics";
import { PresenceApi } from "@mazzitx-ops/genesys-cloud/domains/presence";
import { UsersApi } from "@mazzitx-ops/genesys-cloud/domains/users";
import type * as Schemas from "@mazzitx-ops/genesys-cloud/schemas";

export const DEFAULT_SCOPES = [
  "users:readonly",
  "analytics:readonly",
  "presence:readonly",
] as const;

export const PKCE_CONFIG_STORAGE_KEY = "genesys_react_pkce_config";
export const PKCE_TOKEN_PREFIX = "genesys_cloud_pkce";

export interface GenesysAuthConfig {
  region: GenesysRegionInput;
  clientId: string;
  redirectUri: string;
  scopes: string[];
}

export interface GenesysServiceBundle {
  http: GenesysHttpClient;
  users: UsersApi;
  analytics: AnalyticsApi;
  presence: PresenceApi;
}

export interface ConversationMetricsSummary {
  chatInteractions: number;
  totalVoiceCalls: number;
  abandonedVoiceCalls: number;
  answeredVoiceCalls: number;
  inboundVoiceInteractions: number;
  outboundVoiceInteractions: number;
}

export interface AgentOption {
  id: string;
  name: string;
  email: string;
  department?: string;
}

export interface PresenceDetailRow {
  id: string;
  systemPresence: string;
  organizationPresenceLabel: string;
  organizationPresenceId?: string;
  startTime: string;
  endTime?: string;
  durationMs: number;
  isOngoing: boolean;
}

export function loadDefaultAuthConfig(): GenesysAuthConfig {
  const envRegion = import.meta.env.VITE_GENESYS_REGION?.trim() || "us-east-1";
  const envClientId = import.meta.env.VITE_GENESYS_CLIENT_ID?.trim() || "";
  const envRedirect =
    import.meta.env.VITE_GENESYS_REDIRECT_URI?.trim() ||
    `${window.location.origin}${window.location.pathname}`;
  const envScopes = import.meta.env.VITE_GENESYS_SCOPES?.trim()
    ? import.meta.env.VITE_GENESYS_SCOPES.trim().split(/[\s,]+/).filter(Boolean)
    : [...DEFAULT_SCOPES];

  try {
    const saved = window.localStorage.getItem(PKCE_CONFIG_STORAGE_KEY);
    if (saved) {
      const parsed = JSON.parse(saved) as Partial<GenesysAuthConfig>;
      return {
        region: parsed.region || envRegion,
        clientId: parsed.clientId || envClientId,
        redirectUri: parsed.redirectUri || envRedirect,
        scopes: Array.isArray(parsed.scopes) && parsed.scopes.length > 0 ? parsed.scopes : envScopes,
      };
    }
  } catch {
    // Ignore storage read errors and fall back to env defaults.
  }

  return {
    region: envRegion,
    clientId: envClientId,
    redirectUri: envRedirect,
    scopes: envScopes,
  };
}

export function saveAuthConfig(config: GenesysAuthConfig): void {
  try {
    window.localStorage.setItem(PKCE_CONFIG_STORAGE_KEY, JSON.stringify(config));
  } catch {
    // Ignore storage quota issues.
  }
}

/**
 * Initiate or complete Genesys Cloud OAuth 2.0 PKCE authentication via `loginPKCEGrant`.
 */
export async function authenticateWithPKCE(
  config: GenesysAuthConfig,
): Promise<OAuthTokenSet | null> {
  saveAuthConfig(config);
  return loginPKCEGrant({
    region: config.region,
    clientId: config.clientId,
    redirectUri: config.redirectUri,
    scopes: config.scopes,
    storageKeyPrefix: PKCE_TOKEN_PREFIX,
  });
}

export function getExistingPKCETokens(): OAuthTokenSet | null {
  return getStoredPKCETokens({ storageKeyPrefix: PKCE_TOKEN_PREFIX });
}

export function signOutPKCE(): void {
  clearPKCESession({ storageKeyPrefix: PKCE_TOKEN_PREFIX });
}

export function createGenesysServices(params: {
  region: GenesysRegionInput;
  clientId: string;
  tokens: OAuthTokenSet;
  fetch?: typeof globalThis.fetch;
}): GenesysServiceBundle {
  const tokenProvider = new UserOAuthTokenProvider({
    region: params.region,
    clientId: params.clientId,
    initialTokens: params.tokens,
    onTokenRefreshed: (updated) => {
      try {
        window.sessionStorage.setItem(`${PKCE_TOKEN_PREFIX}:tokens`, JSON.stringify(updated));
      } catch {
        // Ignore sessionStorage persistence failure.
      }
    },
    fetch: params.fetch,
  });

  const http = new GenesysHttpClient({
    region: params.region,
    tokenProvider,
    fetch: params.fetch,
  });

  return {
    http,
    users: new UsersApi(http),
    analytics: new AnalyticsApi(http),
    presence: new PresenceApi(http),
  };
}

/**
 * Build an ISO-8601 date interval (`YYYY-MM-DDT00:00:00.000Z/YYYY-MM-DDT23:59:59.999Z`)
 * covering the inclusive start and end calendar dates in local time.
 */
export function buildIsoInterval(startDate: string, endDate: string): string {
  const start = new Date(`${startDate}T00:00:00`);
  const end = new Date(`${endDate}T23:59:59.999`);
  return `${start.toISOString()}/${end.toISOString()}`;
}

/**
 * Query conversation aggregates (`POST /api/v2/analytics/conversations/aggregates/query`)
 * and compute the 6 requested voice & chat KPI counts.
 */
export async function fetchConversationSummary(
  analytics: AnalyticsApi,
  interval: string,
): Promise<ConversationMetricsSummary> {
  const response = await analytics.postAnalyticsConversationsAggregatesQuery({
    body: {
      interval,
      groupBy: ["mediaType", "direction"],
      metrics: ["nOffered", "nConnected", "nOutbound", "tAnswered", "tAbandon"],
    },
  });

  let chatInteractions = 0;
  let abandonedVoiceCalls = 0;
  let answeredVoiceCalls = 0;
  let inboundVoiceInteractions = 0;
  let outboundVoiceInteractions = 0;
  let unattributedVoiceCalls = 0;

  for (const bucket of response.results ?? []) {
    const group = bucket.group ?? {};
    const mediaType = (group.mediaType ?? "").toLowerCase();
    const direction = (group.direction ?? "").toLowerCase();

    let offered = 0;
    let connected = 0;
    let outbound = 0;
    let answered = 0;
    let abandoned = 0;

    for (const datum of bucket.data ?? []) {
      for (const m of datum.metrics ?? []) {
        const count = m.stats?.count ?? 0;
        switch (m.metric) {
          case "nOffered":
            offered += count;
            break;
          case "nConnected":
            connected += count;
            break;
          case "nOutbound":
            outbound += count;
            break;
          case "tAnswered":
            answered += count;
            break;
          case "tAbandon":
            abandoned += count;
            break;
          default:
            break;
        }
      }
    }

    if (mediaType === "chat") {
      chatInteractions += offered > 0 ? offered : connected;
    } else if (mediaType === "voice") {
      abandonedVoiceCalls += abandoned;
      answeredVoiceCalls += answered;

      if (direction === "inbound") {
        inboundVoiceInteractions += offered > 0 ? offered : connected;
      } else if (direction === "outbound") {
        outboundVoiceInteractions += outbound > 0 ? outbound : connected;
      } else {
        unattributedVoiceCalls += offered > 0 ? offered : connected;
      }
    }
  }

  const totalVoiceCalls = Math.max(
    inboundVoiceInteractions + outboundVoiceInteractions + unattributedVoiceCalls,
    answeredVoiceCalls + abandonedVoiceCalls,
  );

  return {
    chatInteractions,
    totalVoiceCalls,
    abandonedVoiceCalls,
    answeredVoiceCalls,
    inboundVoiceInteractions,
    outboundVoiceInteractions,
  };
}

/**
 * Load active Genesys Cloud users for the "Select Agent" dropdown via `GET /api/v2/users`.
 */
export async function fetchActiveAgents(usersApi: UsersApi): Promise<AgentOption[]> {
  const users = await collectAll(
    paginateByPageNumber<Schemas.User>(
      (pageNumber) =>
        usersApi.getUsers({
          query: {
            pageNumber,
            pageSize: 100,
            state: "active",
            sortOrder: "ascending",
          },
        }),
      { maxPages: 10 },
    ),
  );

  return users
    .filter((u): u is Schemas.User & { id: string } => Boolean(u.id))
    .map((u) => ({
      id: u.id,
      name: u.name || u.email || u.username || u.id,
      email: u.email || u.username || "",
      department: u.department,
    }))
    .sort((a, b) => a.name.localeCompare(b.name));
}

/**
 * Fetch organization presence definitions to resolve `organizationPresenceId` -> human label.
 */
export async function fetchPresenceLabels(presenceApi: PresenceApi): Promise<Record<string, string>> {
  const labels: Record<string, string> = {};
  try {
    const resp = await presenceApi.getPresenceDefinitions({
      query: { localeCode: "ALL" },
    });
    for (const def of resp.entities ?? []) {
      if (!def.id) continue;
      const langLabels = def.languageLabels ?? {};
      const label =
        langLabels.en_US ||
        langLabels.en ||
        Object.values(langLabels)[0] ||
        def.systemPresence;
      if (label) {
        labels[def.id] = label;
      }
    }
  } catch {
    // Gracefully fall back to systemPresence labels if the user lacks presence:readonly scope.
  }
  return labels;
}

export function formatSystemPresence(raw?: string): string {
  if (!raw) return "Unknown";
  return raw
    .toLowerCase()
    .split("_")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

/**
 * Retrieve presence detail rows for a single agent over the selected date interval via
 * `POST /api/v2/analytics/users/details/query`.
 */
export async function fetchAgentPresenceDetails(
  analytics: AnalyticsApi,
  agentId: string,
  interval: string,
  presenceLabels: Record<string, string>,
): Promise<PresenceDetailRow[]> {
  const response = await analytics.postAnalyticsUsersDetailsQuery({
    body: {
      interval,
      order: "desc",
      paging: {
        pageSize: 100,
        pageNumber: 1,
      },
      userFilters: [
        {
          type: "or",
          predicates: [
            {
              type: "dimension",
              dimension: "userId",
              operator: "matches",
              value: agentId,
            },
          ],
        },
      ],
    },
  });

  const rows: PresenceDetailRow[] = [];
  const nowMs = Date.now();

  for (const detail of response.userDetails ?? []) {
    const records = detail.primaryPresence ?? [];
    records.forEach((rec, index) => {
      if (!rec.startTime) return;
      const startMs = Date.parse(rec.startTime);
      const isOngoing = !rec.endTime;
      const endMs = rec.endTime ? Date.parse(rec.endTime) : nowMs;
      const durationMs =
        Number.isFinite(startMs) && Number.isFinite(endMs) ? Math.max(0, endMs - startMs) : 0;

      const sysRaw = rec.systemPresence ?? "OFFLINE";
      const orgLabel =
        (rec.organizationPresenceId && presenceLabels[rec.organizationPresenceId]) ||
        formatSystemPresence(sysRaw);

      rows.push({
        id: `${detail.userId ?? agentId}-${rec.startTime}-${index}`,
        systemPresence: sysRaw,
        organizationPresenceLabel: orgLabel,
        organizationPresenceId: rec.organizationPresenceId,
        startTime: rec.startTime,
        endTime: rec.endTime,
        durationMs,
        isOngoing,
      });
    });
  }

  return rows.sort((a, b) => Date.parse(b.startTime) - Date.parse(a.startTime));
}
