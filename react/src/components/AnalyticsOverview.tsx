import type { ConversationMetricsSummary } from "../lib/genesysService";

interface AnalyticsOverviewProps {
  metrics: ConversationMetricsSummary | null;
  loading: boolean;
  error: string | null;
  dateLabel: string;
}

const numberFmt = new Intl.NumberFormat("en-US");

function pct(part: number, total: number): string {
  if (total <= 0) return "0.0%";
  return `${((part / total) * 100).toFixed(1)}%`;
}

export function AnalyticsOverview({
  metrics,
  loading,
  error,
  dateLabel,
}: AnalyticsOverviewProps) {
  const voiceHandledTotal = metrics
    ? metrics.answeredVoiceCalls + metrics.abandonedVoiceCalls
    : 0;
  const voiceDirectionTotal = metrics
    ? metrics.inboundVoiceInteractions + metrics.outboundVoiceInteractions
    : 0;

  const answeredWidth =
    voiceHandledTotal > 0 && metrics
      ? (metrics.answeredVoiceCalls / voiceHandledTotal) * 100
      : 0;
  const abandonedWidth =
    voiceHandledTotal > 0 && metrics
      ? (metrics.abandonedVoiceCalls / voiceHandledTotal) * 100
      : 0;

  const inboundWidth =
    voiceDirectionTotal > 0 && metrics
      ? (metrics.inboundVoiceInteractions / voiceDirectionTotal) * 100
      : 0;
  const outboundWidth =
    voiceDirectionTotal > 0 && metrics
      ? (metrics.outboundVoiceInteractions / voiceDirectionTotal) * 100
      : 0;

  const cards = [
    {
      id: "kpi-chat-interactions",
      label: "Chat Interactions",
      tag: "Chat",
      value: metrics?.chatInteractions ?? 0,
      toneClass: "kpi-value--chat",
      footnote: "Total chat media interactions in interval",
    },
    {
      id: "kpi-total-voice-calls",
      label: "Total Voice Calls",
      tag: "Voice",
      value: metrics?.totalVoiceCalls ?? 0,
      toneClass: "",
      footnote: "All inbound & outbound voice interactions",
    },
    {
      id: "kpi-answered-voice-calls",
      label: "Answered Voice Calls",
      tag: "Voice",
      value: metrics?.answeredVoiceCalls ?? 0,
      toneClass: "kpi-value--answered",
      footnote:
        metrics && voiceHandledTotal > 0
          ? `${pct(metrics.answeredVoiceCalls, voiceHandledTotal)} answer rate`
          : "Connected & answered calls",
    },
    {
      id: "kpi-abandoned-voice-calls",
      label: "Abandoned Voice Calls",
      tag: "Voice",
      value: metrics?.abandonedVoiceCalls ?? 0,
      toneClass: "kpi-value--abandoned",
      footnote:
        metrics && voiceHandledTotal > 0
          ? `${pct(metrics.abandonedVoiceCalls, voiceHandledTotal)} abandon rate`
          : "Caller disconnected before answer",
    },
    {
      id: "kpi-inbound-voice",
      label: "Inbound Voice Interactions",
      tag: "Direction",
      value: metrics?.inboundVoiceInteractions ?? 0,
      toneClass: "kpi-value--inbound",
      footnote:
        metrics && voiceDirectionTotal > 0
          ? `${pct(metrics.inboundVoiceInteractions, voiceDirectionTotal)} of voice volume`
          : "Customer-initiated voice calls",
    },
    {
      id: "kpi-outbound-voice",
      label: "Outbound Voice Interactions",
      tag: "Direction",
      value: metrics?.outboundVoiceInteractions ?? 0,
      toneClass: "kpi-value--outbound",
      footnote:
        metrics && voiceDirectionTotal > 0
          ? `${pct(metrics.outboundVoiceInteractions, voiceDirectionTotal)} of voice volume`
          : "Agent or campaign outbound calls",
    },
  ];

  return (
    <section aria-labelledby="analytics-heading">
      <div className="section-header">
        <div>
          <h2 id="analytics-heading" className="section-title">
            Conversation Analytics
          </h2>
          <p className="section-subtitle">
            Voice &amp; chat aggregate metrics for {dateLabel}
          </p>
        </div>
      </div>

      {error && (
        <div className="alert alert-error" role="alert" style={{ marginBottom: 14 }}>
          <span>Failed to load conversation analytics: {error}</span>
        </div>
      )}

      <div className="kpi-grid">
        {cards.map((card) => (
          <article key={card.id} id={card.id} className="kpi-card">
            <div className="kpi-top">
              <span className="kpi-label">{card.label}</span>
              <span className="kpi-tag">{card.tag}</span>
            </div>
            {loading && !metrics ? (
              <div className="skeleton-line" aria-label="Loading metric" />
            ) : (
              <div className={`kpi-value ${card.toneClass}`}>
                {numberFmt.format(card.value)}
              </div>
            )}
            <div className="kpi-footnote">{card.footnote}</div>
          </article>
        ))}
      </div>

      {metrics && (
        <div className="breakdown-grid">
          <div className="breakdown-card">
            <div className="breakdown-header">
              <span>Voice Outcome Split</span>
              <span className="mono">{numberFmt.format(voiceHandledTotal)} calls</span>
            </div>
            <div className="stacked-bar" role="img" aria-label="Answered vs abandoned voice calls">
              <div
                className="stacked-bar-seg"
                style={{ width: `${answeredWidth}%`, backgroundColor: "var(--tone-answered)" }}
              />
              <div
                className="stacked-bar-seg"
                style={{ width: `${abandonedWidth}%`, backgroundColor: "var(--tone-abandoned)" }}
              />
            </div>
            <div className="breakdown-legend">
              <span className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: "var(--tone-answered)" }} />
                Answered: <strong className="mono">{pct(metrics.answeredVoiceCalls, voiceHandledTotal)}</strong>
              </span>
              <span className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: "var(--tone-abandoned)" }} />
                Abandoned: <strong className="mono">{pct(metrics.abandonedVoiceCalls, voiceHandledTotal)}</strong>
              </span>
            </div>
          </div>

          <div className="breakdown-card">
            <div className="breakdown-header">
              <span>Voice Direction Split</span>
              <span className="mono">{numberFmt.format(voiceDirectionTotal)} calls</span>
            </div>
            <div className="stacked-bar" role="img" aria-label="Inbound vs outbound voice interactions">
              <div
                className="stacked-bar-seg"
                style={{ width: `${inboundWidth}%`, backgroundColor: "var(--tone-inbound)" }}
              />
              <div
                className="stacked-bar-seg"
                style={{ width: `${outboundWidth}%`, backgroundColor: "var(--tone-outbound)" }}
              />
            </div>
            <div className="breakdown-legend">
              <span className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: "var(--tone-inbound)" }} />
                Inbound: <strong className="mono">{pct(metrics.inboundVoiceInteractions, voiceDirectionTotal)}</strong>
              </span>
              <span className="legend-item">
                <span className="legend-dot" style={{ backgroundColor: "var(--tone-outbound)" }} />
                Outbound: <strong className="mono">{pct(metrics.outboundVoiceInteractions, voiceDirectionTotal)}</strong>
              </span>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
