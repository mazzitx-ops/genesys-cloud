from __future__ import annotations

import asyncio
import base64
from typing import Any

from fastapi.testclient import TestClient
import httpx
import pytest

from examples.fastapi_service.app import create_app
from genesys_cloud import (
    DOMAIN_ACCESS_MANIFEST,
    AsyncClientCredentialsTokenProvider,
    AsyncGenesysCloudClient,
    AsyncGenesysHttpClient,
    AsyncStaticTokenProvider,
    ClientCredentialsTokenProvider,
    GenesysApiError,
    GenesysCloudClient,
    GenesysHttpClient,
    StaticTokenProvider,
    async_collect_all,
    async_download_signed_url,
    async_paginate_by_after,
    async_paginate_by_cursor,
    async_paginate_by_next_uri,
    async_paginate_by_page_number,
    async_poll_job,
    download_signed_url,
    get_required_permissions_for_domains,
    get_required_scopes_for_domains,
    paginate_by_after,
    paginate_by_cursor,
    paginate_by_next_uri,
    paginate_by_page_number,
    poll_job,
    resolve_genesys_region,
)


def test_region_resolution() -> None:
    us_east = resolve_genesys_region("us-east-1")
    assert us_east.api_base_url == "https://api.mypurecloud.com"
    assert us_east.login_base_url == "https://login.mypurecloud.com"

    us_west = resolve_genesys_region("usw2.pure.cloud")
    assert us_west.key == "us-west-2"
    assert us_west.api_base_url == "https://api.usw2.pure.cloud"

    eu_west = resolve_genesys_region("https://api.mypurecloud.ie/")
    assert eu_west.key == "eu-west-1"
    assert eu_west.login_base_url == "https://login.mypurecloud.ie"


def test_sync_client_credentials_caching_and_invalidation() -> None:
    calls = 0
    seen_auth = ""

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls, seen_auth
        calls += 1
        assert str(request.url) == "https://login.mypurecloud.com/oauth/token"
        seen_auth = request.headers["authorization"]
        return httpx.Response(200, json={"access_token": f"tok-{calls}", "expires_in": 3600})

    with httpx.Client(transport=httpx.MockTransport(handler)) as raw_client:
        provider = ClientCredentialsTokenProvider(
            region="us-east-1",
            client_id="cid-1",
            client_secret="sec-1",
            http_client=raw_client,
        )
        assert provider.get_access_token() == "tok-1"
        assert provider.get_access_token() == "tok-1"
        assert calls == 1

        expected_basic = base64.b64encode(b"cid-1:sec-1").decode("ascii")
        assert seen_auth == f"Basic {expected_basic}"

        provider.invalidate()
        assert provider.get_access_token() == "tok-2"
        assert calls == 2


def test_async_client_credentials_single_flight() -> None:
    async def run() -> None:
        calls = 0

        async def handler(request: httpx.Request) -> httpx.Response:
            nonlocal calls
            calls += 1
            await asyncio.sleep(0.02)
            return httpx.Response(200, json={"access_token": f"async-tok-{calls}", "expires_in": 3600})

        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as raw_client:
            provider = AsyncClientCredentialsTokenProvider(
                region="eu-west-1",
                client_id="cid",
                client_secret="sec",
                http_client=raw_client,
            )
            tokens = await asyncio.gather(*(provider.get_access_token() for _ in range(5)))
            assert tokens == ["async-tok-1"] * 5
            assert calls == 1

    asyncio.run(run())


