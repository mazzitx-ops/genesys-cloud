/**
 * OAuth 2.0 authentication helpers and token providers for Genesys Cloud web apps
 * and Node.js services.
 *
 * Supports:
 * - Authorization Code + PKCE (recommended for web applications with signed-in users)
 * - Refresh Token rotation with session persistence callbacks
 * - Client Credentials (for server-to-server background workers and automation scripts)
 * - Static/custom TokenProvider integration
 */

import { createHash, randomBytes } from "node:crypto";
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

function toBase64Url(buf: Buffer): string {
  return buf.toString("base64").replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
}

/** Generate a cryptographically random OAuth `state` token for CSRF protection. */
export function generateState(byteLength = 24): string {
  return toBase64Url(randomBytes(byteLength));
}

/** Generate a PKCE `codeVerifier` and S256 `codeChallenge` pair (RFC 7636). */
export function generatePkcePair(): PkcePair {
  const codeVerifier = toBase64Url(randomBytes(32));
  const codeChallenge = toBase64Url(createHash("sha256").update(codeVerifier).digest());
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
    const encoded = Buffer.from(
      `${params.basicAuth.clientId}:${params.basicAuth.clientSecret}`,
      "utf8",
    ).toString("base64");
    headers.Authorization = `Basic ${encoded}`;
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
