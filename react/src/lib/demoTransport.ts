/**
 * Realistic mock fetch transport injected into the REAL `@mazzitx-ops/genesys-cloud`
 * `GenesysHttpClient` when previewing the app in Demo Mode without live Genesys org credentials.
 */

const DEMO_USERS = [
  {
    id: "u-elena-vance",
    name: "Elena Vance",
    email: "elena.vance@acmecorp.example",
    title: "Contact Center Operations Lead",
    department: "Customer Support",
  },
  {
    id: "u-marcus-chen",
    name: "Marcus Chen",
    email: "marcus.chen@acmecorp.example",
    title: "Senior Voice Specialist",
    department: "Inbound Support",
  },
  {
    id: "u-priya-patel",
    name: "Priya Patel",
    email: "priya.patel@acmecorp.example",
    title: "Technical Support Agent",
    department: "Escalations",
  },
  {
    id: "u-david-kim",
    name: "David Kim",
    email: "david.kim@acmecorp.example",
    title: "Outbound Account Specialist",
    department: "Customer Success",
  },
  {
    id: "u-sofia-morales",
    name: "Sofia Morales",
    email: "sofia.morales@acmecorp.example",
    title: "Omnichannel Support Agent",
    department: "Digital & Chat",
  },
];

const DEMO_PRESENCE_DEFS = [
  { id: "p-on-queue", systemPresence: "ON_QUEUE", languageLabels: { en_US: "On Queue" } },
  { id: "p-available", systemPresence: "AVAILABLE", languageLabels: { en_US: "Available" } },
  { id: "p-busy", systemPresence: "BUSY", languageLabels: { en_US: "Busy — After Call Work" } },
  { id: "p-break", systemPresence: "BREAK", languageLabels: { en_US: "Short Break" } },
  { id: "p-meal", systemPresence: "MEAL", languageLabels: { en_US: "Lunch Break" } },
  { id: "p-meeting", systemPresence: "MEETING", languageLabels: { en_US: "Team Huddle" } },
  { id: "p-training", systemPresence: "TRAINING", languageLabels: { en_US: "Coaching & QA" } },
  { id: "p-offline", systemPresence: "OFFLINE", languageLabels: { en_US: "Offline" } },
];

function jsonOk(payload: unknown): Response {
  return new Response(JSON.stringify(payload), {
    status: 200,
    headers: {
      "content-type": "application/json",
      "inin-correlation-id": "demo-corr-0001",
    },
  });
}

function daysInInterval(interval: string): number {
  const [startStr, endStr] = interval.split("/");
  if (!startStr || !endStr) return 7;
  const diffMs = Math.max(86_400_000, Date.parse(endStr) - Date.parse(startStr));
  return Math.max(1, Math.min(90, Math.round(diffMs / 86_400_000)));
}

function buildPresenceTimeline(userId: string, interval: string) {
  const [startStr, endStr] = interval.split("/");
  const endMs = endStr ? Math.min(Date.now(), Date.parse(endStr)) : Date.now();
  const startMs = startStr ? Date.parse(startStr) : endMs - 86_400_000;
  const spanMs = Math.max(3_600_000, endMs - startMs);

  // Deterministic per-agent shift template so switching agents shows distinct schedules.
  const seed = DEMO_USERS.findIndex((u) => u.id === userId);
  const offset = seed >= 0 ? seed : 0;

  const templates: Array<{
    sys: string;
    orgId: string;
    minutes: number;
  }> = [
    { sys: "ON_QUEUE", orgId: "p-on-queue", minutes: 95 + offset * 11 },
    { sys: "BREAK", orgId: "p-break", minutes: 15 },
    { sys: "ON_QUEUE", orgId: "p-on-queue", minutes: 120 - offset * 6 },
    { sys: "BUSY", orgId: "p-busy", minutes: 24 + offset * 4 },
    { sys: "MEAL", orgId: "p-meal", minutes: 45 },
    { sys: "MEETING", orgId: "p-meeting", minutes: 30 + offset * 5 },
    { sys: "ON_QUEUE", orgId: "p-on-queue", minutes: 110 + offset * 8 },
    { sys: "TRAINING", orgId: "p-training", minutes: 35 },
    { sys: "AVAILABLE", orgId: "p-available", minutes: 28 + offset * 3 },
  ];

  const rows: Array<{
    startTime: string;
    endTime?: string;
    systemPresence: string;
    organizationPresenceId: string;
  }> = [];

  let cursorMs = endMs;
  const maxRows = spanMs > 2 * 86_400_000 ? templates.length : 6;

  for (let i = 0; i < maxRows; i += 1) {
    const step = templates[(i + offset) % templates.length]!;
    const durMs = step.minutes * 60_000;
    const segStart = Math.max(startMs, cursorMs - durMs);
    if (segStart >= cursorMs) break;

    rows.push({
      startTime: new Date(segStart).toISOString(),
      endTime: i === 0 && endMs >= Date.now() - 120_000 ? undefined : new Date(cursorMs).toISOString(),
      systemPresence: step.sys,
      organizationPresenceId: step.orgId,
    });
    cursorMs = segStart;
    if (cursorMs <= startMs) break;
  }

  return rows;
}

