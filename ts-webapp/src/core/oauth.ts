/**
 * Isomorphic OAuth 2.0 authentication helpers and token providers for Genesys Cloud
 * browser SPAs (React/Vite) and Node.js backend services.
 *
 * Zero Node-specific imports (`node:crypto`, `Buffer`) — runs natively in browsers,
 * Edge runtimes, and Node 20+.
 *
 * Supports:
 * - Browser PKCE Grant (`loginPKCEGrant`) with sessionStorage state & token persistence
 * - Authorization Code + PKCE (server-side or public SPA clients)
 * - Refresh Token rotation with session persistence callbacks
 * - Client Credentials (for server-to-server background workers and automation scripts)
 * - Static/custom TokenProvider integration
 */

import { GenesysOAuthError } from "./errors.js";
import { resolveGenesysRegion, type GenesysRegionInput } from "./regions.js";

export interface OAuthTokenSet {
  accessToken: string;
  tokenType: string;
  expiresIn: number;
  /** Epoch milliseconds when this access token expires. */
  expiresAt: number;
  refreshToken?: string;
  scope?: string;
}

export interface TokenProvider {
  /** Return a valid Bearer access token (refreshing automatically when needed). */
  getAccessToken(): Promise<string>;
  /** Optional hook called by the HTTP client on 401 to force a token refresh on retry. */
  invalidate?(): void;
}

export interface PkcePair {
  codeVerifier: string;
  codeChallenge: string;
  codeChallengeMethod: "S256";
}

export interface BuildAuthorizationUrlOptions {
  region: GenesysRegionInput;
  clientId: string;
  redirectUri: string;
  state: string;
  /** Optional PKCE S256 code challenge from `generatePkcePair()`. */
  codeChallenge?: string;
  /** Requested OAuth scopes (e.g. ["users:readonly", "routing:readonly"]). */
  scopes?: readonly string[];
  /** Optional Genesys Cloud organization short name to pre-select on login. */
  org?: string;
  /** Optional SSO provider name (e.g. "okta", "adfs", "gsuite"). */
  provider?: string;
  /** Optional prompt parameter (e.g. "login"). */
  prompt?: string;
}

export interface ExchangeAuthorizationCodeOptions {
  region: GenesysRegionInput;
  clientId: string;
  /** Required for confidential server-side OAuth clients; omit for public PKCE-only clients. */
  clientSecret?: string;
  code: string;
  redirectUri: string;
  /** Required when PKCE was used in `buildAuthorizationUrl()`. */
  codeVerifier?: string;
  fetch?: typeof globalThis.fetch;
}

export interface RefreshAccessTokenOptions {
  region: GenesysRegionInput;
  clientId: string;
  clientSecret?: string;
  refreshToken: string;
  fetch?: typeof globalThis.fetch;
}

export interface LoginPKCEGrantOptions {
  region: GenesysRegionInput;
  clientId: string;
  redirectUri: string;
  /** Requested OAuth scopes. */
  scopes?: readonly string[];
  /** Optional Genesys Cloud organization short name. */
  org?: string;
  /** Optional SSO provider name. */
  provider?: string;
  /** Storage key prefix (default: "genesys_cloud_pkce"). */
  storageKeyPrefix?: string;
  /** Custom Storage implementation (defaults to window.sessionStorage). */
  storage?: Pick<Storage, "getItem" | "setItem" | "removeItem">;
  /** Optional current URL override (defaults to window.location.href). */
  currentUrl?: string;
  /** Optional redirect callback override (defaults to window.location.assign). */
  redirect?: (url: string) => void;
  /** Optional callback to strip OAuth params from the URL bar after callback exchange. */
  replaceUrl?: (cleanUrl: string) => void;
  /** Custom fetch implementation (defaults to globalThis.fetch). */
  fetch?: typeof globalThis.fetch;
}

export interface ClientCredentialsOptions {
  region: GenesysRegionInput;
  clientId: string;
  clientSecret: string;
  /** Seconds before expiry to proactively refresh (default: 60). */
  refreshBufferSeconds?: number;
  fetch?: typeof globalThis.fetch;
}

