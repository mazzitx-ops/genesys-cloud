/**
 * Minimal Node/TypeScript web app demonstrating Genesys Cloud OAuth 2.0
 * Authorization Code + PKCE login and typed API calls via GenesysCloudClient.
 *
 * Run:
 *   cp .env.example .env   # fill in your Genesys Cloud OAuth client credentials
 *   node --env-file=.env dist/examples/web-app-oauth/server.js
 */

import http from "node:http";
import { randomBytes } from "node:crypto";
import {
  GenesysCloudClient,
  UserOAuthTokenProvider,
  buildAuthorizationUrl,
  collectAll,
  exchangeAuthorizationCode,
  generatePkcePair,
  generateState,
  getRequiredScopesForDomains,
  paginateByPageNumber,
  type OAuthTokenSet,
} from "../../src/index.js";

interface PendingAuth {
  state: string;
  codeVerifier: string;
  createdAt: number;
}

interface UserSession {
  id: string;
  tokens: OAuthTokenSet;
}

const REGION = process.env.GENESYS_REGION ?? "us-east-1";
const CLIENT_ID = process.env.GENESYS_CLIENT_ID ?? "";
const CLIENT_SECRET = process.env.GENESYS_CLIENT_SECRET || undefined;
const REDIRECT_URI = process.env.GENESYS_REDIRECT_URI ?? "http://localhost:3000/callback";
const PORT = Number(process.env.PORT ?? 3000);
const SCOPES = process.env.GENESYS_SCOPES
  ? process.env.GENESYS_SCOPES.split(/[\s,]+/).filter(Boolean)
  : getRequiredScopesForDomains(["users", "routing", "organization"], { readonlyOnly: true });

// In production, back these with Redis, Postgres, or encrypted session cookies.
const pendingLogins = new Map<string, PendingAuth>();
const sessions = new Map<string, UserSession>();

const SESSION_COOKIE = "gc_sid";
const PENDING_COOKIE = "gc_oauth_pending";

function parseCookies(req: http.IncomingMessage): Record<string, string> {
  const raw = req.headers.cookie ?? "";
  const result: Record<string, string> = {};
  for (const part of raw.split(";")) {
    const idx = part.indexOf("=");
    if (idx === -1) continue;
    const key = part.slice(0, idx).trim();
    const val = part.slice(idx + 1).trim();
    if (key) {
      result[key] = decodeURIComponent(val);
    }
  }
  return result;
}

function cookieHeader(name: string, value: string, maxAgeSeconds: number): string {
  const secure = REDIRECT_URI.startsWith("https://") ? "; Secure" : "";
  return `${name}=${encodeURIComponent(value)}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${maxAgeSeconds}${secure}`;
}

function sendJson(res: http.ServerResponse, status: number, body: unknown): void {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  res.end(JSON.stringify(body, null, 2));
}

function sendHtml(res: http.ServerResponse, status: number, html: string): void {
  res.writeHead(status, { "Content-Type": "text/html; charset=utf-8" });
  res.end(html);
}

