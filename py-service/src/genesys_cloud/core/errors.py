"""Structured error types for Genesys Cloud API and OAuth failures."""

from __future__ import annotations

from email.utils import parsedate_to_datetime
import time
from typing import Any


class GenesysApiError(Exception):
    """Raised when a Genesys Cloud Platform API request returns a non-2xx status.

    Captures `correlation_id` (`inin-correlation-id` header) and `context_id`
    for backend service logs and Genesys Cloud support escalations.
    """

    def __init__(
        self,
        *,
        status_code: int,
        method: str,
        url: str,
        correlation_id: str | None = None,
        retry_after_s: float | None = None,
        body: Any = None,
        reason_phrase: str = "",
    ) -> None:
        self.status_code = status_code
        self.method = method
        self.url = url
        self.correlation_id = correlation_id
        self.retry_after_s = retry_after_s
        self.body = body

        error_dict = body if isinstance(body, dict) else {}
        self.code: str | None = error_dict.get("code")
        self.context_id: str | None = error_dict.get("contextId")
        self.details: list[dict[str, Any]] | None = error_dict.get("details")

        api_message = error_dict.get("message")
        if not isinstance(api_message, str) or not api_message:
            if isinstance(body, str) and body:
                api_message = body
            else:
                api_message = reason_phrase or "Request failed"

        corr_suffix = f" [correlation_id={correlation_id}]" if correlation_id else ""
        super().__init__(
            f"Genesys API {method} {url} failed ({status_code}): {api_message}{corr_suffix}"
        )


class GenesysOAuthError(Exception):
    """Raised when Genesys Cloud OAuth token acquisition or refresh fails."""

    def __init__(
        self,
        *,
        status_code: int,
        oauth_error: str | None = None,
        oauth_error_description: str | None = None,
        correlation_id: str | None = None,
        message: str | None = None,
    ) -> None:
        self.status_code = status_code
        self.oauth_error = oauth_error
        self.oauth_error_description = oauth_error_description
        self.correlation_id = correlation_id

        desc = (
            message
            or oauth_error_description
            or oauth_error
            or f"OAuth request failed with HTTP {status_code}"
        )
        corr = f" [correlation_id={correlation_id}]" if correlation_id else ""
        super().__init__(f"Genesys OAuth error ({status_code}): {desc}{corr}")


def parse_retry_after_seconds(header_value: str | None) -> float | None:
    """Parse an HTTP `Retry-After` header (delta-seconds or HTTP-date) into seconds."""
    if not header_value:
        return None
    trimmed = header_value.strip()
    try:
        seconds = float(trimmed)
        if seconds >= 0:
            return seconds
    except ValueError:
        pass
    try:
        dt = parsedate_to_datetime(trimmed)
        return max(0.0, dt.timestamp() - time.time())
    except (TypeError, ValueError):
        return None
