/**
 * Resilient HTTP transport for Genesys Cloud Platform API v2.
 *
 * Handles Bearer auth injection, 401 refresh-and-retry, 429 Retry-After rate limiting,
 * transient 5xx exponential backoff, path/query serialization, timeouts, and observability hooks.
 */

import { GenesysApiError, parseRetryAfterMs } from "./errors.js";
import { type TokenProvider } from "./oauth.js";
import { resolveGenesysRegion, type GenesysRegionConfig, type GenesysRegionInput } from "./regions.js";

export type QueryParamValue =
  | string
  | number
  | boolean
  | readonly (string | number | boolean)[]
  | null
  | undefined;

export type CollectionFormat = "csv" | "multi";

export interface RequestOptions {
  /** Extra HTTP headers merged onto this request. */
  headers?: Record<string, string | undefined>;
  /** Override timeout in milliseconds for this single request. */
  timeoutMs?: number;
  /** Optional caller-controlled AbortSignal. */
  signal?: AbortSignal;
}

export interface ApiRequestInit extends RequestOptions {
  method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE" | "HEAD";
  path: string;
  pathParams?: Record<string, string | number | boolean>;
  query?: Record<string, QueryParamValue>;
  /** Per-query-parameter array encoding ("multi" repeats key, default "csv" joins with commas). */
  queryCollectionFormats?: Record<string, CollectionFormat>;
  body?: unknown;
  contentType?: string;
  accept?: string;
}

export interface RequestHookContext {
  method: string;
  url: string;
  attempt: number;
}

export interface ResponseHookContext extends RequestHookContext {
  status: number;
  correlationId?: string;
  durationMs: number;
}

export interface GenesysHttpClientOptions {
  region: GenesysRegionInput;
  tokenProvider: TokenProvider;
  /** Default request timeout in milliseconds (default: 30000). */
  timeoutMs?: number;
  /** Max retries for 429 and transient 502/503/504 errors (default: 3). */
  maxRetries?: number;
  /** Initial backoff delay in milliseconds when Retry-After is absent (default: 500). */
  baseRetryDelayMs?: number;
  /** Maximum single retry delay in milliseconds (default: 30000). */
  maxRetryDelayMs?: number;
  /** Optional default headers attached to every request (e.g. custom User-Agent). */
  defaultHeaders?: Record<string, string>;
  /** Custom fetch implementation (defaults to globalThis.fetch). */
  fetch?: typeof globalThis.fetch;
  onRequest?: (ctx: RequestHookContext) => void;
  onResponse?: (ctx: ResponseHookContext) => void;
  onError?: (error: GenesysApiError, ctx: RequestHookContext) => void;
}

const RETRYABLE_STATUSES = new Set([429, 502, 503, 504]);

function interpolatePath(
  template: string,
  pathParams?: Record<string, string | number | boolean>,
): string {
  if (!pathParams) {
    return template;
  }
  return template.replace(/\{([^}]+)\}/g, (_match, rawKey: string) => {
    const value = pathParams[rawKey];
    if (value === undefined || value === null) {
      throw new Error(`Missing required path parameter "${rawKey}" for ${template}`);
    }
    return encodeURIComponent(String(value));
  });
}

function appendQueryParams(
  url: URL,
  query?: Record<string, QueryParamValue>,
  collectionFormats?: Record<string, CollectionFormat>,
): void {
  if (!query) {
    return;
  }
  for (const [key, value] of Object.entries(query)) {
    if (value === undefined || value === null) {
      continue;
    }
    if (Array.isArray(value)) {
      if (value.length === 0) {
        continue;
      }
      const format = collectionFormats?.[key] ?? "csv";
      if (format === "multi") {
        for (const item of value) {
          url.searchParams.append(key, String(item));
        }
      } else {
        url.searchParams.set(key, value.map((item) => String(item)).join(","));
      }
    } else {
      url.searchParams.set(key, String(value));
    }
  }
}

async function sleep(ms: number, signal?: AbortSignal): Promise<void> {
  if (ms <= 0) {
    return;
  }
  await new Promise<void>((resolve, reject) => {
    if (signal?.aborted) {
      reject(signal.reason ?? new Error("Aborted"));
      return;
    }
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", onAbort);
      resolve();
    }, ms);
    const onAbort = () => {
      clearTimeout(timer);
      reject(signal?.reason ?? new Error("Aborted"));
    };
    signal?.addEventListener("abort", onAbort, { once: true });
  });
}

function combineSignals(timeoutMs: number, userSignal?: AbortSignal): AbortSignal {
  const timeoutSignal = AbortSignal.timeout(timeoutMs);
  if (!userSignal) {
    return timeoutSignal;
  }
  return AbortSignal.any([userSignal, timeoutSignal]);
}

async function parseResponseBody(response: Response): Promise<unknown> {
  if (response.status === 204 || response.status === 205) {
    return undefined;
  }
  const contentType = response.headers.get("content-type") ?? "";
  const text = await response.text();
  if (!text) {
    return undefined;
  }
  if (contentType.includes("json") || text.startsWith("{") || text.startsWith("[")) {
    try {
      return JSON.parse(text);
    } catch {
      return text;
    }
  }
  return text;
}