export interface UserOAuthTokenProviderOptions {
  region: GenesysRegionInput;
  clientId: string;
  clientSecret?: string;
  initialTokens: OAuthTokenSet;
  /** Seconds before expiry to proactively refresh when a refreshToken is available (default: 60). */
  refreshBufferSeconds?: number;
  /** Persist updated tokens back to your web app session store/cookie/database. */
  onTokenRefreshed?: (tokens: OAuthTokenSet) => void | Promise<void>;
  fetch?: typeof globalThis.fetch;
}

interface RawOAuthTokenResponse {
  access_token?: string;
  token_type?: string;
  expires_in?: number;
  refresh_token?: string;
  scope?: string;
  error?: string;
  error_description?: string;
}

interface StoredPkcePending {
  state: string;
  codeVerifier: string;
  redirectUri: string;
  region: string;
  clientId: string;
}

const DEFAULT_PKCE_STORAGE_PREFIX = "genesys_cloud_pkce";

// ---- Isomorphic binary / Base64 / SHA-256 helpers (works in browsers & Node 20+) ----

function bytesToBase64(bytes: Uint8Array): string {
  let binary = "";
  for (let i = 0; i < bytes.length; i += 1) {
    binary += String.fromCharCode(bytes[i]!);
  }
  return globalThis.btoa(binary);
}

function bytesToBase64Url(bytes: Uint8Array): string {
  return bytesToBase64(bytes).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
}

function utf8ToBase64(text: string): string {
  return bytesToBase64(new TextEncoder().encode(text));
}

function randomBytesIsomorphic(length: number): Uint8Array {
  const bytes = new Uint8Array(length);
  globalThis.crypto.getRandomValues(bytes);
  return bytes;
}

// Compact FIPS 180-4 SHA-256 implementation so `generatePkcePair()` remains synchronous
// in both browsers and Node without importing `node:crypto`.
const SHA256_K = new Uint32Array([
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
  0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
  0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
  0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
]);

function sha256Bytes(input: Uint8Array): Uint8Array {
  const bitLen = input.length * 8;
  const paddedLen = Math.ceil((input.length + 9) / 64) * 64;
  const padded = new Uint8Array(paddedLen);
  padded.set(input);
  padded[input.length] = 0x80;
  const view = new DataView(padded.buffer);
  view.setUint32(paddedLen - 8, Math.floor(bitLen / 0x100000000), false);
  view.setUint32(paddedLen - 4, bitLen >>> 0, false);

  let h0 = 0x6a09e667;
  let h1 = 0xbb67ae85;
  let h2 = 0x3c6ef372;
  let h3 = 0xa54ff53a;
  let h4 = 0x510e527f;
  let h5 = 0x9b05688c;
  let h6 = 0x1f83d9ab;
  let h7 = 0x5be0cd19;

  const w = new Uint32Array(64);
  const rotr = (x: number, n: number) => (x >>> n) | (x << (32 - n));

  for (let offset = 0; offset < paddedLen; offset += 64) {
    for (let i = 0; i < 16; i += 1) {
      w[i] = view.getUint32(offset + i * 4, false);
    }
    for (let i = 16; i < 64; i += 1) {
      const w15 = w[i - 15]!;
      const w2 = w[i - 2]!;
      const s0 = rotr(w15, 7) ^ rotr(w15, 18) ^ (w15 >>> 3);
      const s1 = rotr(w2, 17) ^ rotr(w2, 19) ^ (w2 >>> 10);
      w[i] = (w[i - 16]! + s0 + w[i - 7]! + s1) >>> 0;
    }

    let a = h0;
    let b = h1;
    let c = h2;
    let d = h3;
    let e = h4;
    let f = h5;
    let g = h6;
    let h = h7;

    for (let i = 0; i < 64; i += 1) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const temp1 = (h + S1 + ch + SHA256_K[i]! + w[i]!) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const temp2 = (S0 + maj) >>> 0;

      h = g;
      g = f;
      f = e;
      e = (d + temp1) >>> 0;
      d = c;
      c = b;
      b = a;
      a = (temp1 + temp2) >>> 0;
    }

    h0 = (h0 + a) >>> 0;
    h1 = (h1 + b) >>> 0;
    h2 = (h2 + c) >>> 0;
    h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0;
    h5 = (h5 + f) >>> 0;
    h6 = (h6 + g) >>> 0;
    h7 = (h7 + h) >>> 0;
  }

  const out = new Uint8Array(32);
  const outView = new DataView(out.buffer);
  outView.setUint32(0, h0, false);
  outView.setUint32(4, h1, false);
  outView.setUint32(8, h2, false);
  outView.setUint32(12, h3, false);
  outView.setUint32(16, h4, false);
  outView.setUint32(20, h5, false);
  outView.setUint32(24, h6, false);
  outView.setUint32(28, h7, false);
  return out;
}

