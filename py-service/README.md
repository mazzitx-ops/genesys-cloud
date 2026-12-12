# Genesys Cloud Public API v2 — Python Backend Service Library

Typed **synchronous and asynchronous** Python 3.11+ client library covering **all 87 Genesys Cloud Public API v2 domains** (`3,528` sync + `3,528` async methods and `5,130` `TypedDict` schemas), generated directly from `../gc-swagger/`.

Built on `httpx` with connection pooling, Client Credentials single-flight OAuth token caching, automatic `401` refresh-retry, `429` `Retry-After` backoff, pagination iterators, async job polling, and a ready-to-run FastAPI backend service example.

## Layout

```text
genesys-cloud/
├── gc-swagger/
│   ├── metadata.json, index.json, endpoints.json, schemas.json, categories/*.json
│   └── scripts/
│       ├── ingest.py              # Sync Swagger 2.0 definitions from Genesys Cloud
│       └── generate_py.py         # Regenerate py-service/src/genesys_cloud/generated/
└── py-service/
    ├── pyproject.toml
    ├── .env.example
    ├── src/genesys_cloud/
    │   ├── core/
    │   │   ├── regions.py         # Multi-region login/api URL resolver
    │   │   ├── auth.py            # Thread-safe & asyncio-safe Client Credentials & static token providers
    │   │   ├── client.py          # GenesysHttpClient (sync) & AsyncGenesysHttpClient (async)
    │   │   ├── pagination.py      # Sync + async iterators (pageNumber, cursor, after, nextUri)
    │   │   ├── jobs.py            # Sync + async /jobs pollers & pre-signed S3 download helpers
    │   │   └── errors.py          # GenesysApiError (with correlation_id) & GenesysOAuthError
    │   └── generated/
    │       ├── schemas.py         # All 5,130 referenced Swagger schemas as TypedDicts
    │       ├── client.py          # GenesysCloudClient & AsyncGenesysCloudClient (all 87 domains)
    │       ├── access.py          # Least-privilege OAuth scope & permission helpers
    │       └── domains/<slug>.py  # 87 domain modules (sync + async API classes)
    ├── examples/fastapi_service/
    │   └── app.py                 # FastAPI backend service with lifespan-managed pooled client
    └── tests/
        └── test_library.py        # pytest suite using httpx.MockTransport
```

## Quick Start

```bash
cd py-service
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

### 1. Async Backend Service (FastAPI / asyncio)

```python
from genesys_cloud import (
    AsyncGenesysCloudClient,
    async_collect_all,
    async_paginate_by_page_number,
)

async with AsyncGenesysCloudClient.from_client_credentials(
    region="us-east-1",
    client_id=os.environ["GENESYS_CLIENT_ID"],
    client_secret=os.environ["GENESYS_CLIENT_SECRET"],
) as client:
    org = await client.organization.get_organizations_me()
    queues = await async_collect_all(
        async_paginate_by_page_number(
            lambda page: client.routing.get_routing_queues(
                query={"pageNumber": page, "pageSize": 100}
            )
        )
    )
```

### 2. Synchronous Backend Worker / Script (Flask / Django / Celery)

```python
from genesys_cloud import GenesysCloudClient, paginate_by_page_number

with GenesysCloudClient.from_client_credentials(
    region="us-west-2",
    client_id=os.environ["GENESYS_CLIENT_ID"],
    client_secret=os.environ["GENESYS_CLIENT_SECRET"],
) as client:
    for user in paginate_by_page_number(
        lambda page: client.users.get_users(query={"pageNumber": page, "pageSize": 100})
    ):
        print(user["id"], user.get("name"))
```

### 3. Least-Privilege OAuth Scopes & Permissions

```python
from genesys_cloud import (
    get_required_permissions_for_domains,
    get_required_scopes_for_domains,
)

scopes = get_required_scopes_for_domains(["users", "routing", "analytics"], readonly_only=True)
permissions = get_required_permissions_for_domains(["users", "routing"])
```

### 4. Running the Example FastAPI Backend Service

```bash
cp .env.example .env
# Edit .env with your Genesys Cloud Client Credentials OAuth client
set -a && source .env && set +a
uvicorn examples.fastapi_service.app:app --reload --port 8000
```

## Syncing Upstream Definitions & Regenerating Python Code

```bash
# Re-fetch latest Swagger 2.0 spec into ../gc-swagger/
python3 ../gc-swagger/scripts/ingest.py

# Regenerate all 87 Python domains + 5,130 schemas into src/genesys_cloud/generated/
python3 ../gc-swagger/scripts/generate_py.py
```
