"""Sync and async helpers for Genesys Cloud `/jobs` polling and pre-signed S3 downloads."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Mapping
import time
from typing import Any, TypeVar

import httpx

TJob = TypeVar("TJob")

_TERMINAL_STATES = frozenset(
    {
        "FULFILLED",
        "COMPLETED",
        "COMPLETE",
        "SUCCEEDED",
        "FAILED",
        "ERROR",
        "CANCELLED",
        "CANCELED",
        "EXPIRED",
    }
)
_FAILED_STATES = frozenset({"FAILED", "ERROR", "CANCELLED", "CANCELED", "EXPIRED"})


def is_terminal_job_state(job: Mapping[str, Any]) -> bool:
    """Return True when a Genesys job dict has reached a terminal `state` or `status`."""
    state = str(job.get("state") or job.get("status") or "").upper()
    return state in _TERMINAL_STATES


def is_failed_job_state(job: Mapping[str, Any]) -> bool:
    """Return True when a Genesys job dict ended in a failed/cancelled/expired state."""
    state = str(job.get("state") or job.get("status") or "").upper()
    return state in _FAILED_STATES


def poll_job(
    fetch_status: Callable[[], TJob],
    *,
    is_done: Callable[[TJob], bool] = is_terminal_job_state,  # type: ignore[assignment]
    is_failed: Callable[[TJob], bool] | None = is_failed_job_state,  # type: ignore[assignment]
    interval_s: float = 1.5,
    timeout_s: float = 300.0,
    on_poll: Callable[[TJob, int], None] | None = None,
) -> TJob:
    """Synchronously poll an async Genesys job endpoint until `is_done(job)` returns True."""
    deadline = time.monotonic() + timeout_s
    attempt = 1
    while True:
        job = fetch_status()
        if on_poll:
            on_poll(job, attempt)
        if is_done(job):
            if is_failed and is_failed(job):
                raise RuntimeError(f"Genesys async job ended in a failed state: {job!r}")
            return job
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError(f"Genesys async job timed out after {timeout_s}s")
        time.sleep(min(interval_s, remaining))
        attempt += 1


async def async_poll_job(
    fetch_status: Callable[[], Awaitable[TJob]],
    *,
    is_done: Callable[[TJob], bool] = is_terminal_job_state,  # type: ignore[assignment]
    is_failed: Callable[[TJob], bool] | None = is_failed_job_state,  # type: ignore[assignment]
    interval_s: float = 1.5,
    timeout_s: float = 300.0,
    on_poll: Callable[[TJob, int], None] | None = None,
) -> TJob:
    """Asynchronously poll a Genesys job endpoint until `is_done(job)` returns True."""
    deadline = time.monotonic() + timeout_s
    attempt = 1
    while True:
        job = await fetch_status()
        if on_poll:
            on_poll(job, attempt)
        if is_done(job):
            if is_failed and is_failed(job):
                raise RuntimeError(f"Genesys async job ended in a failed state: {job!r}")
            return job
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError(f"Genesys async job timed out after {timeout_s}s")
        await asyncio.sleep(min(interval_s, remaining))
        attempt += 1


def download_signed_url(
    signed_url: str,
    *,
    timeout: float = 60.0,
    http_client: httpx.Client | None = None,
) -> bytes:
    """Download a Genesys pre-signed S3 URL without forwarding any Genesys Authorization header."""
    if http_client is not None:
        resp = http_client.get(signed_url, timeout=timeout)
    else:
        with httpx.Client(timeout=timeout) as client:
            resp = client.get(signed_url)
    resp.raise_for_status()
    return resp.content


async def async_download_signed_url(
    signed_url: str,
    *,
    timeout: float = 60.0,
    http_client: httpx.AsyncClient | None = None,
) -> bytes:
    """Asynchronously download a Genesys pre-signed S3 URL without any Authorization header."""
    if http_client is not None:
        resp = await http_client.get(signed_url, timeout=timeout)
    else:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.get(signed_url)
    resp.raise_for_status()
    return resp.content