/** Generate a cryptographically random OAuth `state` token for CSRF protection. */
export function generateState(byteLength = 24): string {
  return bytesToBase64Url(randomBytesIsomorphic(byteLength));
}

/** Generate a PKCE `codeVerifier` and S256 `codeChallenge` pair (RFC 7636). */
export function generatePkcePair(): PkcePair {
  const codeVerifier = bytesToBase64Url(randomBytesIsomorphic(32));
  const digest = sha256Bytes(new TextEncoder().encode(codeVerifier));
  const codeChallenge = bytesToBase64Url(digest);
  return {
    codeVerifier,
    codeChallenge,
    codeChallengeMethod: "S256",
  };
}

/**
 * Build the Genesys Cloud OAuth 2.0 authorization redirect URL for web app login.
 */
export function buildAuthorizationUrl(options: BuildAuthorizationUrlOptions): string {
  const { loginBaseUrl } = resolveGenesysRegion(options.region);
  const url = new URL("/oauth/authorize", loginBaseUrl);

  url.searchParams.set("response_type", "code");
  url.searchParams.set("client_id", options.clientId);
  url.searchParams.set("redirect_uri", options.redirectUri);
  url.searchParams.set("state", options.state);

  if (options.codeChallenge) {
    url.searchParams.set("code_challenge", options.codeChallenge);
    url.searchParams.set("code_challenge_method", "S256");
  }
  if (options.scopes && options.scopes.length > 0) {
    url.searchParams.set("scope", options.scopes.join(" "));
  }
  if (options.org) {
    url.searchParams.set("org", options.org);
  }
  if (options.provider) {
    url.searchParams.set("provider", options.provider);
  }
  if (options.prompt) {
    url.searchParams.set("prompt", options.prompt);
  }

  return url.toString();
}

async function requestTokenEndpoint(params: {
  region: GenesysRegionInput;
  body: URLSearchParams;
  basicAuth?: { clientId: string; clientSecret: string };
  fetchImpl?: typeof globalThis.fetch;
}): Promise<OAuthTokenSet> {
  const { loginBaseUrl } = resolveGenesysRegion(params.region);
  const tokenUrl = new URL("/oauth/token", loginBaseUrl).toString();
  const fetchFn = params.fetchImpl ?? globalThis.fetch;

  const headers: Record<string, string> = {
    "Content-Type": "application/x-www-form-urlencoded",
    Accept: "application/json",
  };

  if (params.basicAuth) {
    headers.Authorization = `Basic ${utf8ToBase64(
      `${params.basicAuth.clientId}:${params.basicAuth.clientSecret}`,
    )}`;
  }

  const response = await fetchFn(tokenUrl, {
    method: "POST",
    headers,
    body: params.body.toString(),
  });

  const correlationId = response.headers.get("inin-correlation-id") ?? undefined;
  const text = await response.text();
  let parsed: RawOAuthTokenResponse = {};
  if (text) {
    try {
      parsed = JSON.parse(text) as RawOAuthTokenResponse;
    } catch {
      // Leave parsed empty if non-JSON error body was returned.
    }
  }

  if (!response.ok || !parsed.access_token) {
    throw new GenesysOAuthError({
      status: response.status,
      oauthError: parsed.error,
      oauthErrorDescription: parsed.error_description,
      correlationId,
      message: !response.ok ? undefined : "OAuth token endpoint response did not include access_token.",
    });
  }

  const expiresIn = typeof parsed.expires_in === "number" ? parsed.expires_in : 3600;
  return {
    accessToken: parsed.access_token,
    tokenType: parsed.token_type ?? "bearer",
    expiresIn,
    expiresAt: Date.now() + expiresIn * 1000,
    refreshToken: parsed.refresh_token,
    scope: parsed.scope,
  };
}

