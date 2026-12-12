"""OAuth 2.0 token providers (sync & async) for Genesys Cloud backend services.

Supports:
- Client Credentials (recommended for backend services, workers, and internal APIs)
  with thread-safe (`threading.Lock`) and asyncio-safe (`asyncio.Lock`) single-flight
  caching and proactive refresh before expiry.
- Static bearer token provider (e.g. forwarding a user's validated OAuth token in an API gateway).
- Refresh token rotation helper for delegated user sessions.
"""

from __future__ import annotations

import asyncio
import base64
from dataclasses import dataclass
import threading
import time
from typing import Any, Protocol, runtime_checkable

import httpx

from .errors import GenesysOAuthError
from .regions import resolve_genesys_region


@dataclass(frozen=True, slots=True)
class OAuthTokenSet:
    access_token: str
    token_type: str
    expires_in: int
    expires_at: float
    refresh_token: str | None = None
    scope: str | None = None


@runtime_checkable
class TokenProvider(Protocol):
    """Synchronous bearer token provider."""

    def get_access_token(self) -> str: ...

    def invalidate(self) -> None: ...


@runtime_checkable
class AsyncTokenProvider(Protocol):
    """Asynchronous bearer token provider."""

    async def get_access_token(self) -> str: ...

    def invalidate(self) -> None: ...


def _basic_auth_header(client_id: str, client_secret: str) -> str:
    encoded = base64.b64encode(f"{client_id}:{client_secret}".encode("utf-8")).decode("ascii")
    return f"Basic {encoded}"


def _parse_token_response(response: httpx.Response) -> OAuthTokenSet:
    correlation_id = response.headers.get("inin-correlation-id")
    parsed: dict[str, Any] = {}
    if response.content:
        try:
            raw = response.json()
            if isinstance(raw, dict):
                parsed = raw
        except ValueError:
            pass

    access_token = parsed.get("access_token")
    if not response.is_success or not isinstance(access_token, str) or not access_token:
        raise GenesysOAuthError(
            status_code=response.status_code,
            oauth_error=parsed.get("error"),
            oauth_error_description=parsed.get("error_description"),
            correlation_id=correlation_id,
            message=(
                None
                if not response.is_success
                else "OAuth token endpoint response did not include access_token."
            ),
        )

    expires_in = parsed.get("expires_in")
    ttl = int(expires_in) if isinstance(expires_in, (int, float)) else 3600
    return OAuthTokenSet(
        access_token=access_token,
        token_type=str(parsed.get("token_type") or "bearer"),
        expires_in=ttl,
        expires_at=time.time() + ttl,
        refresh_token=parsed.get("refresh_token"),
        scope=parsed.get("scope"),
    )


class StaticTokenProvider:
    """Provides a static bearer token (usable for both sync and async clients)."""

    def __init__(self, access_token: str) -> None:
        self._access_token = access_token

    def get_access_token(self) -> str:
        return self._access_token

    def invalidate(self) -> None:
        return None


class AsyncStaticTokenProvider:
    """Async static bearer token provider."""

    def __init__(self, access_token: str) -> None:
        self._access_token = access_token

    async def get_access_token(self) -> str:
        return self._access_token

    def invalidate(self) -> None:
        return None


class ClientCredentialsTokenProvider:
    """Thread-safe synchronous OAuth Client Credentials token provider."""

    def __init__(
        self,
        *,
        region: str,
        client_id: str,
        client_secret: str,
        refresh_buffer_seconds: float = 60.0,
        timeout: float = 15.0,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._region = resolve_genesys_region(region)
        self._client_id = client_id
        self._client_secret = client_secret
        self._refresh_buffer_seconds = refresh_buffer_seconds
        self._timeout = timeout
        self._external_client = http_client
        self._tokens: OAuthTokenSet | None = None
        self._lock = threading.Lock()

    def invalidate(self) -> None:
        with self._lock:
            self._tokens = None

    def get_access_token(self) -> str:
        now = time.time()
        tokens = self._tokens
        if tokens is not None and now + self._refresh_buffer_seconds < tokens.expires_at:
            return tokens.access_token

        with self._lock:
            now = time.time()
            if (
                self._tokens is not None
                and now + self._refresh_buffer_seconds < self._tokens.expires_at
            ):
                return self._tokens.access_token

            url = f"{self._region.login_base_url}/oauth/token"
            headers = {
                "Authorization": _basic_auth_header(self._client_id, self._client_secret),
                "Accept": "application/json",
            }
            data = {"grant_type": "client_credentials"}

            if self._external_client is not None:
                response = self._external_client.post(
                    url, headers=headers, data=data, timeout=self._timeout
                )
            else:
                with httpx.Client(timeout=self._timeout) as client:
                    response = client.post(url, headers=headers, data=data)

            self._tokens = _parse_token_response(response)
            return self._tokens.access_token


class AsyncClientCredentialsTokenProvider:
    """Asyncio-safe OAuth Client Credentials token provider with single-flight refresh."""

    def __init__(
        self,
        *,
        region: str,
        client_id: str,
        client_secret: str,
        refresh_buffer_seconds: float = 60.0,
        timeout: float = 15.0,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._region = resolve_genesys_region(region)
        self._client_id = client_id
        self._client_secret = client_secret
        self._refresh_buffer_seconds = refresh_buffer_seconds
        self._timeout = timeout
        self._external_client = http_client
        self._tokens: OAuthTokenSet | None = None
        self._lock: asyncio.Lock | None = None

    def _get_lock(self) -> asyncio.Lock:
        if self._lock is None:
            self._lock = asyncio.Lock()
        return self._lock

    def invalidate(self) -> None:
        self._tokens = None

    async def get_access_token(self) -> str:
        now = time.time()
        tokens = self._tokens
        if tokens is not None and now + self._refresh_buffer_seconds < tokens.expires_at:
            return tokens.access_token

        async with self._get_lock():
            now = time.time()
            if (
                self._tokens is not None
                and now + self._refresh_buffer_seconds < self._tokens.expires_at
            ):
                return self._tokens.access_token

            url = f"{self._region.login_base_url}/oauth/token"
            headers = {
                "Authorization": _basic_auth_header(self._client_id, self._client_secret),
                "Accept": "application/json",
            }
            data = {"grant_type": "client_credentials"}

            if self._external_client is not None:
                response = await self._external_client.post(
                    url, headers=headers, data=data, timeout=self._timeout
                )
            else:
                async with httpx.AsyncClient(timeout=self._timeout) as client:
                    response = await client.post(url, headers=headers, data=data)

            self._tokens = _parse_token_response(response)
            return self._tokens.access_token
