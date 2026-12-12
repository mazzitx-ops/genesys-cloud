"""Resilient synchronous and asynchronous HTTP transports for Genesys Cloud API v2.

Built on `httpx` with connection pooling, Bearer token injection, single 401 token
refresh-retry, 429 `Retry-After` rate-limit handling, jittered exponential backoff
on 502/503/504, `csv`/`multi` query serialization, SCIM content-type support,
and structured correlation-ID error reporting.
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
import json
import random
import re
import time
from typing import Any
from urllib.parse import quote

import httpx

from .auth import AsyncTokenProvider, TokenProvider
from .errors import GenesysApiError, parse_retry_after_seconds
from .regions import GenesysRegionConfig, resolve_genesys_region

RETRYABLE_STATUS_CODES = frozenset({429, 502, 503, 504})
_PATH_PARAM_RE = re.compile(r"\{([^}]+)\}")


@dataclass(frozen=True, slots=True)
class RequestHookContext:
    method: str
    url: str
    attempt: int


@dataclass(frozen=True, slots=True)
class ResponseHookContext:
    method: str
    url: str
    attempt: int
    status_code: int
    correlation_id: str | None
    duration_ms: float


def _interpolate_path(template: str, path_params: Mapping[str, Any] | None) -> str:
    if not path_params:
        return template

    def _replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in path_params or path_params[key] is None:
            raise ValueError(f"Missing required path parameter {key!r} for {template}")
        return quote(str(path_params[key]), safe="")

    return _PATH_PARAM_RE.sub(_replace, template)


def _serialize_query_params(
    query: Mapping[str, Any] | None,
    collection_formats: Mapping[str, str] | None,
) -> list[tuple[str, str]]:
    if not query:
        return []
    pairs: list[tuple[str, str]] = []
    formats = collection_formats or {}
    for key, value in query.items():
        if value is None:
            continue
        if isinstance(value, bool):
            pairs.append((key, "true" if value else "false"))
        elif isinstance(value, (list, tuple, set)):
            items = [
                ("true" if v else "false") if isinstance(v, bool) else str(v)
                for v in value
                if v is not None
            ]
            if not items:
                continue
            if formats.get(key) == "multi":
                for item in items:
                    pairs.append((key, item))
            else:
                pairs.append((key, ",".join(items)))
        else:
            pairs.append((key, str(value)))
    return pairs


def _build_url(base_url: str, path: str, path_params: Mapping[str, Any] | None) -> str:
    resolved = _interpolate_path(path, path_params)
    if resolved.startswith(("http://", "https://")):
        return resolved
    return f"{base_url.rstrip('/')}/{resolved.lstrip('/')}"


def _prepare_headers_and_content(
    *,
    access_token: str,
    default_headers: Mapping[str, str],
    extra_headers: Mapping[str, str | None] | None,
    body: Any,
    content_type: str | None,
    accept: str | None,
) -> tuple[dict[str, str], bytes | None]:
    headers: dict[str, str] = {
        "Accept": accept or "application/json",
        **default_headers,
        "Authorization": f"Bearer {access_token}",
    }
    if extra_headers:
        for k, v in extra_headers.items():
            if v is not None:
                headers[k] = v

    if body is None:
        return headers, None

    if isinstance(body, bytes):
        if content_type and "Content-Type" not in headers:
            headers["Content-Type"] = content_type
        return headers, body

    if isinstance(body, str):
        if content_type and "Content-Type" not in headers:
            headers["Content-Type"] = content_type
        return headers, body.encode("utf-8")

    headers["Content-Type"] = content_type or headers.get("Content-Type") or "application/json"
    return headers, json.dumps(body, separators=(",", ":")).encode("utf-8")


def _parse_response_body(response: httpx.Response, method: str) -> Any:
    if method == "HEAD" or response.status_code in (204, 205) or not response.content:
        return None
    ct = response.headers.get("content-type", "")
    text = response.text
    if not text:
        return None
    if "json" in ct or text.startswith("{") or text.startswith("["):
        try:
            return response.json()
        except ValueError:
            return text
    return text


def _compute_retry_delay(
    *,
    attempt: int,
    retry_after_s: float | None,
    base_delay_s: float,
    max_delay_s: float,
) -> float:
    if retry_after_s is not None:
        return min(max_delay_s, max(0.0, retry_after_s))
    exponential = min(max_delay_s, base_delay_s * (2**attempt))
    jitter = random.uniform(0.0, min(0.25, exponential * 0.25))
    return min(max_delay_s, exponential + jitter)


class GenesysHttpClient:
    """Synchronous pooled HTTP client for Genesys Cloud Platform API v2."""

    def __init__(
        self,
        *,
        region: str,
        token_provider: TokenProvider,
        timeout: float = 30.0,
        max_retries: int = 3,
        base_retry_delay_s: float = 0.5,
        max_retry_delay_s: float = 30.0,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
        on_request: Callable[[RequestHookContext], None] | None = None,
        on_response: Callable[[ResponseHookContext], None] | None = None,
        on_error: Callable[[GenesysApiError, RequestHookContext], None] | None = None,
    ) -> None:
        self.region: GenesysRegionConfig = resolve_genesys_region(region)
        self._token_provider = token_provider
        self._timeout = timeout
        self._max_retries = max_retries
        self._base_retry_delay_s = base_retry_delay_s
        self._max_retry_delay_s = max_retry_delay_s
        self._default_headers = dict(default_headers or {})
        self._owns_client = http_client is None
        self._client = http_client or httpx.Client(timeout=timeout)
        self._on_request = on_request
        self._on_response = on_response
        self._on_error = on_error

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def __enter__(self) -> GenesysHttpClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def request(
        self,
        *,
        method: str,
        path: str,
        path_params: Mapping[str, Any] | None = None,
        query: Mapping[str, Any] | None = None,
        query_collection_formats: Mapping[str, str] | None = None,
        body: Any = None,
        headers: Mapping[str, str | None] | None = None,
        content_type: str | None = None,
        accept: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        upper_method = method.upper()
        url = _build_url(self.region.api_base_url, path, path_params)
        params = _serialize_query_params(query, query_collection_formats)
        req_timeout = timeout if timeout is not None else self._timeout
        auth_retried = False
        attempt = 0

        while True:
            token = self._token_provider.get_access_token()
            req_headers, content = _prepare_headers_and_content(
                access_token=token,
                default_headers=self._default_headers,
                extra_headers=headers,
                body=body,
                content_type=content_type,
                accept=accept,
            )

            ctx = RequestHookContext(method=upper_method, url=url, attempt=attempt)
            if self._on_request:
                self._on_request(ctx)

            start = time.perf_counter()
            response = self._client.request(
                upper_method,
                url,
                params=params or None,
                headers=req_headers,
                content=content,
                timeout=req_timeout,
            )
            duration_ms = (time.perf_counter() - start) * 1000.0
            correlation_id = response.headers.get("inin-correlation-id")

            if self._on_response:
                self._on_response(
                    ResponseHookContext(
                        method=upper_method,
                        url=str(response.url),
                        attempt=attempt,
                        status_code=response.status_code,
                        correlation_id=correlation_id,
                        duration_ms=duration_ms,
                    )
                )

            if response.is_success:
                return _parse_response_body(response, upper_method)

            if response.status_code == 401 and not auth_retried:
                auth_retried = True
                self._token_provider.invalidate()
                continue

            retry_after_s = parse_retry_after_seconds(response.headers.get("retry-after"))
            parsed_body = _parse_response_body(response, upper_method)

            if response.status_code in RETRYABLE_STATUS_CODES and attempt < self._max_retries:
                delay = _compute_retry_delay(
                    attempt=attempt,
                    retry_after_s=retry_after_s,
                    base_delay_s=self._base_retry_delay_s,
                    max_delay_s=self._max_retry_delay_s,
                )
                time.sleep(delay)
                attempt += 1
                continue

            error = GenesysApiError(
                status_code=response.status_code,
                method=upper_method,
                url=str(response.url),
                correlation_id=correlation_id,
                retry_after_s=retry_after_s,
                body=parsed_body,
                reason_phrase=response.reason_phrase,
            )
            if self._on_error:
                self._on_error(error, ctx)
            raise error


class AsyncGenesysHttpClient:
    """Asynchronous pooled HTTP client for FastAPI / asyncio backend services."""

    def __init__(
        self,
        *,
        region: str,
        token_provider: AsyncTokenProvider,
        timeout: float = 30.0,
        max_retries: int = 3,
        base_retry_delay_s: float = 0.5,
        max_retry_delay_s: float = 30.0,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        on_request: Callable[[RequestHookContext], None] | None = None,
        on_response: Callable[[ResponseHookContext], None] | None = None,
        on_error: Callable[[GenesysApiError, RequestHookContext], None] | None = None,
    ) -> None:
        self.region: GenesysRegionConfig = resolve_genesys_region(region)
        self._token_provider = token_provider
        self._timeout = timeout
        self._max_retries = max_retries
        self._base_retry_delay_s = base_retry_delay_s
        self._max_retry_delay_s = max_retry_delay_s
        self._default_headers = dict(default_headers or {})
        self._owns_client = http_client is None
        self._client = http_client or httpx.AsyncClient(timeout=timeout)
        self._on_request = on_request
        self._on_response = on_response
        self._on_error = on_error

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    async def __aenter__(self) -> AsyncGenesysHttpClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

    async def request(
        self,
        *,
        method: str,
        path: str,
        path_params: Mapping[str, Any] | None = None,
        query: Mapping[str, Any] | None = None,
        query_collection_formats: Mapping[str, str] | None = None,
        body: Any = None,
        headers: Mapping[str, str | None] | None = None,
        content_type: str | None = None,
        accept: str | None = None,
        timeout: float | None = None,
    ) -> Any:
        upper_method = method.upper()
        url = _build_url(self.region.api_base_url, path, path_params)
        params = _serialize_query_params(query, query_collection_formats)
        req_timeout = timeout if timeout is not None else self._timeout
        auth_retried = False
        attempt = 0

        while True:
            token = await self._token_provider.get_access_token()
            req_headers, content = _prepare_headers_and_content(
                access_token=token,
                default_headers=self._default_headers,
                extra_headers=headers,
                body=body,
                content_type=content_type,
                accept=accept,
            )

            ctx = RequestHookContext(method=upper_method, url=url, attempt=attempt)
            if self._on_request:
                self._on_request(ctx)

            start = time.perf_counter()
            response = await self._client.request(
                upper_method,
                url,
                params=params or None,
                headers=req_headers,
                content=content,
                timeout=req_timeout,
            )
            duration_ms = (time.perf_counter() - start) * 1000.0
            correlation_id = response.headers.get("inin-correlation-id")

            if self._on_response:
                self._on_response(
                    ResponseHookContext(
                        method=upper_method,
                        url=str(response.url),
                        attempt=attempt,
                        status_code=response.status_code,
                        correlation_id=correlation_id,
                        duration_ms=duration_ms,
                    )
                )

            if response.is_success:
                return _parse_response_body(response, upper_method)

            if response.status_code == 401 and not auth_retried:
                auth_retried = True
                self._token_provider.invalidate()
                continue

            retry_after_s = parse_retry_after_seconds(response.headers.get("retry-after"))
            parsed_body = _parse_response_body(response, upper_method)

            if response.status_code in RETRYABLE_STATUS_CODES and attempt < self._max_retries:
                delay = _compute_retry_delay(
                    attempt=attempt,
                    retry_after_s=retry_after_s,
                    base_delay_s=self._base_retry_delay_s,
                    max_delay_s=self._max_retry_delay_s,
                )
                await asyncio.sleep(delay)
                attempt += 1
                continue

            error = GenesysApiError(
                status_code=response.status_code,
                method=upper_method,
                url=str(response.url),
                correlation_id=correlation_id,
                retry_after_s=retry_after_s,
                body=parsed_body,
                reason_phrase=response.reason_phrase,
            )
            if self._on_error:
                self._on_error(error, ctx)
            raise error