export class GenesysHttpClient {
  readonly region: GenesysRegionConfig;
  private readonly tokenProvider: TokenProvider;
  private readonly timeoutMs: number;
  private readonly maxRetries: number;
  private readonly baseRetryDelayMs: number;
  private readonly maxRetryDelayMs: number;
  private readonly defaultHeaders: Record<string, string>;
  private readonly fetchFn: typeof globalThis.fetch;
  private readonly onRequest?: (ctx: RequestHookContext) => void;
  private readonly onResponse?: (ctx: ResponseHookContext) => void;
  private readonly onError?: (error: GenesysApiError, ctx: RequestHookContext) => void;

  constructor(options: GenesysHttpClientOptions) {
    this.region = resolveGenesysRegion(options.region);
    this.tokenProvider = options.tokenProvider;
    this.timeoutMs = options.timeoutMs ?? 30_000;
    this.maxRetries = options.maxRetries ?? 3;
    this.baseRetryDelayMs = options.baseRetryDelayMs ?? 500;
    this.maxRetryDelayMs = options.maxRetryDelayMs ?? 30_000;
    this.defaultHeaders = { ...(options.defaultHeaders ?? {}) };
    this.fetchFn = options.fetch ?? globalThis.fetch;
    this.onRequest = options.onRequest;
    this.onResponse = options.onResponse;
    this.onError = options.onError;
  }

  /**
   * Execute an authenticated request against the Genesys Cloud Platform API.
   *
   * Accepts either a relative path (`/api/v2/...`) or a full URL (e.g. a `nextUri`).
   */
  async request<TResponse = unknown>(init: ApiRequestInit): Promise<TResponse> {
    const resolvedPath = interpolatePath(init.path, init.pathParams);
    const url = resolvedPath.startsWith("http://") || resolvedPath.startsWith("https://")
      ? new URL(resolvedPath)
      : new URL(resolvedPath, this.region.apiBaseUrl);

    appendQueryParams(url, init.query, init.queryCollectionFormats);

    const urlStr = url.toString();
    const timeoutMs = init.timeoutMs ?? this.timeoutMs;
    let authRetried = false;

    for (let attempt = 0; ; attempt += 1) {
      const accessToken = await this.tokenProvider.getAccessToken();
      const headers: Record<string, string> = {
        Accept: init.accept ?? "application/json",
        ...this.defaultHeaders,
        Authorization: `Bearer ${accessToken}`,
      };

      if (init.headers) {
        for (const [k, v] of Object.entries(init.headers)) {
          if (v !== undefined) {
            headers[k] = v;
          }
        }
      }

      let serializedBody: BodyInit | undefined;
      if (init.body !== undefined) {
        if (typeof init.body === "string" || init.body instanceof Uint8Array) {
          serializedBody = init.body as BodyInit;
          if (init.contentType && !headers["Content-Type"]) {
            headers["Content-Type"] = init.contentType;
          }
        } else {
          headers["Content-Type"] = init.contentType ?? headers["Content-Type"] ?? "application/json";
          serializedBody = JSON.stringify(init.body);
        }
      }

      const hookCtx: RequestHookContext = { method: init.method, url: urlStr, attempt };
      this.onRequest?.(hookCtx);
      const start = Date.now();

      const response = await this.fetchFn(urlStr, {
        method: init.method,
        headers,
        body: serializedBody,
        signal: combineSignals(timeoutMs, init.signal),
      });

      const correlationId = response.headers.get("inin-correlation-id") ?? undefined;
      this.onResponse?.({
        ...hookCtx,
        status: response.status,
        correlationId,
        durationMs: Date.now() - start,
      });

      if (response.ok) {
        if (init.method === "HEAD") {
          return undefined as TResponse;
        }
        return (await parseResponseBody(response)) as TResponse;
      }

      // On 401, invalidate cached token once and retry with a fresh token if supported.
      if (response.status === 401 && !authRetried && this.tokenProvider.invalidate) {
        authRetried = true;
        this.tokenProvider.invalidate();
        continue;
      }

      const retryAfterMs = parseRetryAfterMs(response.headers.get("retry-after"));
      const parsedBody = await parseResponseBody(response);

      if (RETRYABLE_STATUSES.has(response.status) && attempt < this.maxRetries) {
        const exponential = Math.min(
          this.maxRetryDelayMs,
          this.baseRetryDelayMs * 2 ** attempt,
        );
        const jitter = Math.floor(Math.random() * Math.min(250, exponential * 0.25));
        const delayMs =
          retryAfterMs !== undefined
            ? Math.min(this.maxRetryDelayMs, retryAfterMs)
            : Math.min(this.maxRetryDelayMs, exponential + jitter);
        await sleep(delayMs, init.signal);
        continue;
      }

      const error = new GenesysApiError({
        status: response.status,
        statusText: response.statusText,
        method: init.method,
        url: urlStr,
        correlationId,
        retryAfterMs,
        body: parsedBody,
      });
      this.onError?.(error, hookCtx);
      throw error;
    }
  }
}