export const demoGenesysFetch: typeof globalThis.fetch = async (input, init) => {
  const url = new URL(String(input));
  const path = url.pathname;

  // Brief realistic network latency so loading transitions feel natural.
  await new Promise((r) => setTimeout(r, 120));

  if (path === "/api/v2/users/me") {
    return jsonOk(DEMO_USERS[0]);
  }

  if (path === "/api/v2/users") {
    return jsonOk({
      entities: DEMO_USERS,
      pageNumber: 1,
      pageSize: 100,
      pageCount: 1,
      total: DEMO_USERS.length,
    });
  }

  if (path === "/api/v2/presence/definitions") {
    return jsonOk({
      entities: DEMO_PRESENCE_DEFS,
      pageNumber: 1,
      pageSize: 100,
      pageCount: 1,
      total: DEMO_PRESENCE_DEFS.length,
    });
  }

  if (path === "/api/v2/analytics/conversations/aggregates/query") {
    const body = init?.body ? (JSON.parse(String(init.body)) as { interval?: string }) : {};
    const days = daysInInterval(body.interval ?? "");

    const inboundOffered = 164 * days;
    const inboundAnswered = Math.round(inboundOffered * 0.915);
    const inboundAbandoned = inboundOffered - inboundAnswered;
    const outboundCalls = 48 * days;
    const outboundAnswered = Math.round(outboundCalls * 0.82);
    const chatCount = 92 * days;

    return jsonOk({
      results: [
        {
          group: { mediaType: "voice", direction: "inbound" },
          data: [
            {
              interval: body.interval,
              metrics: [
                { metric: "nOffered", stats: { count: inboundOffered } },
                { metric: "nConnected", stats: { count: inboundAnswered } },
                { metric: "tAnswered", stats: { count: inboundAnswered } },
                { metric: "tAbandon", stats: { count: inboundAbandoned } },
              ],
            },
          ],
        },
        {
          group: { mediaType: "voice", direction: "outbound" },
          data: [
            {
              interval: body.interval,
              metrics: [
                { metric: "nOutbound", stats: { count: outboundCalls } },
                { metric: "nConnected", stats: { count: outboundAnswered } },
                { metric: "tAnswered", stats: { count: outboundAnswered } },
              ],
            },
          ],
        },
        {
          group: { mediaType: "chat", direction: "inbound" },
          data: [
            {
              interval: body.interval,
              metrics: [
                { metric: "nOffered", stats: { count: chatCount } },
                { metric: "nConnected", stats: { count: Math.round(chatCount * 0.95) } },
              ],
            },
          ],
        },
      ],
    });
  }

  if (path === "/api/v2/analytics/users/details/query") {
    const body = init?.body
      ? (JSON.parse(String(init.body)) as {
          interval?: string;
          userFilters?: Array<{ predicates?: Array<{ value?: string }> }>;
        })
      : {};
    const userId = body.userFilters?.[0]?.predicates?.[0]?.value ?? DEMO_USERS[0]!.id;
    const primaryPresence = buildPresenceTimeline(userId, body.interval ?? "");

    return jsonOk({
      totalHits: 1,
      userDetails: [
        {
          userId,
          primaryPresence,
        },
      ],
    });
  }

  return new Response(JSON.stringify({ message: `Unmocked demo path: ${path}` }), {
    status: 404,
    headers: { "content-type": "application/json" },
  });
};