def test_sync_http_retries_429_401_and_serialization() -> None:
    seen_requests: list[httpx.Request] = []
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        seen_requests.append(request)
        if request.url.path == "/api/v2/users/me":
            attempts += 1
            if attempts == 1:
                return httpx.Response(
                    429,
                    headers={"retry-after": "0.01", "inin-correlation-id": "corr-429"},
                    json={"message": "Rate limited", "code": "too.many.requests"},
                )
            return httpx.Response(200, json={"id": "u-1", "name": "Ada"})
        if request.url.path.startswith("/api/v2/users/"):
            return httpx.Response(200, json={"id": "u-2"})
        if request.url.path == "/api/v2/scim/users":
            return httpx.Response(200, json={"Resources": []})
        return httpx.Response(
            403,
            headers={"inin-correlation-id": "corr-403"},
            json={"message": "Forbidden", "code": "forbidden", "contextId": "ctx-7"},
        )

    with httpx.Client(transport=httpx.MockTransport(handler)) as raw_client:
        http = GenesysHttpClient(
            region="us-east-1",
            token_provider=StaticTokenProvider("tok-sync"),
            base_retry_delay_s=0.005,
            http_client=raw_client,
        )
        client = GenesysCloudClient(http)

        # 429 retry honoring Retry-After
        me = client.users.get_users_me()
        assert me["id"] == "u-1"
        assert attempts == 2
        assert client.users is client.users  # lazy property caches instance

        # Path param encoding + multi query serialization
        client.users.get_user(user_id="user/with space", query={"expand": ["skills", "presence"]})
        user_req = seen_requests[-1]
        assert str(user_req.url) == (
            "https://api.mypurecloud.com/api/v2/users/user%2Fwith%20space?expand=skills&expand=presence"
        )
        assert user_req.headers["authorization"] == "Bearer tok-sync"

        # SCIM accept header
        client.scim.get_scim_users(query={"count": 5})
        scim_req = seen_requests[-1]
        assert scim_req.headers["accept"] == "application/scim+json"
        assert str(scim_req.url) == "https://api.mypurecloud.com/api/v2/scim/users?count=5"

        # Structured GenesysApiError with correlation_id & context_id
        with pytest.raises(GenesysApiError) as exc_info:
            client.organization.get_organizations_me()
        assert exc_info.value.status_code == 403
        assert exc_info.value.code == "forbidden"
        assert exc_info.value.correlation_id == "corr-403"
        assert exc_info.value.context_id == "ctx-7"


def test_async_401_refresh_retry() -> None:
    async def run() -> None:
        version = 0
        calls = 0

        class RotatingProvider:
            async def get_access_token(self) -> str:
                return f"tok-v{version}"

            def invalidate(self) -> None:
                nonlocal version
                version += 1

        async def handler(request: httpx.Request) -> httpx.Response:
            nonlocal calls
            calls += 1
            if request.headers["authorization"] == "Bearer tok-v0":
                return httpx.Response(401, json={"message": "Expired"})
            return httpx.Response(200, json={"id": "org-1"})

        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as raw_client:
            http = AsyncGenesysHttpClient(
                region="us-east-1",
                token_provider=RotatingProvider(),
                http_client=raw_client,
            )
            client = AsyncGenesysCloudClient(http)
            org = await client.organization.get_organizations_me()
            assert org["id"] == "org-1"
            assert calls == 2
            assert version == 1

    asyncio.run(run())


def test_sync_and_async_pagination_and_jobs() -> None:
    # Sync pagination
    assert list(
        paginate_by_page_number(
            lambda p: {"entities": [p * 10], "pageNumber": p, "pageCount": 3}
        )
    ) == [10, 20, 30]

    assert list(
        paginate_by_cursor(
            lambda c: {"entities": ["a"], "cursor": "c2"}
            if c is None
            else {"entities": ["b"]}
        )
    ) == ["a", "b"]

    assert list(
        paginate_by_after(
            lambda a: {"entities": [1], "after": "k1"} if a is None else {"entities": [2]}
        )
    ) == [1, 2]

    def next_uri_handler(request: httpx.Request) -> httpx.Response:
        assert request.url.query == b"pageNumber=2"
        return httpx.Response(200, json={"entities": ["second"]})

    with httpx.Client(transport=httpx.MockTransport(next_uri_handler)) as raw_client:
        http = GenesysHttpClient(
            region="us-east-1",
            token_provider=StaticTokenProvider("tok"),
            http_client=raw_client,
        )
        items = list(
            paginate_by_next_uri(
                http, {"entities": ["first"], "nextUri": "/api/v2/routing/queues?pageNumber=2"}
            )
        )
        assert items == ["first", "second"]

    # Sync job polling & signed download without Authorization
    states = iter(["PENDING", "FULFILLED"])
    result = poll_job(lambda: {"id": "j1", "state": next(states)}, interval_s=0.005)
    assert result["state"] == "FULFILLED"

    with pytest.raises(RuntimeError):
        poll_job(lambda: {"id": "j2", "state": "FAILED"}, interval_s=0.005)

    def s3_handler(request: httpx.Request) -> httpx.Response:
        assert "authorization" not in request.headers
        return httpx.Response(200, content=b"col1,col2\n1,2\n")

    with httpx.Client(transport=httpx.MockTransport(s3_handler)) as raw_s3:
        content = download_signed_url("https://s3.example.com/export?sig=xyz", http_client=raw_s3)
        assert content == b"col1,col2\n1,2\n"

    # Async pagination & jobs
    async def run_async() -> None:
        async def fetch_page(p: int) -> dict[str, Any]:
            return {"entities": [p], "pageNumber": p, "pageCount": 2}

        assert await async_collect_all(async_paginate_by_page_number(fetch_page)) == [1, 2]

        async def fetch_cursor(c: str | None) -> dict[str, Any]:
            return {"entities": ["x"], "cursor": "next"} if c is None else {"entities": ["y"]}

        assert await async_collect_all(async_paginate_by_cursor(fetch_cursor)) == ["x", "y"]

        async def fetch_after(a: str | None) -> dict[str, Any]:
            return {"entities": [10], "after": "a2"} if a is None else {"entities": [20]}

        assert await async_collect_all(async_paginate_by_after(fetch_after)) == [10, 20]

        async def async_next_handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, json={"entities": ["p2"]})

        async with httpx.AsyncClient(transport=httpx.MockTransport(async_next_handler)) as raw_ac:
            ahttp = AsyncGenesysHttpClient(
                region="us-east-1",
                token_provider=AsyncStaticTokenProvider("tok"),
                http_client=raw_ac,
            )
            assert await async_collect_all(
                async_paginate_by_next_uri(
                    ahttp, {"entities": ["p1"], "nextUri": "/api/v2/routing/queues?pageNumber=2"}
                )
            ) == ["p1", "p2"]

        astates = iter(["RUNNING", "COMPLETED"])

        async def fetch_job() -> dict[str, str]:
            return {"id": "aj1", "state": next(astates)}

        ajob = await async_poll_job(fetch_job, interval_s=0.005)
        assert ajob["state"] == "COMPLETED"

        async def async_s3_handler(request: httpx.Request) -> httpx.Response:
            assert "authorization" not in request.headers
            return httpx.Response(200, content=b"ok")

        async with httpx.AsyncClient(transport=httpx.MockTransport(async_s3_handler)) as raw_as3:
            assert (
                await async_download_signed_url(
                    "https://s3.example.com/signed", http_client=raw_as3
                )
                == b"ok"
            )

    asyncio.run(run_async())


