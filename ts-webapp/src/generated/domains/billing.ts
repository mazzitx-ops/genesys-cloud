/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Billing (billing)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Billing_getBillingReportsBillableusageParams {
  query: {
    /** The period start date. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    startDate: string;
    /** The period end date. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    endDate: string;
  };
}

export interface Billing_getBillingTrusteebillingoverviewTrustorOrgIdParams {
  /** The organization ID of the trustor (customer) organization. */
  trustorOrgId: string;
  query?: {
    /** 0 for active period (overview data may change until period closes). 1 for prior completed billing period. 2 for two billing cycles prior, and so on. */
    billingPeriodIndex?: number;
  };
}

export interface Billing_postBillingVendorusageOrganizationParams {
  /** The ID of the customer organization to submit usage for. */
  organizationId: string;
  /** App usage submission detail */
  body?: Schemas.MeteredAppUsageCreate;
}

/**
 * Billing API (3 operations).
 * @see https://developer.genesys.cloud/billing/
 */
export class BillingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a report of the billable license usages
   *
   * Report is of the billable usages (e.g. licenses and devices utilized) for a given period. If response's status is InProgress, wait a few seconds, then try the same request again.
   *
   * `GET /api/v2/billing/reports/billableusage`
   * OAuth Scopes: billing:readonly
   * Permissions (ANY): billing:subscription:read, billing:subscription:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-reports-billableusage
   */
  async getBillingReportsBillableusage(params: Billing_getBillingReportsBillableusageParams, options?: RequestOptions): Promise<Schemas.BillingUsageReport> {
    return this.http.request<Schemas.BillingUsageReport>({
      ...options,
      method: "GET",
      path: "/api/v2/billing/reports/billableusage",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the billing overview for an organization that is managed by a partner.
   *
   * Tax Disclaimer: Prices returned by this API do not include applicable taxes. It is the responsibility of the customer to pay all taxes that are appropriate in their jurisdiction. See the PureCloud API Documentation in the Developer Center for more information about this API: https://developer.mypurecloud.com/api/rest/v2/
   *
   * `GET /api/v2/billing/trusteebillingoverview/{trustorOrgId}`
   * OAuth Scopes: billing, billing:readonly
   * Permissions (ANY): affiliateOrganization:clientBilling:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-billing-trusteebillingoverview--trustorOrgId-
   */
  async getBillingTrusteebillingoverviewTrustorOrgId(params: Billing_getBillingTrusteebillingoverviewTrustorOrgIdParams, options?: RequestOptions): Promise<Schemas.TrusteeBillingOverview> {
    return this.http.request<Schemas.TrusteeBillingOverview>({
      ...options,
      method: "GET",
      path: "/api/v2/billing/trusteebillingoverview/{trustorOrgId}",
      pathParams: { trustorOrgId: params.trustorOrgId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Submit metered app usage data.
   *
   * `POST /api/v2/billing/vendorusage/organizations/{organizationId}`
   * OAuth Scopes: billing:readonly
   * Permissions (ANY): billing:meteredAppUsage:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-billing-vendorusage-organizations--organizationId-
   */
  async postBillingVendorusageOrganization(params: Billing_postBillingVendorusageOrganizationParams, options?: RequestOptions): Promise<Schemas.MeteredAppUsageCreate> {
    return this.http.request<Schemas.MeteredAppUsageCreate>({
      ...options,
      method: "POST",
      path: "/api/v2/billing/vendorusage/organizations/{organizationId}",
      pathParams: { organizationId: params.organizationId },
      body: params.body,
    });
  }

}
