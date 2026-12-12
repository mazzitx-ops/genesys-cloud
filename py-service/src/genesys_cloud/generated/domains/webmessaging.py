"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: WebMessaging (webmessaging) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class WebmessagingApi:
    """Synchronous WebMessaging API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        body: _schemas.PushDeviceInsertRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add a new device information

        POST /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        body: _schemas.PushDeviceUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Edit device information

        PATCH /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete device information

        DELETE /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webmessaging_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebMessagingMessageEntityList:
        """Get the messages for a web messaging session.

        GET /api/v2/webmessaging/messages
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webmessaging-messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webmessaging/messages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncWebmessagingApi:
    """Asynchronous WebMessaging API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        body: _schemas.PushDeviceInsertRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add a new device information

        POST /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        body: _schemas.PushDeviceUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Edit device information

        PATCH /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_webmessaging_deployment_pushdevice(
        self,
        *,
        deployment_id: str,
        token_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete device information

        DELETE /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}',
            path_params={'deploymentId': deployment_id, 'tokenId': token_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webmessaging_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebMessagingMessageEntityList:
        """Get the messages for a web messaging session.

        GET /api/v2/webmessaging/messages
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webmessaging-messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webmessaging/messages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['WebmessagingApi', 'AsyncWebmessagingApi']
