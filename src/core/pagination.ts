/**
 * Async pagination helpers covering all pagination patterns used across the
 * Genesys Cloud Public API v2:
 *   1. pageNumber / pageSize (320 endpoints)
 *   2. cursor (46 endpoints)
 *   3. after / nextUri keyset (98 endpoints)
 */

import type { GenesysHttpClient, RequestOptions } from "./client.js";

export interface PageNumberListing<T> {
  entities?: T[];
  pageNumber?: number;
  pageCount?: number;
  pageSize?: number;
  nextUri?: string;
}

export interface CursorListing<T> {
  entities?: T[];
  cursor?: string;
  nextUri?: string;
}

export interface KeysetListing<T> {
  entities?: T[];
  after?: string;
  nextUri?: string;
}

export interface PaginateOptions {
  /** Maximum number of pages to fetch as a safety guard (default: unlimited). */
  maxPages?: number;
}

/**
 * Iterate over all entities from a `pageNumber` / `pageSize` endpoint.
 */
export async function* paginateByPageNumber<T>(
  fetchPage: (pageNumber: number) => Promise<PageNumberListing<T>>,
  options: PaginateOptions & { startPage?: number } = {},
): AsyncGenerator<T, void, undefined> {
  const maxPages = options.maxPages ?? Number.POSITIVE_INFINITY;
  let pageNumber = options.startPage ?? 1;

  for (let fetched = 0; fetched < maxPages; fetched += 1) {
    const page = await fetchPage(pageNumber);
    const entities = page.entities ?? [];
    for (const item of entities) {
      yield item;
    }

    const hasNext =
      Boolean(page.nextUri) ||
      (typeof page.pageCount === "number" && pageNumber < page.pageCount);
    if (!hasNext || entities.length === 0) {
      break;
    }
    pageNumber += 1;
  }
}

/**
 * Iterate over all entities from a `cursor`-paginated endpoint.
 */
export async function* paginateByCursor<T>(
  fetchPage: (cursor?: string) => Promise<CursorListing<T>>,
  options: PaginateOptions & { initialCursor?: string } = {},
): AsyncGenerator<T, void, undefined> {
  const maxPages = options.maxPages ?? Number.POSITIVE_INFINITY;
  let cursor = options.initialCursor;

  for (let fetched = 0; fetched < maxPages; fetched += 1) {
    const page = await fetchPage(cursor);
    const entities = page.entities ?? [];
    for (const item of entities) {
      yield item;
    }

    if (!page.cursor || page.cursor === cursor) {
      break;
    }
    cursor = page.cursor;
  }
}

/**
 * Iterate over all entities from an `after`-keyset paginated endpoint.
 */
export async function* paginateByAfter<T>(
  fetchPage: (after?: string) => Promise<KeysetListing<T>>,
  options: PaginateOptions & { initialAfter?: string } = {},
): AsyncGenerator<T, void, undefined> {
  const maxPages = options.maxPages ?? Number.POSITIVE_INFINITY;
  let after = options.initialAfter;

  for (let fetched = 0; fetched < maxPages; fetched += 1) {
    const page = await fetchPage(after);
    const entities = page.entities ?? [];
    for (const item of entities) {
      yield item;
    }

    if (!page.after || page.after === after) {
      break;
    }
    after = page.after;
  }
}

/**
 * Follow Genesys Cloud `nextUri` links directly using `GenesysHttpClient`.
 */
export async function* paginateByNextUri<T>(
  client: GenesysHttpClient,
  firstPage: { entities?: T[]; nextUri?: string },
  options: PaginateOptions & { requestOptions?: RequestOptions } = {},
): AsyncGenerator<T, void, undefined> {
  const maxPages = options.maxPages ?? Number.POSITIVE_INFINITY;
  let current: { entities?: T[]; nextUri?: string } | undefined = firstPage;

  for (let fetched = 0; fetched < maxPages && current; fetched += 1) {
    for (const item of current.entities ?? []) {
      yield item;
    }
    if (!current.nextUri) {
      break;
    }
    current = await client.request<{ entities?: T[]; nextUri?: string }>({
      method: "GET",
      path: current.nextUri,
      ...options.requestOptions,
    });
  }
}

/**
 * Materialize any async iterable (such as a paginator) into an array.
 */
export async function collectAll<T>(iterable: AsyncIterable<T>): Promise<T[]> {
  const results: T[] = [];
  for await (const item of iterable) {
    results.push(item);
  }
  return results;
}
