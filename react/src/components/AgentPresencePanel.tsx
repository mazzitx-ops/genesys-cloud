import { useMemo } from "react";
import {
  formatSystemPresence,
  type AgentOption,
  type PresenceDetailRow,
} from "../lib/genesysService";

interface AgentPresencePanelProps {
  agents: AgentOption[];
  agentsLoading: boolean;
  selectedAgentId: string;
  onSelectAgent: (agentId: string) => void;
  presenceRows: PresenceDetailRow[];
  presenceLoading: boolean;
  error: string | null;
  dateLabel: string;
}

const PRESENCE_COLOR_MAP: Record<string, string> = {
  AVAILABLE: "var(--presence-available)",
  ON_QUEUE: "var(--presence-on-queue)",
  BUSY: "var(--presence-busy)",
  AWAY: "var(--presence-away)",
  BREAK: "var(--presence-break)",
  MEAL: "var(--presence-meal)",
  MEETING: "var(--presence-meeting)",
  TRAINING: "var(--presence-training)",
  IDLE: "var(--presence-idle)",
  OFFLINE: "var(--presence-offline)",
};

const dateTimeFmt = new Intl.DateTimeFormat("en-US", {
  month: "short",
  day: "2-digit",
  year: "numeric",
  hour: "2-digit",
  minute: "2-digit",
  second: "2-digit",
});

function formatDuration(ms: number): string {
  const totalSeconds = Math.max(0, Math.floor(ms / 1000));
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;

  if (hours > 0) {
    return `${hours}h ${String(minutes).padStart(2, "0")}m ${String(seconds).padStart(2, "0")}s`;
  }
  if (minutes > 0) {
    return `${minutes}m ${String(seconds).padStart(2, "0")}s`;
  }
  return `${seconds}s`;
}

function formatTimestamp(iso?: string): string {
  if (!iso) return "—";
  const parsed = Date.parse(iso);
  if (Number.isNaN(parsed)) return iso;
  return dateTimeFmt.format(new Date(parsed));
}

export function AgentPresencePanel({
  agents,
  agentsLoading,
  selectedAgentId,
  onSelectAgent,
  presenceRows,
  presenceLoading,
  error,
  dateLabel,
}: AgentPresencePanelProps) {
  const selectedAgent = agents.find((a) => a.id === selectedAgentId);

  const summaryByPresence = useMemo(() => {
    const totals = new Map<string, { label: string; sys: string; durationMs: number }>();
    for (const row of presenceRows) {
      const key = row.organizationPresenceLabel;
      const existing = totals.get(key);
      if (existing) {
        existing.durationMs += row.durationMs;
      } else {
        totals.set(key, {
          label: row.organizationPresenceLabel,
          sys: row.systemPresence,
          durationMs: row.durationMs,
        });
      }
    }
    return [...totals.values()].sort((a, b) => b.durationMs - a.durationMs);
  }, [presenceRows]);

  return (
    <section aria-labelledby="presence-heading">
      <div className="section-header">
        <div>
          <h2 id="presence-heading" className="section-title">
            Agent Presence Details
          </h2>
          <p className="section-subtitle">
            Primary presence intervals for the selected agent over {dateLabel}
          </p>
        </div>
      </div>

      <div className="panel">
        <div className="panel-toolbar">
          <div className="agent-selector-wrap">
            <label className="field-label" htmlFor="select-agent">
              Select Agent
            </label>
            <select
              id="select-agent"
              className="select"
              value={selectedAgentId}
              onChange={(e) => onSelectAgent(e.target.value)}
              disabled={agentsLoading || agents.length === 0}
            >
              {agentsLoading && <option value="">Loading active users…</option>}
              {!agentsLoading && agents.length === 0 && (
                <option value="">No active users found</option>
              )}
              {agents.map((agent) => (
                <option key={agent.id} value={agent.id}>
                  {agent.name}
                  {agent.email ? ` (${agent.email})` : ""}
                </option>
              ))}
            </select>
          </div>

          <div className="interval-caption">
            {selectedAgent && (
              <span>
                Showing <strong className="mono">{presenceRows.length}</strong>{" "}
                {presenceRows.length === 1 ? "presence row" : "presence rows"}
                {selectedAgent.department ? ` · ${selectedAgent.department}` : ""}
              </span>
            )}
          </div>
        </div>

        {error && (
          <div className="alert alert-error" role="alert" style={{ margin: 16 }}>
            <span>Failed to retrieve presence details: {error}</span>
          </div>
        )}

        {summaryByPresence.length > 0 && (
          <div className="presence-summary-strip" aria-label="Time spent by presence state">
            {summaryByPresence.map((item) => (
              <div key={item.label} className="presence-summary-chip">
                <span
                  className="status-dot"
                  style={{
                    backgroundColor:
                      PRESENCE_COLOR_MAP[item.sys.toUpperCase()] ?? "var(--presence-offline)",
                  }}
                />
                <span>{item.label}</span>
                <strong>{formatDuration(item.durationMs)}</strong>
              </div>
            ))}
          </div>
        )}

        {presenceLoading ? (
          <div className="empty-state">Loading presence detail rows…</div>
        ) : presenceRows.length === 0 ? (
          <div className="empty-state">
            {selectedAgentId
              ? "No primary presence records found for this agent in the selected date interval."
              : "Select an agent above to view presence detail rows."}
          </div>
        ) : (
          <div className="table-scroll">
            <table id="presence-details-table" className="data-table">
              <thead>
                <tr>
                  <th>Presence</th>
                  <th>System Status</th>
                  <th>Start Time</th>
                  <th>End Time</th>
                  <th>Duration</th>
                </tr>
              </thead>
              <tbody>
                {presenceRows.map((row) => {
                  const dotColor =
                    PRESENCE_COLOR_MAP[row.systemPresence.toUpperCase()] ??
                    "var(--presence-offline)";
                  return (
                    <tr key={row.id}>
                      <td>
                        <span className="presence-badge">
                          <span className="status-dot" style={{ backgroundColor: dotColor }} />
                          {row.organizationPresenceLabel}
                        </span>
                      </td>
                      <td>{formatSystemPresence(row.systemPresence)}</td>
                      <td className="mono">{formatTimestamp(row.startTime)}</td>
                      <td className="mono">
                        {row.isOngoing ? (
                          <span className="ongoing-tag">Active now</span>
                        ) : (
                          formatTimestamp(row.endTime)
                        )}
                      </td>
                      <td className="mono">{formatDuration(row.durationMs)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </section>
  );
}
