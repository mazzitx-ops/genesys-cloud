/**
 * Genesys Cloud regional environment definitions.
 *
 * Accepts either a friendly region key (e.g. "us-east-1", "us-west-2", "eu-west-1")
 * or the Genesys Cloud base domain directly (e.g. "mypurecloud.com", "usw2.pure.cloud").
 */

export interface GenesysRegionConfig {
  readonly key: string;
  readonly domain: string;
  readonly apiBaseUrl: string;
  readonly loginBaseUrl: string;
}

const REGION_DOMAINS = {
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
} as const;

export type GenesysRegionKey = keyof typeof REGION_DOMAINS;
export type GenesysRegionDomain = (typeof REGION_DOMAINS)[GenesysRegionKey];
export type GenesysRegionInput = GenesysRegionKey | GenesysRegionDomain | (string & {});

export const GENESYS_REGIONS: Readonly<Record<GenesysRegionKey, GenesysRegionConfig>> =
  Object.fromEntries(
    Object.entries(REGION_DOMAINS).map(([key, domain]) => [
      key,
      {
        key,
        domain,
        apiBaseUrl: `https://api.${domain}`,
        loginBaseUrl: `https://login.${domain}`,
      },
    ]),
  ) as Readonly<Record<GenesysRegionKey, GenesysRegionConfig>>;

/**
 * Resolve a Genesys Cloud region key, bare domain, or full API URL into
 * canonical `apiBaseUrl` and `loginBaseUrl` endpoints.
 */
export function resolveGenesysRegion(region: GenesysRegionInput): GenesysRegionConfig {
  const normalized = region.trim().toLowerCase();
  if (!normalized) {
    throw new Error("Genesys Cloud region must be a non-empty string.");
  }

  if (normalized in GENESYS_REGIONS) {
    return GENESYS_REGIONS[normalized as GenesysRegionKey];
  }

  // Strip optional protocol and leading "api." / "login." prefixes.
  const stripped = normalized
    .replace(/^https?:\/\//, "")
    .replace(/\/+$/, "")
    .replace(/^(api|login)\./, "");

  for (const config of Object.values(GENESYS_REGIONS)) {
    if (config.domain === stripped) {
      return config;
    }
  }

  return {
    key: stripped,
    domain: stripped,
    apiBaseUrl: `https://api.${stripped}`,
    loginBaseUrl: `https://login.${stripped}`,
  };
}
