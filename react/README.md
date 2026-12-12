# Genesys Cloud React Analytics & Presence App

React + TypeScript + Vite dashboard consuming [`@mazzitx-ops/genesys-cloud`](../ts-webapp/) via tree-shakeable domain imports (`users`, `analytics`, `presence`, and `core`).

## Features

- **OAuth 2.0 PKCE Login (`loginPKCEGrant`)**: Authenticates directly against Genesys Cloud `/oauth/authorize` & `/oauth/token` with RFC 7636 S256 PKCE, CSRF `state` verification, automatic URL cleanup, and `sessionStorage` token caching.
- **Signed-in User Header**: Fetches `GET /api/v2/users/me` (`UsersApi.getUsersMe`) to display the authenticated user's name, email, and avatar initials.
- **Conversation Analytics**: Queries `POST /api/v2/analytics/conversations/aggregates/query` (`AnalyticsApi.postAnalyticsConversationsAggregatesQuery`) over the selected date interval to display:
  - Chat interactions
  - Total voice calls
  - Abandoned voice calls
  - Answered voice calls
  - Inbound voice interactions
  - Outbound voice interactions
- **Select Agent Dropdown**: Loads active users via `GET /api/v2/users` (`UsersApi.getUsers` + `paginateByPageNumber`).
- **Agent Presence Detail Rows**: Queries `POST /api/v2/analytics/users/details/query` (`AnalyticsApi.postAnalyticsUsersDetailsQuery`) over the same date interval for the selected agent, resolving organization presence labels via `PresenceApi.getPresenceDefinitions`.

## Quick Start

1. Build the local TypeScript library once (if `ts-webapp/dist` has not been built yet):

```bash
cd ../ts-webapp
npm install && npm run build
```

2. Configure your Genesys Cloud **Code Authorization (PKCE)** OAuth client (optional — you can also enter your Client ID in the login form or click **Preview with Sample Data**):

```bash
cd ../react
cp .env.example .env
# Set VITE_GENESYS_REGION, VITE_GENESYS_CLIENT_ID, and VITE_GENESYS_REDIRECT_URI
```

Required OAuth scopes: `users:readonly analytics:readonly presence:readonly`.

3. Install & run the Vite dev server:

```bash
npm install
npm run dev
```

4. Typecheck & build production bundle:

```bash
npm run build
```
