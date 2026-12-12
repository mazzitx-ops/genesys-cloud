import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import type { OAuthTokenSet } from "@mazzitx-ops/genesys-cloud/core";
import type * as Schemas from "@mazzitx-ops/genesys-cloud/schemas";
import { AgentPresencePanel } from "./components/AgentPresencePanel";
import { AnalyticsOverview } from "./components/AnalyticsOverview";
import { LoginView } from "./components/LoginView";
import { demoGenesysFetch } from "./lib/demoTransport";
import {
  authenticateWithPKCE,
  buildIsoInterval,
  createGenesysServices,
  fetchActiveAgents,
  fetchAgentPresenceDetails,
  fetchConversationSummary,
  fetchPresenceLabels,
  getExistingPKCETokens,
  loadDefaultAuthConfig,
  signOutPKCE,
  type AgentOption,
  type ConversationMetricsSummary,
  type GenesysAuthConfig,
  type GenesysServiceBundle,
  type PresenceDetailRow,
} from "./lib/genesysService";

type PresetKey = "today" | "7d" | "30d" | "custom";

function formatLocalDateInput(date: Date): string {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

function getDateRangeForPreset(preset: Exclude<PresetKey, "custom">): {
  startDate: string;
  endDate: string;
} {
  const end = new Date();
  const start = new Date(end);
  if (preset === "7d") {
    start.setDate(end.getDate() - 6);
  } else if (preset === "30d") {
    start.setDate(end.getDate() - 29);
  }
  return {
    startDate: formatLocalDateInput(start),
    endDate: formatLocalDateInput(end),
  };
}

function getInitials(name?: string): string {
  if (!name) return "GC";
  const parts = name.trim().split(/\s+/).filter(Boolean);
  if (parts.length === 1) return parts[0]!.slice(0, 2).toUpperCase();
  return `${parts[0]![0] ?? ""}${parts[parts.length - 1]![0] ?? ""}`.toUpperCase();
}

function hasOAuthCallbackParams(): boolean {
  const params = new URLSearchParams(window.location.search);
  return params.has("code") || params.has("error");
}

export function App() {
  const [authConfig, setAuthConfig] = useState<GenesysAuthConfig>(() => loadDefaultAuthConfig());
  const [tokens, setTokens] = useState<OAuthTokenSet | null>(() => {
    if (hasOAuthCallbackParams()) return null;
    const stored = getExistingPKCETokens();
    return stored && Date.now() + 30_000 < stored.expiresAt ? stored : null;
  });
  const [isDemoMode, setIsDemoMode] = useState(false);
  const [isAuthenticating, setIsAuthenticating] = useState<boolean>(() => hasOAuthCallbackParams());
  const [authError, setAuthError] = useState<string | null>(null);

  const initialDates = useMemo(() => getDateRangeForPreset("7d"), []);
  const [preset, setPreset] = useState<PresetKey>("7d");
  const [startDate, setStartDate] = useState<string>(initialDates.startDate);
  const [endDate, setEndDate] = useState<string>(initialDates.endDate);
  const [refreshCounter, setRefreshCounter] = useState(0);

  const [currentUser, setCurrentUser] = useState<Schemas.UserMe | null>(null);
  const [agents, setAgents] = useState<AgentOption[]>([]);
  const [agentsLoading, setAgentsLoading] = useState(false);
  const [selectedAgentId, setSelectedAgentId] = useState<string>("");
  const [presenceLabels, setPresenceLabels] = useState<Record<string, string>>({});

  const [metrics, setMetrics] = useState<ConversationMetricsSummary | null>(null);
  const [analyticsLoading, setAnalyticsLoading] = useState(false);
  const [analyticsError, setAnalyticsError] = useState<string | null>(null);

  const [presenceRows, setPresenceRows] = useState<PresenceDetailRow[]>([]);
  const [presenceLoading, setPresenceLoading] = useState(false);
  const [presenceError, setPresenceError] = useState<string | null>(null);

  // Guard React StrictMode double-mount during OAuth ?code= callback exchange.
  const callbackHandledRef = useRef(false);

  // Complete OAuth PKCE callback on initial mount when ?code= or ?error= is present.
  useEffect(() => {
    if (callbackHandledRef.current || !hasOAuthCallbackParams()) return;
    callbackHandledRef.current = true;

    authenticateWithPKCE(authConfig)
      .then((exchanged) => {
        if (exchanged) {
          setTokens(exchanged);
          setIsDemoMode(false);
        }
      })
      .catch((err: unknown) => {
        setAuthError(err instanceof Error ? err.message : String(err));
      })
      .finally(() => {
        setIsAuthenticating(false);
      });
  }, [authConfig]);

  const handleLoginPKCE = useCallback(async (nextConfig: GenesysAuthConfig) => {
    setAuthConfig(nextConfig);
    setAuthError(null);
    setIsAuthenticating(true);
    try {
      const result = await authenticateWithPKCE(nextConfig);
      if (result) {
        setTokens(result);
        setIsDemoMode(false);
        setIsAuthenticating(false);
      }
    } catch (err: unknown) {
      setAuthError(err instanceof Error ? err.message : String(err));
      setIsAuthenticating(false);
    }
  }, []);

  const handleStartDemo = useCallback(() => {
    setAuthError(null);
    setIsDemoMode(true);
    setTokens({
      accessToken: "demo-pkce-token",
      tokenType: "bearer",
      expiresIn: 86_400,
      expiresAt: Date.now() + 86_400_000,
    });
  }, []);

  const handleSignOut = useCallback(() => {
    signOutPKCE();
    setTokens(null);
    setIsDemoMode(false);
    setCurrentUser(null);
    setAgents([]);
    setSelectedAgentId("");
    setMetrics(null);
    setPresenceRows([]);
    setAnalyticsError(null);
    setPresenceError(null);
  }, []);

  const services: GenesysServiceBundle | null = useMemo(() => {
    if (!tokens) return null;
    return createGenesysServices({
      region: authConfig.region,
      clientId: authConfig.clientId || "demo-client",
      tokens,
      fetch: isDemoMode ? demoGenesysFetch : undefined,
    });
  }, [tokens, authConfig.region, authConfig.clientId, isDemoMode]);

  const interval = useMemo(() => {
    const safeStart = startDate <= endDate ? startDate : endDate;
    const safeEnd = startDate <= endDate ? endDate : startDate;
    return buildIsoInterval(safeStart, safeEnd);
  }, [startDate, endDate]);

  const dateLabel = useMemo(() => {
    if (startDate === endDate) return startDate;
    return `${startDate} to ${endDate}`;
  }, [startDate, endDate]);

  // 1. Load signed-in user profile, active agent list, and presence definitions once authenticated.
  useEffect(() => {
    if (!services) return;
    let cancelled = false;

    const loadDirectory = async () => {
      await Promise.resolve();
      if (cancelled) return;
      setAgentsLoading(true);
      try {
        const [me, userList, labels] = await Promise.all([
          services.users.getUsersMe(),
          fetchActiveAgents(services.users),
          fetchPresenceLabels(services.presence),
        ]);
        if (cancelled) return;
        setCurrentUser(me);
        setAgents(userList);
        setPresenceLabels(labels);
        setSelectedAgentId((prev) => {
          if (prev && userList.some((u) => u.id === prev)) return prev;
          if (me.id && userList.some((u) => u.id === me.id)) return me.id;
          return userList[0]?.id ?? "";
        });
      } catch (err: unknown) {
        if (!cancelled) {
          setAnalyticsError(err instanceof Error ? err.message : String(err));
        }
      } finally {
        if (!cancelled) setAgentsLoading(false);
      }
    };

    void loadDirectory();
    return () => {
      cancelled = true;
    };
  }, [services]);

  // 2. Query conversation analytics over the selected date interval.
  useEffect(() => {
    if (!services) return;
    let cancelled = false;

    const loadAnalytics = async () => {
      await Promise.resolve();
      if (cancelled) return;
      setAnalyticsLoading(true);
      setAnalyticsError(null);
      try {
        const summary = await fetchConversationSummary(services.analytics, interval);
        if (!cancelled) setMetrics(summary);
      } catch (err: unknown) {
        if (!cancelled) {
          setAnalyticsError(err instanceof Error ? err.message : String(err));
        }
      } finally {
        if (!cancelled) setAnalyticsLoading(false);
      }
    };

    void loadAnalytics();
    return () => {
      cancelled = true;
    };
  }, [services, interval, refreshCounter]);

  // 3. Query presence detail rows for the selected agent over the exact same date interval.
  useEffect(() => {
    if (!services || !selectedAgentId) return;
    let cancelled = false;

    const loadPresence = async () => {
      await Promise.resolve();
      if (cancelled) return;
      setPresenceLoading(true);
      setPresenceError(null);
      try {
        const rows = await fetchAgentPresenceDetails(
          services.analytics,
          selectedAgentId,
          interval,
          presenceLabels,
        );
        if (!cancelled) setPresenceRows(rows);
      } catch (err: unknown) {
        if (!cancelled) {
          setPresenceError(err instanceof Error ? err.message : String(err));
        }
      } finally {
        if (!cancelled) setPresenceLoading(false);
      }
    };

    void loadPresence();
    return () => {
      cancelled = true;
    };
  }, [services, selectedAgentId, interval, presenceLabels, refreshCounter]);

  const applyPreset = (nextPreset: Exclude<PresetKey, "custom">) => {
    const range = getDateRangeForPreset(nextPreset);
    setPreset(nextPreset);
    setStartDate(range.startDate);
    setEndDate(range.endDate);
  };

  if (!tokens) {
    return (
      <LoginView
        initialConfig={authConfig}
        authError={authError}
        isAuthenticating={isAuthenticating}
        onLoginPKCE={handleLoginPKCE}
        onStartDemo={handleStartDemo}
      />
    );
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="topbar-inner">
          <div className="brand">
            <div className="brand-mark" aria-hidden="true">
              GC
            </div>
            <div>
              <h1 className="brand-title">Genesys Cloud Operations</h1>
              <p className="brand-subtitle">
                Conversation Analytics &amp; Agent Presence · {String(authConfig.region)}
              </p>
            </div>
          </div>

          <div className="header-user">
            <span className={`mode-chip ${isDemoMode ? "" : "mode-chip--live"}`}>
              {isDemoMode ? "Demo Mode" : "PKCE Live"}
            </span>

            <div id="signed-in-user" className="user-pill">
              <span className="user-avatar" aria-hidden="true">
                {getInitials(currentUser?.name)}
              </span>
              <div className="user-meta">
                <span id="header-user-name" className="user-name">
                  {currentUser?.name ?? "Loading user…"}
                </span>
                {currentUser?.email && <span className="user-email">{currentUser.email}</span>}
              </div>
            </div>

            <button
              id="btn-sign-out"
              type="button"
              className="btn btn-ghost btn-sm"
              onClick={handleSignOut}
            >
              {isDemoMode ? "Connect Live Org" : "Sign Out"}
            </button>
          </div>
        </div>
      </header>

      <main className="main-content">
        <section className="toolbar" aria-label="Date interval controls">
          <div className="toolbar-group">
            <div>
              <span className="field-label">Quick Range</span>
              <div className="preset-group" role="group" aria-label="Date range presets">
                {(
                  [
                    { key: "today", label: "Today" },
                    { key: "7d", label: "Last 7 Days" },
                    { key: "30d", label: "Last 30 Days" },
                  ] as const
                ).map((item) => (
                  <button
                    key={item.key}
                    id={`preset-${item.key}`}
                    type="button"
                    className={`preset-btn ${preset === item.key ? "preset-btn--active" : ""}`}
                    onClick={() => applyPreset(item.key)}
                  >
                    {item.label}
                  </button>
                ))}
              </div>
            </div>

            <div className="date-field">
              <label className="field-label" htmlFor="interval-start">
                Start Date
              </label>
              <input
                id="interval-start"
                type="date"
                className="input mono"
                value={startDate}
                max={endDate}
                onChange={(e) => {
                  setStartDate(e.target.value);
                  setPreset("custom");
                }}
              />
            </div>

            <div className="date-field">
              <label className="field-label" htmlFor="interval-end">
                End Date
              </label>
              <input
                id="interval-end"
                type="date"
                className="input mono"
                value={endDate}
                min={startDate}
                onChange={(e) => {
                  setEndDate(e.target.value);
                  setPreset("custom");
                }}
              />
            </div>
          </div>

          <div className="toolbar-group">
            <button
              id="btn-refresh"
              type="button"
              className="btn btn-secondary"
              onClick={() => setRefreshCounter((c) => c + 1)}
              disabled={analyticsLoading || presenceLoading}
            >
              {analyticsLoading || presenceLoading ? "Refreshing…" : "Refresh Data"}
            </button>
          </div>
        </section>

        <AnalyticsOverview
          metrics={metrics}
          loading={analyticsLoading}
          error={analyticsError}
          dateLabel={dateLabel}
        />

        <AgentPresencePanel
          agents={agents}
          agentsLoading={agentsLoading}
          selectedAgentId={selectedAgentId}
          onSelectAgent={setSelectedAgentId}
          presenceRows={presenceRows}
          presenceLoading={presenceLoading}
          error={presenceError}
          dateLabel={dateLabel}
        />
      </main>
    </div>
  );
}

export default App;
