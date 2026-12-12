"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Billing (billing) — 3 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class BillingApi:
    """Synchronous Billing API (3 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_billing_reports_billableusage(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BillingUsageReport:
        """Get a report of the billable license usages

        GET /api/v2/billing/reports/billableusage
        OAuth Scopes: billing:readonly
        Permissions (ANY): billing:subscription:read, billing:subscription:view
        Query params: startDate, endDate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-reports-billableusage
        """
        return self._http.request(
            method='GET',
            path='/api/v2/billing/reports/billableusage',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_billing_trusteebillingoverview_trustor_org_id(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrusteeBillingOverview:
        """Get the billing overview for an organization that is managed by a partner.

        GET /api/v2/billing/trusteebillingoverview/{trustorOrgId}
        OAuth Scopes: billing, billing:readonly
        Permissions (ANY): affiliateOrganization:clientBilling:view
        Query params: billingPeriodIndex
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-trusteebillingoverview--trustorOrgId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/billing/trusteebillingoverview/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_billing_vendorusage_organization(
        self,
        *,
        organization_id: str,
        body: _schemas.MeteredAppUsageCreate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeteredAppUsageCreate:
        """Submit metered app usage data.

        POST /api/v2/billing/vendorusage/organizations/{organizationId}
        OAuth Scopes: billing:readonly
        Permissions (ANY): billing:meteredAppUsage:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-billing-vendorusage-organizations--organizationId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/billing/vendorusage/organizations/{organizationId}',
            path_params={'organizationId': organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncBillingApi:
    """Asynchronous Billing API (3 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_billing_reports_billableusage(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BillingUsageReport:
        """Get a report of the billable license usages

        GET /api/v2/billing/reports/billableusage
        OAuth Scopes: billing:readonly
        Permissions (ANY): billing:subscription:read, billing:subscription:view
        Query params: startDate, endDate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-reports-billableusage
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/billing/reports/billableusage',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_billing_trusteebillingoverview_trustor_org_id(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrusteeBillingOverview:
        """Get the billing overview for an organization that is managed by a partner.

        GET /api/v2/billing/trusteebillingoverview/{trustorOrgId}
        OAuth Scopes: billing, billing:readonly
        Permissions (ANY): affiliateOrganization:clientBilling:view
        Query params: billingPeriodIndex
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-trusteebillingoverview--trustorOrgId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/billing/trusteebillingoverview/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_billing_vendorusage_organization(
        self,
        *,
        organization_id: str,
        body: _schemas.MeteredAppUsageCreate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeteredAppUsageCreate:
        """Submit metered app usage data.

        POST /api/v2/billing/vendorusage/organizations/{organizationId}
        OAuth Scopes: billing:readonly
        Permissions (ANY): billing:meteredAppUsage:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-billing-vendorusage-organizations--organizationId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/billing/vendorusage/organizations/{organizationId}',
            path_params={'organizationId': organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['BillingApi', 'AsyncBillingApi']
