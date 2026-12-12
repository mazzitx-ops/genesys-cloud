# Genesys Cloud Public API v2 — Definitions & TypeScript/Node Library

Structured ingestion of the official **Genesys Cloud Platform API v2** (Swagger 2.0) definitions powering the [Genesys Cloud API Explorer](https://developer.genesys.cloud/devapps/api-explorer), paired with a **zero-runtime-dependency TypeScript/Node client library** covering **all 87 API domains** with OAuth 2.0 support for web apps and backend services.

## Snapshot Summary

| Metric | Value |
| --- | --- |
| Source Endpoint | `https://api.mypurecloud.com/api/v2/docs/swagger` |
| Upstream Last-Modified | `Tue, 08 Dec 2026 04:14:10 GMT` |
| Specification Format | Swagger 2.0 (`api.mypurecloud.com`) |
| Active API Domains | 87 (`3,528` typed domain methods / `3,369` unique operations) |
| Unique Paths | 2,298 |
| Schema Definitions | 5,287 (`5,130` referenced TypeScript interfaces) |
| OAuth Scopes | 133 |
| Required Permissions | 1,531 |

See `../gc-swagger/metadata.json` for full provenance (resolved URL, ETag, SHA-256 checksum, security definitions, and unused declared tags).

## Repository Layout

```text
genesys-cloud/
├── gc-swagger/
│   ├── metadata.json                # Source provenance, Swagger top-level metadata, and stats
│   ├── index.json                   # Master catalog of all 87 categories, counts, scopes, permissions
│   ├── endpoints.json               # Flat index of all 3,369 unique operations + API Explorer URLs
│   ├── schemas.json                 # Cross-reference mapping all 5,287 definitions to category files
│   └── categories/<slug>.json       # 87 self-contained Swagger 2.0 specs (transitive schema closure)
└── ts-webapp/
    ├── scripts/
    │   ├── ingest.py                # Zero-dependency Python 3 script to sync ../gc-swagger/ from Genesys Cloud
    │   └── generate-ts.mjs          # Zero-dependency Node script generating src/generated/ from ../gc-swagger/
    ├── src/
    │   ├── index.ts                 # Package entry point
    │   ├── core/
    │   │   ├── regions.ts           # Multi-region login/api URL registry & resolver
    │   │   ├── oauth.ts             # OAuth 2.0 Authorization Code + PKCE, refresh rotation, Client Credentials
    │   │   ├── client.ts            # Resilient fetch client (401 retry, 429 Retry-After, 5xx backoff)
    │   │   ├── pagination.ts        # Async iterators for pageNumber, cursor, after, and nextUri
    │   │   ├── jobs.ts              # Async /jobs poller + pre-signed S3 download helper
    │   │   └── errors.ts            # GenesysApiError (with inin-correlation-id) & GenesysOAuthError
    │   └── generated/
    │       ├── schemas.ts           # All 5,130 referenced Swagger schema interfaces
    │       ├── client.ts            # Unified lazy-instantiated GenesysCloudClient (all 87 domains)
    │       ├── access.ts            # Least-privilege OAuth scope & permission lookup per domain
    │       └── domains/<slug>.ts    # 87 standalone, tree-shakeable typed API domain classes
    ├── examples/
    │   └── web-app-oauth/
    │       └── server.ts            # Runnable Node/TS OAuth 2.0 + PKCE web app example
    └── test/
        └── library.test.ts          # Unit tests using Node's built-in test runner
```

## Quick Start (TypeScript / Node 20+)

```bash
npm install
npm test
```

### 1. Web App OAuth 2.0 (Authorization Code + PKCE)

```ts
import {
  GenesysCloudClient,
  UserOAuthTokenProvider,
  buildAuthorizationUrl,
  exchangeAuthorizationCode,
  generatePkcePair,
  generateState,
  getRequiredScopesForDomains,
} from "@mazzitx-ops/genesys-cloud";

// Step 1: In GET /login — redirect user to Genesys Cloud OAuth
const state = generateState();
const pkce = generatePkcePair(); // store state + pkce.codeVerifier in user's login cookie/session
const scopes = getRequiredScopesForDomains(["users", "routing", "conversations"], {
  readonlyOnly: true,
});

const loginUrl = buildAuthorizationUrl({
  region: "us-east-1", // or "usw2.pure.cloud", "eu-west-1", etc.
  clientId: process.env.GENESYS_CLIENT_ID!,
  redirectUri: "https://app.example.com/callback",
  state,
  codeChallenge: pkce.codeChallenge,
  scopes,
});

// Step 2: In GET /callback — verify state & exchange authorization code for tokens
const tokens = await exchangeAuthorizationCode({
  region: "us-east-1",
  clientId: process.env.GENESYS_CLIENT_ID!,
  clientSecret: process.env.GENESYS_CLIENT_SECRET, // omit for public PKCE-only clients
  code,
  redirectUri: "https://app.example.com/callback",
  codeVerifier: pkce.codeVerifier,
});

// Step 3: Per-request / per-session API client with automatic token refresh
const client = new GenesysCloudClient({
  region: "us-east-1",
  tokenProvider: new UserOAuthTokenProvider({
    region: "us-east-1",
    clientId: process.env.GENESYS_CLIENT_ID!,
    clientSecret: process.env.GENESYS_CLIENT_SECRET,
    initialTokens: tokens,
    onTokenRefreshed: async (updatedTokens) => {
      // Persist updatedTokens back to your session store / DB
    },
  }),
});

const me = await client.users.getUsersMe({
  query: { expand: ["presence", "routingStatus"] },
});
```

### 2. Server-to-Server (Client Credentials) & Pagination

```ts
import {
  ClientCredentialsTokenProvider,
  GenesysCloudClient,
  collectAll,
  paginateByPageNumber,
} from "@mazzitx-ops/genesys-cloud";

const client = new GenesysCloudClient({
  region: "us-east-1",
  tokenProvider: new ClientCredentialsTokenProvider({
    region: "us-east-1",
    clientId: process.env.GENESYS_CLIENT_ID!,
    clientSecret: process.env.GENESYS_CLIENT_SECRET!,
  }),
});

const allQueues = await collectAll(
  paginateByPageNumber((pageNumber) =>
    client.routing.getRoutingQueues({ query: { pageNumber, pageSize: 100 } }),
  ),
);
```

### 3. Tree-Shakeable Single-Domain Imports

Instead of importing `GenesysCloudClient` (all 87 domains), you can import any single domain directly:

```ts
import { GenesysHttpClient, StaticTokenProvider } from "@mazzitx-ops/genesys-cloud/core";
import { UsersApi } from "@mazzitx-ops/genesys-cloud/domains/users";

const http = new GenesysHttpClient({
  region: "us-east-1",
  tokenProvider: new StaticTokenProvider(accessToken),
});
const usersApi = new UsersApi(http);
const me = await usersApi.getUsersMe();
```

### 4. Running the Example OAuth Web App

```bash
cp .env.example .env
# Edit .env with your Genesys Cloud Code Authorization OAuth client credentials
npm run build
node --env-file=.env dist/examples/web-app-oauth/server.js
```

## Syncing Upstream Definitions & Regenerating TypeScript

```bash
# Re-fetch latest Swagger 2.0 spec from Genesys Cloud into ../gc-swagger/
npm run ingest

# Regenerate all 87 TypeScript domains + 5,130 schemas in src/generated/
npm run generate

# Full refresh + regeneration + strict typecheck
npm run sync
```

## Quick Query Examples (`jq`)

List all categories sorted by operation count:

```bash
jq -r '.categories | sort_by(-.operationCount)[] | "\(.operationCount)\t\(.slug)\t\(.name)"' ../gc-swagger/index.json | head -n 20
```

Find endpoints matching a path pattern and show required permissions & OAuth scopes:

```bash
jq '.endpoints[] | select(.path | test("/users/\\{userId\\}/queues")) | {method, path, operationId, oauthScopes, permissions, apiExplorerUrl}' ../gc-swagger/endpoints.json
```

Look up which category specs define a given schema:

```bash
jq '.schemas["Conversation"]' ../gc-swagger/schemas.json
```
