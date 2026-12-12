"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Process Automation (process-automation) — 13 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ProcessAutomationApi:
    """Synchronous Process Automation API (13 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_processautomation_scheduledtriggers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTriggerEntityListing:
        """Retrieves all scheduled triggers, optionally filtered by query parameters.

        GET /api/v2/processautomation/scheduledtriggers
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize, enabled
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/processautomation/scheduledtriggers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_processautomation_scheduledtriggers(
        self,
        *,
        body: _schemas.CreateScheduledTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Create a scheduled Trigger

        POST /api/v2/processautomation/scheduledtriggers
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-scheduledtriggers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/processautomation/scheduledtriggers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Retrieve a single Scheduled Trigger matching id

        GET /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            headers=headers,
            timeout=timeout,
        )

    def put_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        body: _schemas.UpdateScheduledTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Update a Scheduled Trigger

        PUT /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Scheduled Trigger

        DELETE /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            headers=headers,
            timeout=timeout,
        )

    def get_processautomation_triggers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TriggerEntityListing:
        """Retrieves all triggers, optionally filtered by query parameters.

        GET /api/v2/processautomation/triggers
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize, topicName, enabled, hasDelayBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_processautomation_triggers(
        self,
        *,
        body: _schemas.CreateTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Create a Trigger

        POST /api/v2/processautomation/triggers
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_processautomation_triggers_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicCursorEntityListing:
        """Get topics available for organization

        GET /api/v2/processautomation/triggers/topics
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers-topics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers/topics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_processautomation_triggers_topic_test(
        self,
        *,
        topic_name: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestModeEventResults:
        """Test the matching of all organization Triggers on given topic using provided event body

        POST /api/v2/processautomation/triggers/topics/{topicName}/test
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:test
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers-topics--topicName--test
        """
        return self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers/topics/{topicName}/test',
            path_params={'topicName': topic_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Retrieve a single Trigger matching id

        GET /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers--triggerId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            headers=headers,
            timeout=timeout,
        )

    def put_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        body: _schemas.UpdateTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Update a Trigger

        PUT /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-triggers--triggerId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Trigger

        DELETE /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-triggers--triggerId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            headers=headers,
            timeout=timeout,
        )

    def post_processautomation_trigger_test(
        self,
        *,
        trigger_id: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestModeResults:
        """Test the matching of a Trigger based on provided event body

        POST /api/v2/processautomation/triggers/{triggerId}/test
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:test
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers--triggerId--test
        """
        return self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers/{triggerId}/test',
            path_params={'triggerId': trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncProcessAutomationApi:
    """Asynchronous Process Automation API (13 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_processautomation_scheduledtriggers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTriggerEntityListing:
        """Retrieves all scheduled triggers, optionally filtered by query parameters.

        GET /api/v2/processautomation/scheduledtriggers
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize, enabled
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/processautomation/scheduledtriggers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_processautomation_scheduledtriggers(
        self,
        *,
        body: _schemas.CreateScheduledTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Create a scheduled Trigger

        POST /api/v2/processautomation/scheduledtriggers
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-scheduledtriggers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/processautomation/scheduledtriggers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Retrieve a single Scheduled Trigger matching id

        GET /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        body: _schemas.UpdateScheduledTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduledTrigger:
        """Update a Scheduled Trigger

        PUT /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_processautomation_scheduledtrigger(
        self,
        *,
        scheduled_trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Scheduled Trigger

        DELETE /api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-scheduledtriggers--scheduledTriggerId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/processautomation/scheduledtriggers/{scheduledTriggerId}',
            path_params={'scheduledTriggerId': scheduled_trigger_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_processautomation_triggers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TriggerEntityListing:
        """Retrieves all triggers, optionally filtered by query parameters.

        GET /api/v2/processautomation/triggers
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize, topicName, enabled, hasDelayBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_processautomation_triggers(
        self,
        *,
        body: _schemas.CreateTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Create a Trigger

        POST /api/v2/processautomation/triggers
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_processautomation_triggers_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicCursorEntityListing:
        """Get topics available for organization

        GET /api/v2/processautomation/triggers/topics
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers-topics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers/topics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_processautomation_triggers_topic_test(
        self,
        *,
        topic_name: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestModeEventResults:
        """Test the matching of all organization Triggers on given topic using provided event body

        POST /api/v2/processautomation/triggers/topics/{topicName}/test
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:test
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers-topics--topicName--test
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers/topics/{topicName}/test',
            path_params={'topicName': topic_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Retrieve a single Trigger matching id

        GET /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation, process-automation:readonly
        Permissions (ANY): processautomation:trigger:edit, processautomation:trigger:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-processautomation-triggers--triggerId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        body: _schemas.UpdateTriggerRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trigger:
        """Update a Trigger

        PUT /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-processautomation-triggers--triggerId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_processautomation_trigger(
        self,
        *,
        trigger_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Trigger

        DELETE /api/v2/processautomation/triggers/{triggerId}
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-processautomation-triggers--triggerId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/processautomation/triggers/{triggerId}',
            path_params={'triggerId': trigger_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_processautomation_trigger_test(
        self,
        *,
        trigger_id: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestModeResults:
        """Test the matching of a Trigger based on provided event body

        POST /api/v2/processautomation/triggers/{triggerId}/test
        OAuth Scopes: process-automation
        Permissions (ANY): processautomation:trigger:test
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-processautomation-triggers--triggerId--test
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/processautomation/triggers/{triggerId}/test',
            path_params={'triggerId': trigger_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ProcessAutomationApi', 'AsyncProcessAutomationApi']