/**
 * Exchange an OAuth Authorization Code (from the `/callback` route) for access/refresh tokens.
 */
export async function exchangeAuthorizationCode(
  options: ExchangeAuthorizationCodeOptions,
): Promise<OAuthTokenSet> {
  const body = new URLSearchParams({
    grant_type: "authorization_code",
    code: options.code,
    redirect_uri: options.redirectUri,
  });

  if (options.codeVerifier) {
    body.set("code_verifier", options.codeVerifier);
  }
  if (!options.clientSecret) {
    body.set("client_id", options.clientId);
  }

  return requestTokenEndpoint({
    region: options.region,
    body,
    basicAuth: options.clientSecret
      ? { clientId: options.clientId, clientSecret: options.clientSecret }
      : undefined,
    fetchImpl: options.fetch,
  });
}

/**
 * Exchange a Genesys Cloud OAuth refresh token for a fresh access token.
 */
export async function refreshAccessToken(
  options: RefreshAccessTokenOptions,
): Promise<OAuthTokenSet> {
  const body = new URLSearchParams({
    grant_type: "refresh_token",
    refresh_token: options.refreshToken,
  });

  if (!options.clientSecret) {
    body.set("client_id", options.clientId);
  }

  return requestTokenEndpoint({
    region: options.region,
    body,
    basicAuth: options.clientSecret
      ? { clientId: options.clientId, clientSecret: options.clientSecret }
      : undefined,
    fetchImpl: options.fetch,
  });
}

function getDefaultStorage(
  custom?: Pick<Storage, "getItem" | "setItem" | "removeItem">,
): Pick<Storage, "getItem" | "setItem" | "removeItem"> {
  if (custom) return custom;
  if (typeof globalThis.sessionStorage !== "undefined") {
    return globalThis.sessionStorage;
  }
  throw new Error("loginPKCEGrant requires browser sessionStorage or an explicit `storage` option.");
}

/** Read any cached PKCE OAuth token set stored by `loginPKCEGrant()`. */
export function getStoredPKCETokens(options?: {
  storageKeyPrefix?: string;
  storage?: Pick<Storage, "getItem" | "setItem" | "removeItem">;
}): OAuthTokenSet | null {
  const prefix = options?.storageKeyPrefix ?? DEFAULT_PKCE_STORAGE_PREFIX;
  const storage = getDefaultStorage(options?.storage);
  const raw = storage.getItem(`${prefix}:tokens`);
  if (!raw) return null;
  try {
    const parsed = JSON.parse(raw) as OAuthTokenSet;
    if (typeof parsed?.accessToken === "string" && typeof parsed?.expiresAt === "number") {
      return parsed;
    }
  } catch {
    // Ignore corrupted storage entries.
  }
  return null;
}

/** Clear all stored PKCE pending state and cached tokens from session storage. */
export function clearPKCESession(options?: {
  storageKeyPrefix?: string;
  storage?: Pick<Storage, "getItem" | "setItem" | "removeItem">;
}): void {
  const prefix = options?.storageKeyPrefix ?? DEFAULT_PKCE_STORAGE_PREFIX;
  const storage = getDefaultStorage(options?.storage);
  storage.removeItem(`${prefix}:pending`);
  storage.removeItem(`${prefix}:tokens`);
}

/**
 * Browser OAuth 2.0 PKCE Grant flow for Genesys Cloud SPAs (mirrors Genesys SDK `loginPKCEGrant`).
 *
 * - If the current URL contains `?code=...&state=...`, validates `state`, exchanges the
 *   authorization code + PKCE `code_verifier` for tokens, cleans the URL bar, caches the
 *   tokens in `sessionStorage`, and returns the `OAuthTokenSet`.
 * - If valid cached tokens exist in `sessionStorage`, returns them immediately (or refreshes
 *   if a `refreshToken` is present).
 * - Otherwise generates a PKCE challenge + state, saves them to `sessionStorage`, redirects
 *   the browser to Genesys Cloud `/oauth/authorize`, and returns `null`.
 */
