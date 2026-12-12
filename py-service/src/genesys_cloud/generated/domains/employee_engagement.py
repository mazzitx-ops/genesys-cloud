"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Employee Engagement (employee-engagement) — 6 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class EmployeeEngagementApi:
    """Synchronous Employee Engagement API (6 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_employeeengagement_celebrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetCelebrationListing:
        """Get all celebrations

        GET /api/v2/employeeengagement/celebrations
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:celebration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-celebrations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/celebrations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_employeeengagement_celebration(
        self,
        *,
        celebration_id: str,
        body: _schemas.CelebrationStateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set a state for a celebration

        PATCH /api/v2/employeeengagement/celebrations/{celebrationId}
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:celebration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeengagement-celebrations--celebrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/employeeengagement/celebrations/{celebrationId}',
            path_params={'celebrationId': celebration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_employeeengagement_celebration(
        self,
        *,
        celebration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a celebration

        DELETE /api/v2/employeeengagement/celebrations/{celebrationId}
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:celebration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeengagement-celebrations--celebrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/employeeengagement/celebrations/{celebrationId}',
            path_params={'celebrationId': celebration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_employeeengagement_recognitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recognitions:
        """Gets sent recognitions

        GET /api/v2/employeeengagement/recognitions
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:recognition:view
        Query params: direction, recipient, dateStart, dateEnd, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/recognitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_employeeengagement_recognitions(
        self,
        *,
        body: _schemas.CreateRecognition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecognitionBase:
        """Creates a recognition

        POST /api/v2/employeeengagement/recognitions
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:recognition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeengagement-recognitions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/employeeengagement/recognitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_employeeengagement_recognition(
        self,
        *,
        recognition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recognition:
        """Gets a single recognition

        GET /api/v2/employeeengagement/recognitions/{recognitionId}
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:recognition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions--recognitionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/recognitions/{recognitionId}',
            path_params={'recognitionId': recognition_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncEmployeeEngagementApi:
    """Asynchronous Employee Engagement API (6 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_employeeengagement_celebrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetCelebrationListing:
        """Get all celebrations

        GET /api/v2/employeeengagement/celebrations
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:celebration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-celebrations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/celebrations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_employeeengagement_celebration(
        self,
        *,
        celebration_id: str,
        body: _schemas.CelebrationStateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set a state for a celebration

        PATCH /api/v2/employeeengagement/celebrations/{celebrationId}
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:celebration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeengagement-celebrations--celebrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/employeeengagement/celebrations/{celebrationId}',
            path_params={'celebrationId': celebration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_employeeengagement_celebration(
        self,
        *,
        celebration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a celebration

        DELETE /api/v2/employeeengagement/celebrations/{celebrationId}
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:celebration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeengagement-celebrations--celebrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/employeeengagement/celebrations/{celebrationId}',
            path_params={'celebrationId': celebration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_employeeengagement_recognitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recognitions:
        """Gets sent recognitions

        GET /api/v2/employeeengagement/recognitions
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:recognition:view
        Query params: direction, recipient, dateStart, dateEnd, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/recognitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_employeeengagement_recognitions(
        self,
        *,
        body: _schemas.CreateRecognition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecognitionBase:
        """Creates a recognition

        POST /api/v2/employeeengagement/recognitions
        OAuth Scopes: employee-engagement
        Permissions (ANY): engagement:recognition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeengagement-recognitions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/employeeengagement/recognitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_employeeengagement_recognition(
        self,
        *,
        recognition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recognition:
        """Gets a single recognition

        GET /api/v2/employeeengagement/recognitions/{recognitionId}
        OAuth Scopes: employee-engagement, employee-engagement:readonly
        Permissions (ANY): engagement:recognition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions--recognitionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/employeeengagement/recognitions/{recognitionId}',
            path_params={'recognitionId': recognition_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['EmployeeEngagementApi', 'AsyncEmployeeEngagementApi']
