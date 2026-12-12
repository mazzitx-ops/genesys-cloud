import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { describe, it } from "node:test";
import {
  ClientCredentialsTokenProvider,
  DOMAIN_ACCESS_MANIFEST,
  GenesysApiError,
  GenesysCloudClient,
  GenesysHttpClient,
  StaticTokenProvider,
  UserOAuthTokenProvider,
  buildAuthorizationUrl,
  clearPKCESession,
  collectAll,
  downloadSignedUrl,
  exchangeAuthorizationCode,
  generatePkcePair,
  generateState,
  getRequiredPermissionsForDomains,
  getRequiredScopesForDomains,
  getStoredPKCETokens,
  isFailedJobState,
  isTerminalJobState,
  loginPKCEGrant,
  paginateByAfter,
  paginateByCursor,
  paginateByNextUri,
  paginateByPageNumber,
  pollJob,
  resolveGenesysRegion,
  type OAuthTokenSet,
} from "../src/index.js";

function jsonResponse(
  body: unknown,
  init: { status?: number; headers?: Record<string, string> } = {},
): Response {
  const status = init.status ?? 200;
  return new Response(body === undefined ? null : JSON.stringify(body), {
    status,
    headers: {
      "content-type": "application/json",
      ...(init.headers ?? {}),
    },
  });
}

describe("regions", () => {
  it("resolves region keys, bare domains, and full URLs", () => {
    const usEast = resolveGenesysRegion("us-east-1");
    assert.equal(usEast.apiBaseUrl, "https://api.mypurecloud.com");
    assert.equal(usEast.loginBaseUrl, "https://login.mypurecloud.com");

    const usWest = resolveGenesysRegion("usw2.pure.cloud");
    assert.equal(usWest.key, "us-west-2");
    assert.equal(usWest.apiBaseUrl, "https://api.usw2.pure.cloud");

    const euWest = resolveGenesysRegion("https://api.mypurecloud.ie/");
    assert.equal(euWest.key, "eu-west-1");
    assert.equal(euWest.loginBaseUrl, "https://login.mypurecloud.ie");
  });
});