export async function loginPKCEGrant(
  options: LoginPKCEGrantOptions,
): Promise<OAuthTokenSet | null> {
  const prefix = options.storageKeyPrefix ?? DEFAULT_PKCE_STORAGE_PREFIX;
  const pendingKey = `${prefix}:pending`;
  const tokensKey = `${prefix}:tokens`;
  const storage = getDefaultStorage(options.storage);

  const currentUrlStr =
    options.currentUrl ??
    (typeof globalThis.window !== "undefined" ? globalThis.window.location.href : undefined);
  if (!currentUrlStr) {
    throw new Error("loginPKCEGrant requires a browser window or an explicit `currentUrl` option.");
  }

  const currentUrl = new URL(currentUrlStr);
  const replaceUrl =
    options.replaceUrl ??
    ((cleanUrl: string) => {
      if (typeof globalThis.window !== "undefined") {
        globalThis.window.history.replaceState({}, "", cleanUrl);
      }
    });
  const redirect =
    options.redirect ??
    ((targetUrl: string) => {
      if (typeof globalThis.window !== "undefined") {
        globalThis.window.location.assign(targetUrl);
      }
    });

  const oauthError = currentUrl.searchParams.get("error");
  if (oauthError) {
    const oauthDesc = currentUrl.searchParams.get("error_description") ?? undefined;
    currentUrl.searchParams.delete("error");
    currentUrl.searchParams.delete("error_description");
    currentUrl.searchParams.delete("state");
    replaceUrl(currentUrl.toString());
    storage.removeItem(pendingKey);
    throw new GenesysOAuthError({
      status: 400,
      oauthError,
      oauthErrorDescription: oauthDesc,
    });
  }

  const code = currentUrl.searchParams.get("code");
  const returnedState = currentUrl.searchParams.get("state");

  if (code) {
    const rawPending = storage.getItem(pendingKey);
    storage.removeItem(pendingKey);

    let pending: StoredPkcePending | null = null;
    if (rawPending) {
      try {
        pending = JSON.parse(rawPending) as StoredPkcePending;
      } catch {
        pending = null;
      }
    }

    currentUrl.searchParams.delete("code");
    currentUrl.searchParams.delete("state");
    replaceUrl(currentUrl.toString());

    if (!pending || !returnedState || pending.state !== returnedState) {
      throw new GenesysOAuthError({
        status: 400,
        oauthError: "invalid_state",
        oauthErrorDescription:
          "PKCE OAuth callback state mismatch or missing pending login session. Please sign in again.",
      });
    }

    const tokens = await exchangeAuthorizationCode({
      region: pending.region || options.region,
      clientId: pending.clientId || options.clientId,
      code,
      redirectUri: pending.redirectUri || options.redirectUri,
      codeVerifier: pending.codeVerifier,
      fetch: options.fetch,
    });

    storage.setItem(tokensKey, JSON.stringify(tokens));
    return tokens;
  }

  const existing = getStoredPKCETokens({ storageKeyPrefix: prefix, storage });
  if (existing) {
    if (Date.now() + 60_000 < existing.expiresAt) {
      return existing;
    }
    if (existing.refreshToken) {
      try {
        const refreshed = await refreshAccessToken({
          region: options.region,
          clientId: options.clientId,
          refreshToken: existing.refreshToken,
          fetch: options.fetch,
        });
        const merged: OAuthTokenSet = {
          ...refreshed,
          refreshToken: refreshed.refreshToken ?? existing.refreshToken,
        };
        storage.setItem(tokensKey, JSON.stringify(merged));
        return merged;
      } catch {
        storage.removeItem(tokensKey);
      }
    } else {
      storage.removeItem(tokensKey);
    }
  }

  const state = generateState();
  const pkce = generatePkcePair();
  const pendingPayload: StoredPkcePending = {
    state,
    codeVerifier: pkce.codeVerifier,
    redirectUri: options.redirectUri,
    region: String(options.region),
    clientId: options.clientId,
  };
  storage.setItem(pendingKey, JSON.stringify(pendingPayload));

  const authorizeUrl = buildAuthorizationUrl({
    region: options.region,
    clientId: options.clientId,
    redirectUri: options.redirectUri,
    state,
    codeChallenge: pkce.codeChallenge,
    scopes: options.scopes,
    org: options.org,
    provider: options.provider,
  });

  redirect(authorizeUrl);
  return null;
}

