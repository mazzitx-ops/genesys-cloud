/**
 * Structured error types for Genesys Cloud API and OAuth failures.
 */

export interface GenesysErrorDetail {
  errorCode?: string;
  fieldName?: string;
  entityId?: string;
  entityName?: string;
}

export interface GenesysErrorBody {
  message?: string;
  code?: string;
  status?: number;
  entityId?: string;
  entityName?: string;
  messageWithParams?: string;
  messageParams?: Record<string, string>;
  contextId?: string;
  details?: GenesysErrorDetail[];
  errors?: GenesysErrorBody[];
}

export interface GenesysApiErrorInit {
  status: number;
  statusText: string;
  method: string;
  url: string;
  correlationId?: string;
  retryAfterMs?: number;
  body?: unknown;
}

/**
 * Error thrown when a Genesys Cloud API request returns a non-2xx HTTP status.
 *
 * Always captures `correlationId` (`inin-correlation-id` header) and `contextId`
 * to aid troubleshooting and Genesys Cloud support escalations.
 */
export class GenesysApiError extends Error {
  readonly status: number;
  readonly statusText: string;
  readonly method: string;
  readonly url: string;
  readonly correlationId?: string;
  readonly retryAfterMs?: number;
  readonly code?: string;
  readonly contextId?: string;
  readonly details?: GenesysErrorDetail[];
  readonly body?: unknown;

  constructor(init: GenesysApiErrorInit) {
    const errorBody =
      init.body && typeof init.body === "object" ? (init.body as GenesysErrorBody) : undefined;
    const apiMessage =
      typeof errorBody?.message === "string" && errorBody.message.length > 0
        ? errorBody.message
        : typeof init.body === "string" && init.body.length > 0
          ? init.body
          : init.statusText || "Request failed";

    const correlationSuffix = init.correlationId ? ` [correlationId=${init.correlationId}]` : "";
    super(`Genesys API ${init.method} ${init.url} failed (${init.status}): ${apiMessage}${correlationSuffix}`);

    this.name = "GenesysApiError";
    this.status = init.status;
    this.statusText = init.statusText;
    this.method = init.method;
    this.url = init.url;
    this.correlationId = init.correlationId;
    this.retryAfterMs = init.retryAfterMs;
    this.code = errorBody?.code;
    this.contextId = errorBody?.contextId;
    this.details = errorBody?.details;
    this.body = init.body;
  }
}

export class GenesysOAuthError extends Error {
  readonly status: number;
  readonly oauthError?: string;
  readonly oauthErrorDescription?: string;
  readonly correlationId?: string;

  constructor(init: {
    status: number;
    oauthError?: string;
    oauthErrorDescription?: string;
    correlationId?: string;
    message?: string;
  }) {
    const desc =
      init.message ??
      init.oauthErrorDescription ??
      init.oauthError ??
      `OAuth request failed with HTTP ${init.status}`;
    const corr = init.correlationId ? ` [correlationId=${init.correlationId}]` : "";
    super(`Genesys OAuth error (${init.status}): ${desc}${corr}`);
    this.name = "GenesysOAuthError";
    this.status = init.status;
    this.oauthError = init.oauthError;
    this.oauthErrorDescription = init.oauthErrorDescription;
    this.correlationId = init.correlationId;
  }
}

/**
 * Parse a `Retry-After` HTTP header (delta-seconds or HTTP-date) into milliseconds.
 */
export function parseRetryAfterMs(headerValue: string | null): number | undefined {
  if (!headerValue) {
    return undefined;
  }
  const trimmed = headerValue.trim();
  const seconds = Number(trimmed);
  if (Number.isFinite(seconds) && seconds >= 0) {
    return Math.ceil(seconds * 1000);
  }
  const timestamp = Date.parse(trimmed);
  if (!Number.isNaN(timestamp)) {
    return Math.max(0, timestamp - Date.now());
  }
  return undefined;
}
