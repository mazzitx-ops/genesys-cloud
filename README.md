# Genesys Cloud Public API v2 Definitions

Structured, version-controlled ingestion of the official **Genesys Cloud Platform API v2** (Swagger 2.0) definitions powering the [Genesys Cloud API Explorer](https://developer.genesys.cloud/devapps/api-explorer).

Instead of storing a single monolithic ~24 MB JSON file, the specification is split into self-contained per-category Swagger 2.0 files accompanied by searchable master indexes and a zero-dependency sync script.

## Snapshot Summary

| Metric | Value |
| --- | --- |
| Source Endpoint | `https://api.mypurecloud.com/api/v2/docs/swagger` |
| Upstream Last-Modified | `Tue, 08 Dec 2026 04:14:10 GMT` |
| Specification Format | Swagger 2.0 (`api.mypurecloud.com`) |
| Active API Categories | 87 |
| Unique Paths | 2,298 |
| Unique Operations | 3,369 (121 deprecated, 158 multi-tag) |
| Schema Definitions | 5,287 (5,130 referenced, 157 unreferenced) |
| OAuth Scopes | 133 |
| Required Permissions | 1,531 |

See `api/v2/metadata.json` for full provenance (resolved URL, ETag, SHA-256 checksum, security definitions, and unused declared tags).

## Repository Layout

```text
.
├── scripts/
│   └── ingest.py                # Zero-dependency Python 3 ingestion/sync script
└── api/
    └── v2/
        ├── metadata.json        # Source provenance, Swagger top-level metadata, and stats
        ├── index.json           # Master catalog of all 87 categories, counts, scopes, and permissions
        ├── endpoints.json       # Flat index of all 3,369 operations with API Explorer deep links
        ├── schemas.json         # Cross-reference mapping all 5,287 definitions to category files
        └── categories/
            └── <category>.json  # 87 self-contained Swagger 2.0 specs (transitive schema closure)
```

### Design Notes

- **Self-contained category specs**: Each file in `api/v2/categories/<slug>.json` is a valid Swagger 2.0 document containing only that category's paths/operations, its used `securityDefinitions`, and the exact transitive closure of all referenced `#/definitions/*` schemas (verified to have zero dangling `$ref`s).
- **Multi-tag operations**: Operations tagged under multiple categories appear in each corresponding category spec (matching API Explorer), while `api/v2/endpoints.json` lists each `(method, path)` once with its full `tags` and `categoryFiles` arrays.
- **Deterministic output**: Re-running `scripts/ingest.py` against an unchanged upstream spec produces zero diff.

## Refreshing Definitions

Requires Python 3.10+ (standard library only, no third-party packages):

```bash
python3 scripts/ingest.py
```

Optional arguments:

```bash
# Ingest from a local Swagger 2.0 JSON file
python3 scripts/ingest.py --source /path/to/publicapi-v2-latest.json

# Write output to a custom directory
python3 scripts/ingest.py --output-dir ./custom/api/v2
```

## Quick Query Examples (`jq`)

List all categories sorted by operation count:

```bash
jq -r '.categories | sort_by(-.operationCount)[] | "\(.operationCount)\t\(.slug)\t\(.name)"' api/v2/index.json | head -n 20
```

Find endpoints matching a path pattern and show required permissions & OAuth scopes:

```bash
jq '.endpoints[] | select(.path | test("/users/\\{userId\\}/queues")) | {method, path, operationId, oauthScopes, permissions, apiExplorerUrl}' api/v2/endpoints.json
```

Look up which category specs define a given schema:

```bash
jq '.schemas["Conversation"]' api/v2/schemas.json
```
