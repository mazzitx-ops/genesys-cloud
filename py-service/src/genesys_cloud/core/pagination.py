"""Sync and async pagination helpers covering all Genesys Cloud Public API v2 patterns.

Supports:
  1. pageNumber / pageSize (320 endpoints)
  2. cursor (46 endpoints)
  3. after / nextUri keyset (98 endpoints)
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from typing import Any, TypeVar

from .client import AsyncGenesysHttpClient, GenesysHttpClient

T = TypeVar("T")


def paginate_by_page_number(
    fetch_page: Callable[[int], Mapping[str, Any]],
    *,
    start_page: int = 1,
    max_pages: int | None = None,
) -> Iterator[Any]:
    """Synchronously yield all entities across `pageNumber`-paginated responses."""
    page_number = start_page
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = fetch_page(page_number)
        entities = page.get("entities") or []
        yield from entities
        fetched += 1

        page_count = page.get("pageCount")
        has_next = bool(page.get("nextUri")) or (
            isinstance(page_count, int) and page_number < page_count
        )
        if not has_next or not entities:
            break
        page_number += 1


async def async_paginate_by_page_number(
    fetch_page: Callable[[int], Awaitable[Mapping[str, Any]]],
    *,
    start_page: int = 1,
    max_pages: int | None = None,
) -> AsyncIterator[Any]:
    """Asynchronously yield all entities across `pageNumber`-paginated responses."""
    page_number = start_page
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = await fetch_page(page_number)
        entities = page.get("entities") or []
        for item in entities:
            yield item
        fetched += 1

        page_count = page.get("pageCount")
        has_next = bool(page.get("nextUri")) or (
            isinstance(page_count, int) and page_number < page_count
        )
        if not has_next or not entities:
            break
        page_number += 1


def paginate_by_cursor(
    fetch_page: Callable[[str | None], Mapping[str, Any]],
    *,
    initial_cursor: str | None = None,
    max_pages: int | None = None,
) -> Iterator[Any]:
    """Synchronously yield all entities across `cursor`-paginated responses."""
    cursor = initial_cursor
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = fetch_page(cursor)
        yield from (page.get("entities") or [])
        fetched += 1

        next_cursor = page.get("cursor")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = str(next_cursor)


async def async_paginate_by_cursor(
    fetch_page: Callable[[str | None], Awaitable[Mapping[str, Any]]],
    *,
    initial_cursor: str | None = None,
    max_pages: int | None = None,
) -> AsyncIterator[Any]:
    """Asynchronously yield all entities across `cursor`-paginated responses."""
    cursor = initial_cursor
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = await fetch_page(cursor)
        for item in page.get("entities") or []:
            yield item
        fetched += 1

        next_cursor = page.get("cursor")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = str(next_cursor)


def paginate_by_after(
    fetch_page: Callable[[str | None], Mapping[str, Any]],
    *,
    initial_after: str | None = None,
    max_pages: int | None = None,
) -> Iterator[Any]:
    """Synchronously yield all entities across `after`-keyset paginated responses."""
    after = initial_after
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = fetch_page(after)
        yield from (page.get("entities") or [])
        fetched += 1

        next_after = page.get("after")
        if not next_after or next_after == after:
            break
        after = str(next_after)


async def async_paginate_by_after(
    fetch_page: Callable[[str | None], Awaitable[Mapping[str, Any]]],
    *,
    initial_after: str | None = None,
    max_pages: int | None = None,
) -> AsyncIterator[Any]:
    """Asynchronously yield all entities across `after`-keyset paginated responses."""
    after = initial_after
    fetched = 0
    while max_pages is None or fetched < max_pages:
        page = await fetch_page(after)
        for item in page.get("entities") or []:
            yield item
        fetched += 1

        next_after = page.get("after")
        if not next_after or next_after == after:
            break
        after = str(next_after)


def paginate_by_next_uri(
    client: GenesysHttpClient,
    first_page: Mapping[str, Any],
    *,
    max_pages: int | None = None,
) -> Iterator[Any]:
    """Synchronously follow `nextUri` links using `GenesysHttpClient`."""
    current: Mapping[str, Any] | None = first_page
    fetched = 0
    while current is not None and (max_pages is None or fetched < max_pages):
        yield from (current.get("entities") or [])
        fetched += 1
        next_uri = current.get("nextUri")
        if not next_uri:
            break
        current = client.request(method="GET", path=str(next_uri))


async def async_paginate_by_next_uri(
    client: AsyncGenesysHttpClient,
    first_page: Mapping[str, Any],
    *,
    max_pages: int | None = None,
) -> AsyncIterator[Any]:
    """Asynchronously follow `nextUri` links using `AsyncGenesysHttpClient`."""
    current: Mapping[str, Any] | None = first_page
    fetched = 0
    while current is not None and (max_pages is None or fetched < max_pages):
        for item in current.get("entities") or []:
            yield item
        fetched += 1
        next_uri = current.get("nextUri")
        if not next_uri:
            break
        current = await client.request(method="GET", path=str(next_uri))


async def async_collect_all(iterator: AsyncIterator[T]) -> list[T]:
    """Materialize any async iterator (e.g. an async paginator) into a list."""
    return [item async for item in iterator]
