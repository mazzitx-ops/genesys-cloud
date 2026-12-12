/**
 * Helpers for Genesys Cloud asynchronous `/jobs` workflows and signed download URLs.
 */

export interface PollJobOptions<TJob> {
  /** Predicate returning true when the job reached a terminal state (success or failure). */
  isDone: (job: TJob) => boolean;
  /** Optional predicate returning true when the terminal state represents failure. */
  isFailed?: (job: TJob) => boolean;
  /** Polling interval in milliseconds (default: 1500). */
  intervalMs?: number;
  /** Maximum total wait time in milliseconds (default: 300000 = 5 minutes). */
  timeoutMs?: number;
  /** Optional abort signal to cancel polling. */
  signal?: AbortSignal;
  /** Optional progress callback invoked on every poll. */
  onPoll?: (job: TJob, attempt: number) => void;
}

const DEFAULT_TERMINAL_STATES = new Set([
  "FULFILLED",
  "COMPLETED",
  "COMPLETE",
  "SUCCEEDED",
  "FAILED",
  "ERROR",
  "CANCELLED",
  "CANCELED",
  "EXPIRED",
]);

const DEFAULT_FAILED_STATES = new Set(["FAILED", "ERROR", "CANCELLED", "CANCELED", "EXPIRED"]);

/**
 * Convenience helper for Genesys job objects exposing a string `state` or `status` field.
 */
export function isTerminalJobState(job: { state?: string; status?: string }): boolean {
  const s = (job.state ?? job.status ?? "").toUpperCase();
  return DEFAULT_TERMINAL_STATES.has(s);
}

/**
 * Convenience helper identifying failed/cancelled Genesys job states.
 */
export function isFailedJobState(job: { state?: string; status?: string }): boolean {
  const s = (job.state ?? job.status ?? "").toUpperCase();
  return DEFAULT_FAILED_STATES.has(s);
}

/**
 * Poll an asynchronous Genesys Cloud job endpoint until `isDone(job)` returns true.
 */
export async function pollJob<TJob>(
  fetchStatus: () => Promise<TJob>,
  options: PollJobOptions<TJob>,
): Promise<TJob> {
  const intervalMs = options.intervalMs ?? 1500;
  const timeoutMs = options.timeoutMs ?? 300_000;
  const deadline = Date.now() + timeoutMs;

  for (let attempt = 1; ; attempt += 1) {
    if (options.signal?.aborted) {
      throw options.signal.reason ?? new Error("Job polling aborted");
    }

    const job = await fetchStatus();
    options.onPoll?.(job, attempt);

    if (options.isDone(job)) {
      if (options.isFailed?.(job)) {
        throw new Error(`Genesys async job ended in a failed state: ${JSON.stringify(job)}`);
      }
      return job;
    }

    if (Date.now() >= deadline) {
      throw new Error(`Genesys async job timed out after ${timeoutMs}ms`);
    }

    await new Promise<void>((resolve, reject) => {
      const waitMs = Math.min(intervalMs, Math.max(0, deadline - Date.now()));
      const timer = setTimeout(() => {
        options.signal?.removeEventListener("abort", onAbort);
        resolve();
      }, waitMs);
      const onAbort = () => {
        clearTimeout(timer);
        reject(options.signal?.reason ?? new Error("Job polling aborted"));
      };
      options.signal?.addEventListener("abort", onAbort, { once: true });
    });
  }
}

/**
 * Download content from a Genesys Cloud pre-signed S3 URL (e.g. from `/downloads` or
 * audit/recording export jobs).
 *
 * Intentionally omits any Genesys `Authorization` header so S3 does not reject the
 * pre-signed request with HTTP 400.
 */
export async function downloadSignedUrl(
  signedUrl: string,
  options: { fetch?: typeof globalThis.fetch; signal?: AbortSignal } = {},
): Promise<Response> {
  const fetchFn = options.fetch ?? globalThis.fetch;
  const response = await fetchFn(signedUrl, {
    method: "GET",
    signal: options.signal,
  });
  if (!response.ok) {
    throw new Error(`Signed URL download failed with HTTP ${response.status} ${response.statusText}`);
  }
  return response;
}