function escapeHtml(text: string): string {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function createClientForSession(session: UserSession): GenesysCloudClient {
  const tokenProvider = new UserOAuthTokenProvider({
    region: REGION,
    clientId: CLIENT_ID,
    clientSecret: CLIENT_SECRET,
    initialTokens: session.tokens,
    onTokenRefreshed: (updated) => {
      session.tokens = updated;
    },
  });

  return new GenesysCloudClient({
    region: REGION,
    tokenProvider,
  });
}

function getSession(req: http.IncomingMessage): UserSession | undefined {
  const sid = parseCookies(req)[SESSION_COOKIE];
  return sid ? sessions.get(sid) : undefined;
}

async function handleRequest(req: http.IncomingMessage, res: http.ServerResponse): Promise<void> {
  const url = new URL(req.url ?? "/", `http://${req.headers.host ?? `localhost:${PORT}`}`);

  if (req.method === "GET" && url.pathname === "/") {
    const session = getSession(req);
    if (!session) {
      sendHtml(
        res,
        200,
        `<!doctype html>
<html>
  <body style="font-family: system-ui, sans-serif; max-width: 640px; margin: 4rem auto;">
    <h1>Genesys Cloud OAuth Web App</h1>
    <p>Region: <code>${escapeHtml(REGION)}</code></p>
    <p>Requested scopes: <code>${escapeHtml(SCOPES.join(" "))}</code></p>
    <p><a href="/login">Sign in with Genesys Cloud</a></p>
  </body>
</html>`,
      );
      return;
    }

    const client = createClientForSession(session);
    const me = await client.users.getUsersMe();
    sendHtml(
      res,
      200,
      `<!doctype html>
<html>
  <body style="font-family: system-ui, sans-serif; max-width: 640px; margin: 4rem auto;">
    <h1>Signed in as ${escapeHtml(me.name ?? me.email ?? me.id ?? "Genesys User")}</h1>
    <ul>
      <li><a href="/api/me">GET /api/me</a> (Users API)</li>
      <li><a href="/api/queues">GET /api/queues</a> (Routing API with auto-pagination)</li>
      <li><a href="/logout">Sign out</a></li>
    </ul>
  </body>
</html>`,
    );
    return;
  }

  if (req.method === "GET" && url.pathname === "/login") {
    if (!CLIENT_ID) {
      sendJson(res, 500, { error: "GENESYS_CLIENT_ID is not configured." });
      return;
    }

    const pendingId = randomBytes(16).toString("hex");
    const state = generateState();
    const pkce = generatePkcePair();
    pendingLogins.set(pendingId, {
      state,
      codeVerifier: pkce.codeVerifier,
      createdAt: Date.now(),
    });

    const authorizeUrl = buildAuthorizationUrl({
      region: REGION,
      clientId: CLIENT_ID,
      redirectUri: REDIRECT_URI,
      state,
      codeChallenge: pkce.codeChallenge,
      scopes: SCOPES,
    });

    res.writeHead(302, {
      Location: authorizeUrl,
      "Set-Cookie": cookieHeader(PENDING_COOKIE, pendingId, 600),
    });
    res.end();
    return;
  }

  if (req.method === "GET" && url.pathname === "/callback") {
    const error = url.searchParams.get("error");
    if (error) {
      sendJson(res, 400, {
        error,
        description: url.searchParams.get("error_description"),
      });
      return;
    }

    const code = url.searchParams.get("code");
    const returnedState = url.searchParams.get("state");
    const pendingId = parseCookies(req)[PENDING_COOKIE];
    const pending = pendingId ? pendingLogins.get(pendingId) : undefined;
    if (pendingId) {
      pendingLogins.delete(pendingId);
    }

    if (!code || !returnedState || !pending || pending.state !== returnedState) {
      sendJson(res, 400, { error: "Invalid or expired OAuth state/callback parameters." });
      return;
    }

    const tokens = await exchangeAuthorizationCode({
      region: REGION,
      clientId: CLIENT_ID,
      clientSecret: CLIENT_SECRET,
      code,
      redirectUri: REDIRECT_URI,
      codeVerifier: pending.codeVerifier,
    });

    const sid = randomBytes(24).toString("hex");
    sessions.set(sid, { id: sid, tokens });

    res.writeHead(302, {
      Location: "/",
      "Set-Cookie": [
        cookieHeader(PENDING_COOKIE, "", 0),
        cookieHeader(SESSION_COOKIE, sid, 86_400),
      ],
    });
    res.end();
    return;
  }

  if (req.method === "GET" && url.pathname === "/api/me") {
    const session = getSession(req);
    if (!session) {
      sendJson(res, 401, { error: "Not authenticated. Visit /login first." });
      return;
    }
    const client = createClientForSession(session);
    const me = await client.users.getUsersMe({
      query: { expand: ["presence", "routingStatus", "authorization"] },
    });
    sendJson(res, 200, me);
    return;
  }

  if (req.method === "GET" && url.pathname === "/api/queues") {
    const session = getSession(req);
    if (!session) {
      sendJson(res, 401, { error: "Not authenticated. Visit /login first." });
      return;
    }
    const client = createClientForSession(session);
    const queues = await collectAll(
      paginateByPageNumber(
        (pageNumber) =>
          client.routing.getRoutingQueues({
            query: { pageNumber, pageSize: 100 },
          }),
        { maxPages: 10 },
      ),
    );
    sendJson(res, 200, { count: queues.length, queues });
    return;
  }

  if (req.method === "GET" && url.pathname === "/logout") {
    const sid = parseCookies(req)[SESSION_COOKIE];
    if (sid) {
      sessions.delete(sid);
    }
    res.writeHead(302, {
      Location: "/",
      "Set-Cookie": cookieHeader(SESSION_COOKIE, "", 0),
    });
    res.end();
    return;
  }

  sendJson(res, 404, { error: "Not found" });
}

const server = http.createServer((req, res) => {
  handleRequest(req, res).catch((err: unknown) => {
    const message = err instanceof Error ? err.message : String(err);
    sendJson(res, 500, { error: message });
  });
});

server.listen(PORT, () => {
  console.log(`Genesys Cloud OAuth web app listening on http://localhost:${PORT}`);
});
