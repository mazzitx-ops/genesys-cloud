"""Genesys Cloud regional environment definitions and resolver."""

from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True, slots=True)
class GenesysRegionConfig:
    key: str
    domain: str
    api_base_url: str
    login_base_url: str


_REGION_DOMAINS: dict[str, str] = {
    "us-east-1": "mypurecloud.com",
    "us-east-2": "use2.us-gov-pure.cloud",
    "us-west-2": "usw2.pure.cloud",
    "ca-central-1": "cac1.pure.cloud",
    "sa-east-1": "sae1.pure.cloud",
    "eu-west-1": "mypurecloud.ie",
    "eu-west-2": "euw2.pure.cloud",
    "eu-central-1": "mypurecloud.de",
    "eu-central-2": "euc2.pure.cloud",
    "me-central-1": "mec1.pure.cloud",
    "ap-south-1": "aps1.pure.cloud",
    "ap-northeast-1": "mypurecloud.jp",
    "ap-northeast-2": "apne2.pure.cloud",
    "ap-northeast-3": "apne3.pure.cloud",
    "ap-southeast-2": "mypurecloud.com.au",
}

GENESYS_REGIONS: dict[str, GenesysRegionConfig] = {
    key: GenesysRegionConfig(
        key=key,
        domain=domain,
        api_base_url=f"https://api.{domain}",
        login_base_url=f"https://login.{domain}",
    )
    for key, domain in _REGION_DOMAINS.items()
}


def resolve_genesys_region(region: str) -> GenesysRegionConfig:
    """Resolve a region key (e.g. 'us-east-1'), bare domain, or full URL into canonical URLs."""
    normalized = region.strip().lower()
    if not normalized:
        raise ValueError("Genesys Cloud region must be a non-empty string.")

    if normalized in GENESYS_REGIONS:
        return GENESYS_REGIONS[normalized]

    stripped = re.sub(r"^https?://", "", normalized).rstrip("/")
    stripped = re.sub(r"^(api|login)\.", "", stripped)

    for config in GENESYS_REGIONS.values():
        if config.domain == stripped:
            return config

    return GenesysRegionConfig(
        key=stripped,
        domain=stripped,
        api_base_url=f"https://api.{stripped}",
        login_base_url=f"https://login.{stripped}",
    )