def test_access_manifest_and_fastapi_backend_service() -> None:
    assert len(DOMAIN_ACCESS_MANIFEST) == 87

    ro_scopes = get_required_scopes_for_domains(["users", "routing"], readonly_only=True)
    assert "users:readonly" in ro_scopes
    assert "routing:readonly" in ro_scopes
    assert all(s.endswith(":readonly") for s in ro_scopes)
    assert len(get_required_permissions_for_domains(["users"])) > 0

    async def mock_api(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/v2/organizations/me":
            return httpx.Response(200, json={"id": "org-123", "name": "Acme Corp"})
        if request.url.path == "/api/v2/routing/queues":
            page = int(request.url.params.get("pageNumber", "1"))
            if page == 1:
                return httpx.Response(
                    200, json={"entities": [{"id": "q1"}], "pageNumber": 1, "pageCount": 2}
                )
            return httpx.Response(
                200, json={"entities": [{"id": "q2"}], "pageNumber": 2, "pageCount": 2}
            )
        if request.url.path == "/api/v2/users/u-99":
            return httpx.Response(200, json={"id": "u-99", "name": "Grace Hopper"})
        return httpx.Response(
            404,
            headers={"inin-correlation-id": "corr-404"},
            json={"message": "User not found", "code": "not.found"},
        )

    raw_async = httpx.AsyncClient(transport=httpx.MockTransport(mock_api))
    gc_client = AsyncGenesysCloudClient(
        AsyncGenesysHttpClient(
            region="us-east-1",
            token_provider=AsyncStaticTokenProvider("service-token"),
            http_client=raw_async,
        )
    )

    app = create_app(genesys_client=gc_client)
    with TestClient(app) as client:
        health = client.get("/health")
        assert health.status_code == 200
        assert health.json()["domains"] == 87

        org = client.get("/api/organization")
        assert org.status_code == 200
        assert org.json()["name"] == "Acme Corp"

        queues = client.get("/api/queues")
        assert queues.status_code == 200
        assert queues.json() == {"count": 2, "queues": [{"id": "q1"}, {"id": "q2"}]}

        user = client.get("/api/users/u-99?expand=presence")
        assert user.status_code == 200
        assert user.json()["name"] == "Grace Hopper"

        missing = client.get("/api/users/does-not-exist")
        assert missing.status_code == 404
        assert missing.json()["correlation_id"] == "corr-404"
        assert missing.json()["error"] == "not.found"

    asyncio.run(raw_async.aclose())