/**
 * TokenProvider for static bearer tokens (e.g. short-lived request-scoped tokens).
 */
export class StaticTokenProvider implements TokenProvider {
  constructor(private readonly accessToken: string) {}

  async getAccessToken(): Promise<string> {
    return this.accessToken;
  }
}

/**
 * TokenProvider for a signed-in web app user's OAuth session.
 *
 * Automatically refreshes the token before expiration (with single-flight deduplication)
 * and invokes `onTokenRefreshed` so your app can update the user's session store.
 */
export class UserOAuthTokenProvider implements TokenProvider {
  private tokens: OAuthTokenSet;
  private readonly refreshBufferMs: number;
  private inflightRefresh: Promise<OAuthTokenSet> | null = null;

  constructor(private readonly options: UserOAuthTokenProviderOptions) {
    this.tokens = { ...options.initialTokens };
    this.refreshBufferMs = (options.refreshBufferSeconds ?? 60) * 1000;
  }

  getCurrentTokens(): OAuthTokenSet {
    return { ...this.tokens };
  }

  invalidate(): void {
    this.tokens = { ...this.tokens, expiresAt: 0 };
  }

  async getAccessToken(): Promise<string> {
    if (Date.now() + this.refreshBufferMs < this.tokens.expiresAt) {
      return this.tokens.accessToken;
    }

    if (!this.tokens.refreshToken) {
      if (this.tokens.expiresAt > Date.now()) {
        return this.tokens.accessToken;
      }
      throw new GenesysOAuthError({
        status: 401,
        oauthError: "token_expired",
        oauthErrorDescription:
          "User OAuth access token expired and no refresh_token is available. Re-authentication is required.",
      });
    }

    if (!this.inflightRefresh) {
      const refreshToken = this.tokens.refreshToken;
      this.inflightRefresh = refreshAccessToken({
        region: this.options.region,
        clientId: this.options.clientId,
        clientSecret: this.options.clientSecret,
        refreshToken,
        fetch: this.options.fetch,
      })
        .then(async (nextTokens) => {
          const merged: OAuthTokenSet = {
            ...nextTokens,
            refreshToken: nextTokens.refreshToken ?? refreshToken,
          };
          this.tokens = merged;
          if (this.options.onTokenRefreshed) {
            await this.options.onTokenRefreshed({ ...merged });
          }
          return merged;
        })
        .finally(() => {
          this.inflightRefresh = null;
        });
    }

    const updated = await this.inflightRefresh;
    return updated.accessToken;
  }
}

/**
 * TokenProvider for server-to-server OAuth Client Credentials.
 *
 * Caches the token in memory, deduplicates concurrent refresh calls, and
 * proactively refreshes before expiry.
 */
export class ClientCredentialsTokenProvider implements TokenProvider {
  private tokens: OAuthTokenSet | null = null;
  private readonly refreshBufferMs: number;
  private inflightFetch: Promise<OAuthTokenSet> | null = null;

  constructor(private readonly options: ClientCredentialsOptions) {
    this.refreshBufferMs = (options.refreshBufferSeconds ?? 60) * 1000;
  }

  invalidate(): void {
    this.tokens = null;
  }

  async getAccessToken(): Promise<string> {
    if (this.tokens && Date.now() + this.refreshBufferMs < this.tokens.expiresAt) {
      return this.tokens.accessToken;
    }

    if (!this.inflightFetch) {
      const body = new URLSearchParams({ grant_type: "client_credentials" });
      this.inflightFetch = requestTokenEndpoint({
        region: this.options.region,
        body,
        basicAuth: {
          clientId: this.options.clientId,
          clientSecret: this.options.clientSecret,
        },
        fetchImpl: this.options.fetch,
      })
        .then((nextTokens) => {
          this.tokens = nextTokens;
          return nextTokens;
        })
        .finally(() => {
          this.inflightFetch = null;
        });
    }

    const fresh = await this.inflightFetch;
    return fresh.accessToken;
  }
}