describe("oauth", () => {
  it("generates valid RFC 7636 S256 PKCE pairs and authorization URLs", () => {
    const pkce = generatePkcePair();
    const expectedChallenge = createHash("sha256")
      .update(pkce.codeVerifier)
      .digest("base64")
      .replace(/\+/g, "-")
      .replace(/\//g, "_")
      .replace(/=+$/g, "");
    assert.equal(pkce.codeChallenge, expectedChallenge);
    assert.equal(pkce.codeChallengeMethod, "S256");

    const state = generateState();
    assert.ok(state.length >= 24);

    const authUrl = new URL(
      buildAuthorizationUrl({
        region: "us-west-2",
        clientId: "cid-123",
        redirectUri: "https://app.example.com/callback",
        state,
        codeChallenge: pkce.codeChallenge,
        scopes: ["users:readonly", "routing:readonly"],
        org: "acme",
      }),
    );

    assert.equal(authUrl.origin, "https://login.usw2.pure.cloud");
    assert.equal(authUrl.pathname, "/oauth/authorize");
    assert.equal(authUrl.searchParams.get("response_type"), "code");
    assert.equal(authUrl.searchParams.get("client_id"), "cid-123");
    assert.equal(authUrl.searchParams.get("code_challenge"), pkce.codeChallenge);
    assert.equal(authUrl.searchParams.get("code_challenge_method"), "S256");
    assert.equal(authUrl.searchParams.get("scope"), "users:readonly routing:readonly");
    assert.equal(authUrl.searchParams.get("org"), "acme");
  });

  it("exchanges authorization code with Basic auth and PKCE verifier", async () => {
    let seenAuth = "";
    let seenBody = "";
    const mockFetch: typeof globalThis.fetch = async (input, init) => {
      assert.equal(String(input), "https://login.mypurecloud.com/oauth/token");
      seenAuth = (init?.headers as Record<string, string>).Authorization ?? "";
      seenBody = String(init?.body ?? "");
      return jsonResponse({
        access_token: "tok-1",
        token_type: "bearer",
        expires_in: 3600,
        refresh_token: "ref-1",
        scope: "users:readonly",
      });
    };

    const tokens = await exchangeAuthorizationCode({
      region: "us-east-1",
      clientId: "my-client",
      clientSecret: "my-secret",
      code: "auth-code-xyz",
      redirectUri: "http://localhost:3000/callback",
      codeVerifier: "verifier-abc",
      fetch: mockFetch,
    });

    assert.equal(tokens.accessToken, "tok-1");
    assert.equal(tokens.refreshToken, "ref-1");
    assert.equal(
      seenAuth,
      `Basic ${Buffer.from("my-client:my-secret").toString("base64")}`,
    );
    const params = new URLSearchParams(seenBody);
    assert.equal(params.get("grant_type"), "authorization_code");
    assert.equal(params.get("code"), "auth-code-xyz");
    assert.equal(params.get("code_verifier"), "verifier-abc");
  });

  it("deduplicates concurrent user token refreshes and persists refreshed tokens", async () => {
    let fetchCalls = 0;
    const refreshedSnapshots: OAuthTokenSet[] = [];
    const mockFetch: typeof globalThis.fetch = async () => {
      fetchCalls += 1;
      await new Promise((r) => setTimeout(r, 15));
      return jsonResponse({
        access_token: `fresh-token-${fetchCalls}`,
        token_type: "bearer",
        expires_in: 3600,
      });
    };

    const provider = new UserOAuthTokenProvider({
      region: "us-east-1",
      clientId: "cid",
      clientSecret: "sec",
      initialTokens: {
        accessToken: "expired-token",
        tokenType: "bearer",
        expiresIn: 0,
        expiresAt: Date.now() - 1000,
        refreshToken: "keep-refresh-token",
      },
      onTokenRefreshed: (tokens) => {
        refreshedSnapshots.push(tokens);
      },
      fetch: mockFetch,
    });

    const [t1, t2, t3] = await Promise.all([
      provider.getAccessToken(),
      provider.getAccessToken(),
      provider.getAccessToken(),
    ]);

    assert.equal(fetchCalls, 1);
    assert.equal(t1, "fresh-token-1");
    assert.equal(t2, "fresh-token-1");
    assert.equal(t3, "fresh-token-1");
    assert.equal(refreshedSnapshots.length, 1);
    assert.equal(refreshedSnapshots[0]?.refreshToken, "keep-refresh-token");
  });

  it("caches and invalidates ClientCredentialsTokenProvider tokens", async () => {
    let calls = 0;
    const provider = new ClientCredentialsTokenProvider({
      region: "eu-west-1",
      clientId: "cid",
      clientSecret: "sec",
      fetch: async () => {
        calls += 1;
        return jsonResponse({ access_token: `cc-${calls}`, expires_in: 3600 });
      },
    });

    assert.equal(await provider.getAccessToken(), "cc-1");
    assert.equal(await provider.getAccessToken(), "cc-1");
    assert.equal(calls, 1);

    provider.invalidate();
    assert.equal(await provider.getAccessToken(), "cc-2");
    assert.equal(calls, 2);
  });

  it("completes browser loginPKCEGrant redirect, callback exchange, and session caching", async () => {
    const store = new Map<string, string>();
    const memoryStorage = {
      getItem: (k: string) => store.get(k) ?? null,
      setItem: (k: string, v: string) => {
        store.set(k, v);
      },
      removeItem: (k: string) => {
        store.delete(k);
      },
    };

    let redirectedTo = "";
    const first = await loginPKCEGrant({
      region: "us-east-1",
      clientId: "spa-client-id",
      redirectUri: "http://localhost:5173/",
      scopes: ["users:readonly", "analytics:readonly"],
      storage: memoryStorage,
      currentUrl: "http://localhost:5173/",
      redirect: (url) => {
        redirectedTo = url;
      },
    });

    assert.equal(first, null);
    const redirectUrl = new URL(redirectedTo);
    assert.equal(redirectUrl.origin, "https://login.mypurecloud.com");
    assert.equal(redirectUrl.searchParams.get("client_id"), "spa-client-id");
    assert.equal(redirectUrl.searchParams.get("code_challenge_method"), "S256");
    const state = redirectUrl.searchParams.get("state")!;
    assert.ok(state.length >= 24);

    let cleanedUrl = "";
    let exchangedBody = "";
    const tokens = await loginPKCEGrant({
      region: "us-east-1",
      clientId: "spa-client-id",
      redirectUri: "http://localhost:5173/",
      storage: memoryStorage,
      currentUrl: `http://localhost:5173/?code=pkce-code-123&state=${encodeURIComponent(state)}`,
      replaceUrl: (url) => {
        cleanedUrl = url;
      },
      fetch: async (_input, init) => {
        exchangedBody = String(init?.body ?? "");
        return jsonResponse({
          access_token: "spa-access-tok",
          token_type: "bearer",
          expires_in: 3600,
        });
      },
    });

    assert.equal(tokens?.accessToken, "spa-access-tok");
    assert.equal(cleanedUrl, "http://localhost:5173/");
    const form = new URLSearchParams(exchangedBody);
    assert.equal(form.get("client_id"), "spa-client-id");
    assert.equal(form.get("code"), "pkce-code-123");
    assert.ok((form.get("code_verifier") ?? "").length >= 32);

    // Subsequent call returns cached session without redirecting.
    const cached = await loginPKCEGrant({
      region: "us-east-1",
      clientId: "spa-client-id",
      redirectUri: "http://localhost:5173/",
      storage: memoryStorage,
      currentUrl: "http://localhost:5173/",
    });
    assert.equal(cached?.accessToken, "spa-access-tok");
    assert.equal(getStoredPKCETokens({ storage: memoryStorage })?.accessToken, "spa-access-tok");

    clearPKCESession({ storage: memoryStorage });
    assert.equal(getStoredPKCETokens({ storage: memoryStorage }), null);
  });
});

describe("GenesysHttpClient & generated domains", () => {
  it("retries 429 honoring Retry-After and surfaces correlationId on failures", async () => {
    let attempts = 0;
    const http = new GenesysHttpClient({
      region: "us-east-1",
      tokenProvider: new StaticTokenProvider("tok-abc"),
      baseRetryDelayMs: 5,
      fetch: async () => {
        attempts += 1;
        if (attempts === 1) {
          return jsonResponse(
            { message: "Rate limit exceeded", code: "too.many.requests" },
            { status: 429, headers: { "retry-after": "0.01", "inin-correlation-id": "corr-429" } },
          );
        }
        return jsonResponse({ id: "u-1", name: "Ada Lovelace" });
      },
    });

    const client = new GenesysCloudClient(http);
    const me = await client.users.getUsersMe();
    assert.equal(attempts, 2);
    assert.equal(me.id, "u-1");
    assert.equal(me.name, "Ada Lovelace");
    // Lazy getter caches domain instance.
    assert.strictEqual(client.users, client.users);

    const failingHttp = new GenesysHttpClient({
      region: "us-east-1",
      tokenProvider: new StaticTokenProvider("tok-abc"),
      maxRetries: 0,
      fetch: async () =>
        jsonResponse(
          { message: "Not authorized", code: "forbidden", contextId: "ctx-99" },
          { status: 403, headers: { "inin-correlation-id": "corr-403" } },
        ),
    });

    await assert.rejects(
      () => new GenesysCloudClient(failingHttp).users.getUsersMe(),
      (err: unknown) => {
        assert.ok(err instanceof GenesysApiError);
        assert.equal(err.status, 403);
        assert.equal(err.code, "forbidden");
        assert.equal(err.correlationId, "corr-403");
        assert.equal(err.contextId, "ctx-99");
        return true;
      },
    );
  });

  it("serializes path params, multi query params, and SCIM content types accurately", async () => {
    const requests: Array<{ url: string; method: string; headers: Record<string, string> }> = [];
    const http = new GenesysHttpClient({
      region: "us-east-1",
      tokenProvider: new StaticTokenProvider("tok-xyz"),
      fetch: async (input, init) => {
        requests.push({
          url: String(input),
          method: String(init?.method),
          headers: (init?.headers ?? {}) as Record<string, string>,
        });
        return jsonResponse({ id: "ok" });
      },
    });

    const client = new GenesysCloudClient(http);

    // Path param encoding + multi collectionFormat query parameter (`expand`)
    await client.users.getUser({
      userId: "user/with spaces",
      query: { expand: ["skills", "presence"] },
    });

    assert.equal(requests[0]?.method, "GET");
    assert.equal(
      requests[0]?.url,
      "https://api.mypurecloud.com/api/v2/users/user%2Fwith%20spaces?expand=skills&expand=presence",
    );
    assert.equal(requests[0]?.headers.Authorization, "Bearer tok-xyz");

    // SCIM endpoint preserves application/scim+json accept/content-type
    await client.scim.getScimUsers({
      query: { count: 10 },
    });
    assert.equal(requests[1]?.url, "https://api.mypurecloud.com/api/v2/scim/users?count=10");
    assert.equal(requests[1]?.headers.Accept, "application/scim+json");
  });

  it("retries once on 401 when TokenProvider supports invalidation", async () => {
    let tokenVersion = 0;
    let apiCalls = 0;
    const provider = {
      async getAccessToken() {
        return `token-v${tokenVersion}`;
      },
      invalidate() {
        tokenVersion += 1;
      },
    };

    const http = new GenesysHttpClient({
      region: "us-east-1",
      tokenProvider: provider,
      fetch: async (_input, init) => {
        apiCalls += 1;
        const auth = (init?.headers as Record<string, string>).Authorization;
        if (auth === "Bearer token-v0") {
          return jsonResponse({ message: "Expired" }, { status: 401 });
        }
        return jsonResponse({ ok: true });
      },
    });

    const result = await http.request<{ ok: boolean }>({ method: "GET", path: "/api/v2/users/me" });
    assert.equal(result.ok, true);
    assert.equal(apiCalls, 2);
    assert.equal(tokenVersion, 1);
  });
});

describe("pagination & async jobs", () => {
  it("paginates pageNumber, cursor, after, and nextUri endpoints", async () => {
    const byPage = await collectAll(
      paginateByPageNumber(async (pageNumber) => ({
        entities: [pageNumber * 10, pageNumber * 10 + 1],
        pageNumber,
        pageCount: 3,
      })),
    );
    assert.deepEqual(byPage, [10, 11, 20, 21, 30, 31]);

    const byCursor = await collectAll(
      paginateByCursor(async (cursor) => {
        if (!cursor) return { entities: ["a"], cursor: "c2" };
        if (cursor === "c2") return { entities: ["b"], cursor: "c3" };
        return { entities: ["c"] };
      }),
    );
    assert.deepEqual(byCursor, ["a", "b", "c"]);

    const byAfter = await collectAll(
      paginateByAfter(async (after) => {
        if (!after) return { entities: [1], after: "k1" };
        return { entities: [2] };
      }),
    );
    assert.deepEqual(byAfter, [1, 2]);

    const http = new GenesysHttpClient({
      region: "us-east-1",
      tokenProvider: new StaticTokenProvider("tok"),
      fetch: async (input) => {
        if (String(input).endsWith("pageNumber=2")) {
          return jsonResponse({ entities: ["second"] });
        }
        throw new Error(`Unexpected URL: ${input}`);
      },
    });
    const byNextUri = await collectAll(
      paginateByNextUri(http, {
        entities: ["first"],
        nextUri: "/api/v2/routing/queues?pageNumber=2",
      }),
    );
    assert.deepEqual(byNextUri, ["first", "second"]);
  });

  it("polls async jobs until terminal state and downloads signed URLs without Authorization", async () => {
    const states = ["PENDING", "PROCESSING", "FULFILLED"];
    let idx = 0;
    const job = await pollJob(
      async () => ({ id: "job-1", state: states[idx++] }),
      {
        isDone: isTerminalJobState,
        isFailed: isFailedJobState,
        intervalMs: 5,
      },
    );
    assert.equal(job.state, "FULFILLED");

    let sawAuthHeader = false;
    const resp = await downloadSignedUrl("https://s3.example.com/signed?sig=abc", {
      fetch: async (_input, init) => {
        const headers = new Headers(init?.headers);
        sawAuthHeader = headers.has("authorization");
        return new Response("csv,data\n1,2\n", { status: 200 });
      },
    });
    assert.equal(sawAuthHeader, false);
    assert.equal(await resp.text(), "csv,data\n1,2\n");
  });
});

describe("access manifest", () => {
  it("covers all 87 domains and computes least-privilege OAuth scopes & permissions", () => {
    assert.equal(Object.keys(DOMAIN_ACCESS_MANIFEST).length, 87);

    const readonlyScopes = getRequiredScopesForDomains(["users", "routing"], {
      readonlyOnly: true,
    });
    assert.ok(readonlyScopes.includes("users:readonly"));
    assert.ok(readonlyScopes.includes("routing:readonly"));
    assert.ok(readonlyScopes.every((s) => s.endsWith(":readonly")));

    const perms = getRequiredPermissionsForDomains(["users"]);
    assert.ok(perms.length > 0);
  });
});
