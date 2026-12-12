"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Alerting (alerting) — 15 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AlertingApi:
    """Synchronous Alerting API (15 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def patch_alerting_alerts_all(
        self,
        *,
        body: _schemas.CommonAllAlertUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Updates all alerts

        PATCH /api/v2/alerting/alerts/all
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-all
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/all',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_alerting_alerts_all(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete all alerts for the user

        DELETE /api/v2/alerting/alerts/all
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts-all
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/alerting/alerts/all',
            headers=headers,
            timeout=timeout,
        )

    def patch_alerting_alerts_bulk(
        self,
        *,
        body: _schemas.CommonAlertBulkUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk alert updates

        PATCH /api/v2/alerting/alerts/bulk
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_alerting_alerts_query(
        self,
        *,
        body: _schemas.GetAlertQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertListing:
        """Gets a paged list of alerts. The max page size is 50

        POST /api/v2/alerting/alerts/query
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:alert:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-alerts-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/alerting/alerts/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_alerting_alert(
        self,
        *,
        alert_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonAlert:
        """Get an alert

        GET /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:alert:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-alerts--alertId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            headers=headers,
            timeout=timeout,
        )

    def put_alerting_alert(
        self,
        *,
        alert_id: str,
        body: _schemas.AlertingUnreadStatus | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertingUnreadStatus:
        """Update an alert read status

        PUT /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-alerts--alertId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_alerting_alert(
        self,
        *,
        alert_id: str,
        body: _schemas.AlertRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonAlert:
        """Allows an entity to mute/snooze an alert, update the unread status of the alert, or close an alert.

        PATCH /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts--alertId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_alerting_alert(
        self,
        *,
        alert_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an alert

        DELETE /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts--alertId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            headers=headers,
            timeout=timeout,
        )

    def post_alerting_rules(
        self,
        *,
        body: _schemas.CommonRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Create a Rule.

        POST /api/v2/alerting/rules
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/alerting/rules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_alerting_rules_bulk(
        self,
        *,
        body: _schemas.CommonRuleBulkUpdateNotificationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk update of notification lists

        PATCH /api/v2/alerting/rules/bulk
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-rules-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/alerting/rules/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_alerting_rules_bulk_remove(
        self,
        *,
        body: _schemas.CommonRuleBulkDeleteRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk remove rules

        POST /api/v2/alerting/rules/bulk/remove
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/alerting/rules/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_alerting_rules_query(
        self,
        *,
        body: _schemas.GetRulesQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRuleContainer:
        """Get a paged list of rules.  The max size of the page is 50 items.

        POST /api/v2/alerting/rules/query
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/alerting/rules/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_alerting_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Get a rule.

        GET /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-rules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def put_alerting_rule(
        self,
        *,
        rule_id: str,
        body: _schemas.ModifiableRuleProperties | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Update a rule

        PUT /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-rules--ruleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_alerting_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule.

        DELETE /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-rules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncAlertingApi:
    """Asynchronous Alerting API (15 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def patch_alerting_alerts_all(
        self,
        *,
        body: _schemas.CommonAllAlertUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Updates all alerts

        PATCH /api/v2/alerting/alerts/all
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-all
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/all',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_alerting_alerts_all(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete all alerts for the user

        DELETE /api/v2/alerting/alerts/all
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts-all
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/alerting/alerts/all',
            headers=headers,
            timeout=timeout,
        )

    async def patch_alerting_alerts_bulk(
        self,
        *,
        body: _schemas.CommonAlertBulkUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk alert updates

        PATCH /api/v2/alerting/alerts/bulk
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_alerting_alerts_query(
        self,
        *,
        body: _schemas.GetAlertQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertListing:
        """Gets a paged list of alerts. The max page size is 50

        POST /api/v2/alerting/alerts/query
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:alert:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-alerts-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/alerting/alerts/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_alerting_alert(
        self,
        *,
        alert_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonAlert:
        """Get an alert

        GET /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:alert:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-alerts--alertId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_alerting_alert(
        self,
        *,
        alert_id: str,
        body: _schemas.AlertingUnreadStatus | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertingUnreadStatus:
        """Update an alert read status

        PUT /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-alerts--alertId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_alerting_alert(
        self,
        *,
        alert_id: str,
        body: _schemas.AlertRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonAlert:
        """Allows an entity to mute/snooze an alert, update the unread status of the alert, or close an alert.

        PATCH /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-alerts--alertId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_alerting_alert(
        self,
        *,
        alert_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an alert

        DELETE /api/v2/alerting/alerts/{alertId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:alert:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-alerts--alertId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/alerting/alerts/{alertId}',
            path_params={'alertId': alert_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_alerting_rules(
        self,
        *,
        body: _schemas.CommonRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Create a Rule.

        POST /api/v2/alerting/rules
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/alerting/rules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_alerting_rules_bulk(
        self,
        *,
        body: _schemas.CommonRuleBulkUpdateNotificationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk update of notification lists

        PATCH /api/v2/alerting/rules/bulk
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-alerting-rules-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/alerting/rules/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_alerting_rules_bulk_remove(
        self,
        *,
        body: _schemas.CommonRuleBulkDeleteRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk remove rules

        POST /api/v2/alerting/rules/bulk/remove
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/alerting/rules/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_alerting_rules_query(
        self,
        *,
        body: _schemas.GetRulesQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRuleContainer:
        """Get a paged list of rules.  The max size of the page is 50 items.

        POST /api/v2/alerting/rules/query
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-alerting-rules-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/alerting/rules/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_alerting_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Get a rule.

        GET /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting, alerting:readonly
        Permissions (ALL): alerting:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-alerting-rules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_alerting_rule(
        self,
        *,
        rule_id: str,
        body: _schemas.ModifiableRuleProperties | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonRule:
        """Update a rule

        PUT /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-alerting-rules--ruleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_alerting_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule.

        DELETE /api/v2/alerting/rules/{ruleId}
        OAuth Scopes: alerting
        Permissions (ALL): alerting:rule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-alerting-rules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/alerting/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AlertingApi', 'AsyncAlertingApi']
