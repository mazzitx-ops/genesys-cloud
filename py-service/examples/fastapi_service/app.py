"""Example FastAPI backend service backed by AsyncGenesysCloudClient.

Run locally:
    cd py-service
    cp .env.example .env   # fill in Client Credentials OAuth values
    pip install -e ".[service]"
    uvicorn examples.fastapi_service.app:app --reload --port 8000
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
import os
from typing import Any

from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse

from genesys_cloud import (
    DOMAIN_ACCESS_MANIFEST,
    AsyncGenesysCloudClient,
    GenesysApiError,
    async_collect_all,
    async_paginate_by_page_number,
)


def create_app(genesys_client: AsyncGenesysCloudClient | None = None) -> FastAPI:
    """Create the FastAPI application.

    Accepts an optional pre-configured `AsyncGenesysCloudClient` for testing
    or custom dependency injection.
    """

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        owns_client = genesys_client is None
        if genesys_client is not None:
            client = genesys_client
        else:
            region = os.environ.get("GENESYS_REGION", "us-east-1")
            client_id = os.environ.get("GENESYS_CLIENT_ID", "")
            client_secret = os.environ.get("GENESYS_CLIENT_SECRET", "")
            if not client_id or not client_secret:
                raise RuntimeError(
                    "GENESYS_CLIENT_ID and GENESYS_CLIENT_SECRET must be set in the environment."
                )
            client = AsyncGenesysCloudClient.from_client_credentials(
                region=region,
                client_id=client_id,
                client_secret=client_secret,
                timeout=float(os.environ.get("GENESYS_TIMEOUT_S", "30")),
                max_retries=int(os.environ.get("GENESYS_MAX_RETRIES", "3")),
            )

        application.state.genesys = client
        try:
            yield
        finally:
            if owns_client:
                await client.aclose()

    application = FastAPI(
        title="Genesys Cloud Backend Service",
        version="0.1.0",
        lifespan=lifespan,
    )

    @application.exception_handler(GenesysApiError)
    async def handle_genesys_error(_request: Request, exc: GenesysApiError) -> JSONResponse:
        status = exc.status_code if 400 <= exc.status_code < 600 else 502
        return JSONResponse(
            status_code=status,
            content={
                "error": exc.code or "genesys_api_error",
                "message": str(exc),
                "correlation_id": exc.correlation_id,
                "context_id": exc.context_id,
            },
        )

    def _client(request: Request) -> AsyncGenesysCloudClient:
        return request.app.state.genesys

    @application.get("/health")
    async def health(request: Request) -> dict[str, Any]:
        client = _client(request)
        return {
            "status": "ok",
            "region": client.http.region.key,
            "api_base_url": client.http.region.api_base_url,
            "domains": len(DOMAIN_ACCESS_MANIFEST),
        }

    @application.get("/api/organization")
    async def get_organization(request: Request) -> Any:
        return await _client(request).organization.get_organizations_me()

    @application.get("/api/queues")
    async def list_queues(
        request: Request,
        page_size: int = Query(default=100, ge=1, le=500),
        max_pages: int = Query(default=10, ge=1, le=50),
    ) -> dict[str, Any]:
        client = _client(request)
        queues = await async_collect_all(
            async_paginate_by_page_number(
                lambda page: client.routing.get_routing_queues(
                    query={"pageNumber": page, "pageSize": page_size}
                ),
                max_pages=max_pages,
            )
        )
        return {"count": len(queues), "queues": queues}

    @application.get("/api/users/{user_id}")
    async def get_user(
        request: Request,
        user_id: str,
        expand: list[str] | None = Query(default=None),
    ) -> Any:
        query = {"expand": expand} if expand else None
        return await _client(request).users.get_user(user_id=user_id, query=query)

    @application.post("/api/analytics/conversations")
    async def query_conversations(request: Request, payload: dict[str, Any]) -> Any:
        return await _client(request).analytics.post_analytics_conversations_details_query(
            body=payload
        )

    return application


app = create_app()
