/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Telephony Providers Edge (telephony-providers-edge)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** Filter by site.id */
    "site.id"?: string;
    /** Filter by edgeGroup.id */
    "edgeGroup.id"?: string;
    /** Sort by */
    sortBy?: string;
    /** Filter by managed */
    managed?: boolean;
    /** True to show the cloud media devices in the result. */
    showCloudMedia?: boolean;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesParams {
  /** Edge */
  body: Schemas.Edge;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesAddressvalidationParams {
  /** Address */
  body: Schemas.ValidateAddressRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesAlertablepresencesParams {
  query?: {
    type?: "defaults" | "overrides";
  };
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesAlertablepresencesParams {
  /** Alertable Presences Overrides */
  body: Schemas.AlertablePresences;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesCertificateauthoritiesParams {
  /** CertificateAuthority */
  body: Schemas.DomainCertificateAuthority;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesCertificateauthorityParams {
  /** Certificate ID */
  certificateId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesCertificateauthorityParams {
  /** Certificate ID */
  certificateId: string;
  /** Certificate authority */
  body: Schemas.DomainCertificateAuthority;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesCertificateauthorityParams {
  /** Certificate ID */
  certificateId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Filter by a specific list of ID's */
    id?: string[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesDidpoolsParams {
  /** DID pool */
  body: Schemas.DIDPool;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolsDidsParams {
  query: {
    /** The type of numbers to return. */
    type: "ASSIGNED_AND_UNASSIGNED" | "UNASSIGNED";
    /** Filter by a specific list of DID Pools.  If this is not provided, numbers from all DID Pools will be returned. */
    id?: string[];
    /** A number to filter the results by. */
    numberMatch?: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolParams {
  /** DID pool ID */
  didPoolId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesDidpoolParams {
  /** DID pool ID */
  didPoolId: string;
  /** DID pool */
  body: Schemas.DIDPool;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesDidpoolParams {
  /** DID pool ID */
  didPoolId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesDidsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Filter by phoneNumber */
    phoneNumber?: string;
    /** Filter by the owner of a phone number */
    "owner.id"?: string;
    /** Filter by the DID Pool assignment */
    "didPool.id"?: string;
    /** Filter by a specific list of ID's */
    id?: string[];
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesDidParams {
  /** DID ID */
  didId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Filter by managed */
    managed?: boolean;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesEdgegroupsParams {
  /** EdgeGroup */
  body: Schemas.EdgeGroup;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupParams {
  /** Edge group ID */
  edgeGroupId: string;
  query?: {
    /** Fields to expand in the response */
    expand?: ("phoneTrunkBases" | "edgeTrunkBaseAssignment")[];
  };
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesEdgegroupParams {
  /** Edge group ID */
  edgeGroupId: string;
  /** EdgeGroup */
  body: Schemas.EdgeGroup;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesEdgegroupParams {
  /** Edge group ID */
  edgeGroupId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupEdgetrunkbaseParams {
  /** Edge Group ID */
  edgegroupId: string;
  /** Edge Trunk Base ID */
  edgetrunkbaseId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesEdgegroupEdgetrunkbaseParams {
  /** Edge Group ID */
  edgegroupId: string;
  /** Edge Trunk Base ID */
  edgetrunkbaseId: string;
  /** EdgeTrunkBase */
  body: Schemas.EdgeTrunkBase;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Deprecated, filtering by number not supported */
    number?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesExtensionpoolsParams {
  /** ExtensionPool */
  body: Schemas.ExtensionPool;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolsDivisionviewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** ID of the Extension Pools to filter by. */
    id?: string[];
    /** Name of the Extension Pools to filter by. */
    name?: string;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolParams {
  /** Extension pool ID */
  extensionPoolId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesExtensionpoolParams {
  /** Extension pool ID */
  extensionPoolId: string;
  /** ExtensionPool */
  body: Schemas.ExtensionPool;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesExtensionpoolParams {
  /** Extension pool ID */
  extensionPoolId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Filter by number */
    number?: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionParams {
  /** Extension ID */
  extensionId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLinebasesettingsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Fields to expand in the response, comma-separated */
    expand?: "properties"[];
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLinebasesettingParams {
  /** Line base ID */
  lineBaseId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLinesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** Value by which to sort */
    sortBy?: string;
    /** Fields to expand in the response, comma-separated. The edgeGroup value is deprecated. */
    expand?: ("properties" | "site" | "edgeGroup" | "primaryEdge" | "secondaryEdge" | "edges" | "assignedUser")[];
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLinesTemplateParams {
  query: {
    /** The id of a Line Base Settings object upon which to base this Line */
    lineBaseSettingsId: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLineParams {
  /** Line ID */
  lineId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesLogicalinterfacesParams {
  query: {
    /** Comma separated list of Edge Id's */
    edgeIds: string;
    /** Field to expand in the response */
    expand?: ("externalTrunkBaseAssignments" | "phoneTrunkBaseAssignments")[];
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesMetricsParams {
  query: {
    /** Comma separated list of Edge Id's. Maximum of 100 edge ids allowed. */
    edgeIds: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesOutboundroutesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** Filter by site.id */
    "site.id"?: string;
    /** Filter by externalTrunkBases.ids */
    "externalTrunkBases.ids"?: string;
    /** Sort by */
    sortBy?: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Fields to expand in the response, comma-separated */
    expand?: ("properties" | "lines")[];
    /** Name */
    name?: string;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonebasesettingsParams {
  /** Phone base settings */
  body: Schemas.PhoneBase;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsAvailablemetabasesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsTemplateParams {
  query: {
    /** The id of a metabase object upon which to base this Phone Base Settings */
    phoneMetabaseId: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingParams {
  /** Phone base ID */
  phoneBaseId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesPhonebasesettingParams {
  /** Phone base ID */
  phoneBaseId: string;
  /** Phone base settings */
  body: Schemas.PhoneBase;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesPhonebasesettingParams {
  /** Phone base ID */
  phoneBaseId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** The field to sort by */
    sortBy?: "id" | "name" | "status.operationalStatus" | "secondaryStatus.operationalStatus";
    /** Sort order */
    sortOrder?: string;
    /** Filter by site.id */
    "site.id"?: string;
    /** Filter by webRtcUser.id */
    "webRtcUser.id"?: string;
    /** Filter by phoneBaseSettings.id */
    "phoneBaseSettings.id"?: string;
    /** Filter by lines.loggedInUser.id */
    "lines.loggedInUser.id"?: string;
    /** Filter by lines.defaultForUser.id */
    "lines.defaultForUser.id"?: string;
    /** Filter by phone_hardwareId */
    phone_hardwareId?: string;
    /** Filter by lines.id */
    "lines.id"?: string;
    /** Filter by lines.name */
    "lines.name"?: string;
    /** Name of the Phone to filter by, comma-separated */
    name?: string;
    /** The primary status to filter by */
    "status.operationalStatus"?: string;
    /** The secondary status to filter by */
    "secondaryStatus.operationalStatus"?: string;
    /** Fields to expand in the response, comma-separated */
    expand?: ("properties" | "site" | "status" | "status.primaryEdgesStatus" | "status.secondaryEdgesStatus" | "phoneBaseSettings" | "lines")[];
    /** Fields and properties to get, comma-separated */
    fields?: ("webRtcUser" | "properties.*" | "lines.loggedInUser" | "lines.defaultForUser")[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonesParams {
  /** Phone */
  body: Schemas.Phone;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonesRebootParams {
  /** Phones */
  body: Schemas.PhonesReboot;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonesTemplateParams {
  query: {
    /** The id of a Phone Base Settings object upon which to base this Phone */
    phoneBaseSettingsId: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhoneParams {
  /** Phone ID */
  phoneId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesPhoneParams {
  /** Phone ID */
  phoneId: string;
  /** Phone */
  body: Schemas.Phone;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesPhoneParams {
  /** Phone ID */
  phoneId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesPhoneRebootParams {
  /** Phone Id */
  phoneId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesPhysicalinterfacesParams {
  query: {
    /** Comma separated list of Edge Id's */
    edgeIds: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSitesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Name */
    name?: string;
    /** Location Id */
    "location.id"?: string;
    /** Filter by managed */
    managed?: boolean;
    /** Fields to expand in the response, comma-separated */
    expand?: ("edges" | "location" | "primarySites" | "secondarySites")[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesSitesParams {
  /** Site */
  body: Schemas.Site;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSitesSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesSitesSearchParams {
  /** Search request options */
  body: Schemas.SiteSearchRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteParams {
  /** Site ID */
  siteId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteParams {
  /** Site ID */
  siteId: string;
  /** Site */
  body: Schemas.Site;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesSiteParams {
  /** Site ID */
  siteId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplansParams {
  /** Site ID */
  siteId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteNumberplansParams {
  /** Site ID */
  siteId: string;
  /** List of number plans */
  body: Schemas.NumberPlan[];
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplansClassificationsParams {
  /** Site ID */
  siteId: string;
  query?: {
    /** Classification */
    classification?: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplanParams {
  /** Site ID */
  siteId: string;
  /** Number Plan ID */
  numberPlanId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteOutboundroutesParams {
  /** Site ID */
  siteId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** externalTrunkBases.ids */
    "externalTrunkBases.ids"?: string;
    /** Sort by */
    sortBy?: string;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesSiteOutboundroutesParams {
  /** Site ID */
  siteId: string;
  /** OutboundRoute */
  body: Schemas.OutboundRouteBase;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteOutboundrouteParams {
  /** Site ID */
  siteId: string;
  /** Outbound route ID */
  outboundRouteId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteOutboundrouteParams {
  /** Site ID */
  siteId: string;
  /** Outbound route ID */
  outboundRouteId: string;
  /** OutboundRoute */
  body: Schemas.OutboundRouteBase;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesSiteOutboundrouteParams {
  /** Site ID */
  siteId: string;
  /** Outbound route ID */
  outboundRouteId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteSiteconnectionsParams {
  /** Site ID */
  siteId: string;
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteSiteconnectionsParams {
  /** Site ID */
  siteId: string;
  /** Site */
  body: Schemas.SiteConnections;
}

export interface TelephonyProvidersEdge_patchTelephonyProvidersEdgesSiteSiteconnectionsParams {
  /** Site ID */
  siteId: string;
  /** Site */
  body: Schemas.DisableSiteConnectionsRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTimezonesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Filter trunks by recording enabled */
    recordingEnabled?: boolean;
    /** Set this to true to not receive trunk properties that are meant to be hidden or for internal system usage only. */
    ignoreHidden?: boolean;
    /** Filter by managed */
    managed?: boolean;
    /** Fields to expand in the response, comma-separated */
    expand?: "properties"[];
    /** Name of the TrunkBase to filter by */
    name?: string;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunkbasesettingsParams {
  /** Trunk base settings */
  body: Schemas.TrunkBase;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsAvailablemetabasesParams {
  query?: {
    type?: "EXTERNAL" | "PHONE" | "EDGE";
    pageSize?: number;
    pageNumber?: number;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunkbasesettingsSearchParams {
  /** Telephony search request */
  body: Schemas.TelephonySearchRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsSiteSiteIdParams {
  /** Site ID for trunk bases */
  siteId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsTemplateParams {
  query: {
    /** The id of a metabase object upon which to base this Trunk Base Settings */
    trunkMetabaseId: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingParams {
  /** Trunk Base ID */
  trunkBaseSettingsId: string;
  query?: {
    /** Set this to true to not receive trunk properties that are meant to be hidden or for internal system usage only. */
    ignoreHidden?: boolean;
  };
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgesTrunkbasesettingParams {
  /** Trunk Base ID */
  trunkBaseSettingsId: string;
  /** Trunk base settings */
  body: Schemas.TrunkBase;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgesTrunkbasesettingParams {
  /** Trunk Base ID */
  trunkBaseSettingsId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunksParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Filter by Edge Ids */
    "edge.id"?: string;
    /** Filter by Trunk Base Ids */
    "trunkBase.id"?: string;
    /** Filter by a Trunk type */
    trunkType?: "EXTERNAL" | "PHONE" | "EDGE";
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunksMetricsParams {
  query: {
    /** Comma separated list of Trunk Id's */
    trunkIds: string;
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunksSearchParams {
  /** Telephony search request */
  body: Schemas.TelephonySearchRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkParams {
  /** Trunk ID */
  trunkId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkMetricsParams {
  /** Trunk Id */
  trunkId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkswithrecordingParams {
  query?: {
    /** The type of this trunk base. */
    trunkType?: "EXTERNAL" | "PHONE" | "EDGE";
  };
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeParams {
  /** Edge ID */
  edgeId: string;
  query?: {
    /** Fields to expand in the response, comma-separated */
    expand?: "site"[];
  };
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgeParams {
  /** Edge ID */
  edgeId: string;
  /** Edge */
  body: Schemas.Edge;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgeParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticNslookupParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticNslookupParams {
  /** Edge Id */
  edgeId: string;
  /** request payload to get network diagnostic */
  body: Schemas.EdgeNetworkDiagnosticRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticPingParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticPingParams {
  /** Edge Id */
  edgeId: string;
  /** request payload to get network diagnostic */
  body: Schemas.EdgeNetworkDiagnosticRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticRouteParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticRouteParams {
  /** Edge Id */
  edgeId: string;
  /** request payload to get network diagnostic */
  body: Schemas.EdgeNetworkDiagnosticRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticTracepathParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticTracepathParams {
  /** Edge Id */
  edgeId: string;
  /** request payload to get network diagnostic */
  body: Schemas.EdgeNetworkDiagnosticRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeLogicalinterfacesParams {
  /** Edge ID */
  edgeId: string;
  query?: {
    /** Field to expand in the response */
    expand?: ("externalTrunkBaseAssignments" | "phoneTrunkBaseAssignments")[];
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeLogicalinterfacesParams {
  /** Edge ID */
  edgeId: string;
  /** Logical interface */
  body: Schemas.DomainLogicalInterface;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeLogicalinterfaceParams {
  /** Edge ID */
  edgeId: string;
  /** Interface ID */
  interfaceId: string;
  query?: {
    /** Field to expand in the response */
    expand?: ("externalTrunkBaseAssignments" | "phoneTrunkBaseAssignments")[];
  };
}

export interface TelephonyProvidersEdge_putTelephonyProvidersEdgeLogicalinterfaceParams {
  /** Edge ID */
  edgeId: string;
  /** Interface ID */
  interfaceId: string;
  /** Logical interface */
  body: Schemas.DomainLogicalInterface;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgeLogicalinterfaceParams {
  /** Edge ID */
  edgeId: string;
  /** Interface ID */
  interfaceId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeLogsJobsParams {
  /** Edge ID */
  edgeId: string;
  /** EdgeLogsJobRequest */
  body: Schemas.EdgeLogsJobRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeLogsJobParams {
  /** Edge ID */
  edgeId: string;
  /** Job ID */
  jobId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeLogsJobUploadParams {
  /** Edge ID */
  edgeId: string;
  /** Job ID */
  jobId: string;
  /** Log upload request */
  body: Schemas.EdgeLogsJobUploadRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeMetricsParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeOfflineconfigurationParams {
  /** Edge Id */
  edgeId: string;
  /** EdgeOfflineConfiguration */
  body: Schemas.EdgeOfflineConfiguration;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgePhysicalinterfacesParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgePhysicalinterfaceParams {
  /** Edge ID */
  edgeId: string;
  /** Interface ID */
  interfaceId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeRebootParams {
  /** Edge ID */
  edgeId: string;
  /** Parameters for the edge reboot */
  body?: Schemas.EdgeRebootParameters;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeSetuppackageParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeSoftwareupdateParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeSoftwareupdateParams {
  /** Edge ID */
  edgeId: string;
  /** Software update request */
  body: Schemas.DomainEdgeSoftwareUpdateDto;
}

export interface TelephonyProvidersEdge_deleteTelephonyProvidersEdgeSoftwareupdateParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeSoftwareversionsParams {
  /** Edge ID */
  edgeId: string;
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeStatuscodeParams {
  /** Edge ID */
  edgeId: string;
  /** Edge Service State */
  body?: Schemas.EdgeServiceStateRequest;
}

export interface TelephonyProvidersEdge_getTelephonyProvidersEdgeTrunksParams {
  /** Edge ID */
  edgeId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Value by which to sort */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
    /** Filter by Trunk Base Ids */
    "trunkBase.id"?: string;
    /** Filter by a Trunk type */
    trunkType?: "EXTERNAL" | "PHONE" | "EDGE";
  };
}

export interface TelephonyProvidersEdge_postTelephonyProvidersEdgeUnpairParams {
  /** Edge Id */
  edgeId: string;
}

export interface TelephonyProvidersEdge_getTelephonyTrunkbasesettingsMetricsParams {
  query: {
    /** TrunkBase Ids */
    ids: string;
  };
}

export interface TelephonyProvidersEdge_getTelephonyTrunkbasesettingMetricsParams {
  /** TrunkBase Id */
  trunkBaseId: string;
}

/**
 * Telephony Providers Edge API (129 operations).
 * Edge phones, trunks, lines.
 * @see https://developer.genesys.cloud/telephony/telephony-apis
 */
export class TelephonyProvidersEdgeApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of edges.
   *
   * `GET /api/v2/telephony/providers/edges`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges
   */
  async getTelephonyProvidersEdges(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesParams = {}, options?: RequestOptions): Promise<Schemas.EdgeEntityListing> {
    return this.http.request<Schemas.EdgeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an edge.
   *
   * `POST /api/v2/telephony/providers/edges`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges
   */
  async postTelephonyProvidersEdges(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesParams, options?: RequestOptions): Promise<Schemas.Edge> {
    return this.http.request<Schemas.Edge>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges",
      body: params.body,
    });
  }

  /**
   * Validates a street address
   *
   * `POST /api/v2/telephony/providers/edges/addressvalidation`
   * OAuth Scopes: telephony
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-addressvalidation
   */
  async postTelephonyProvidersEdgesAddressvalidation(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesAddressvalidationParams, options?: RequestOptions): Promise<Schemas.ValidateAddressResponse> {
    return this.http.request<Schemas.ValidateAddressResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/addressvalidation",
      body: params.body,
    });
  }

  /**
   * Get the list alertable presences. The 'type' query parameter can be used to If there are any overrides, this is the list of overrides; if there are no overrides, it is the default list.
   *
   * `GET /api/v2/telephony/providers/edges/alertablepresences`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:alertablePresences:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-alertablepresences
   */
  async getTelephonyProvidersEdgesAlertablepresences(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesAlertablepresencesParams = {}, options?: RequestOptions): Promise<Schemas.AlertablePresences> {
    return this.http.request<Schemas.AlertablePresences>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/alertablepresences",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates or updates alertable presences overrides.
   *
   * `PUT /api/v2/telephony/providers/edges/alertablepresences`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:alertablePresences:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-alertablepresences
   */
  async putTelephonyProvidersEdgesAlertablepresences(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesAlertablepresencesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/alertablepresences",
      body: params.body,
    });
  }

  /**
   * Deletes alertable presences overrides.
   *
   * `DELETE /api/v2/telephony/providers/edges/alertablepresences`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:alertablePresences:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-alertablepresences
   */
  async deleteTelephonyProvidersEdgesAlertablepresences(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/alertablepresences",
    });
  }

  /**
   * Get the list of certificate authorities.
   *
   * `GET /api/v2/telephony/providers/edges/certificateauthorities`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities
   */
  async getTelephonyProvidersEdgesCertificateauthorities(options?: RequestOptions): Promise<Schemas.CertificateAuthorityEntityListing> {
    return this.http.request<Schemas.CertificateAuthorityEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/certificateauthorities",
    });
  }

  /**
   * Create a certificate authority.
   *
   * `POST /api/v2/telephony/providers/edges/certificateauthorities`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-certificateauthorities
   */
  async postTelephonyProvidersEdgesCertificateauthorities(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesCertificateauthoritiesParams, options?: RequestOptions): Promise<Schemas.DomainCertificateAuthority> {
    return this.http.request<Schemas.DomainCertificateAuthority>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/certificateauthorities",
      body: params.body,
    });
  }

  /**
   * Get a certificate authority.
   *
   * `GET /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
   */
  async getTelephonyProvidersEdgesCertificateauthority(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesCertificateauthorityParams, options?: RequestOptions): Promise<Schemas.DomainCertificateAuthority> {
    return this.http.request<Schemas.DomainCertificateAuthority>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}",
      pathParams: { certificateId: params.certificateId },
    });
  }

  /**
   * Update a certificate authority.
   *
   * `PUT /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
   */
  async putTelephonyProvidersEdgesCertificateauthority(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesCertificateauthorityParams, options?: RequestOptions): Promise<Schemas.DomainCertificateAuthority> {
    return this.http.request<Schemas.DomainCertificateAuthority>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}",
      pathParams: { certificateId: params.certificateId },
      body: params.body,
    });
  }

  /**
   * Delete a certificate authority.
   *
   * `DELETE /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
   */
  async deleteTelephonyProvidersEdgesCertificateauthority(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesCertificateauthorityParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}",
      pathParams: { certificateId: params.certificateId },
    });
  }

  /**
   * Get a listing of DID Pools
   *
   * `GET /api/v2/telephony/providers/edges/didpools`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools
   */
  async getTelephonyProvidersEdgesDidpools(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolsParams = {}, options?: RequestOptions): Promise<Schemas.DIDPoolEntityListing> {
    return this.http.request<Schemas.DIDPoolEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/didpools",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new DID pool
   *
   * `POST /api/v2/telephony/providers/edges/didpools`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-didpools
   */
  async postTelephonyProvidersEdgesDidpools(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesDidpoolsParams, options?: RequestOptions): Promise<Schemas.DIDPool> {
    return this.http.request<Schemas.DIDPool>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/didpools",
      body: params.body,
    });
  }

  /**
   * Get a listing of unassigned and/or assigned numbers in a set of DID Pools.
   *
   * `GET /api/v2/telephony/providers/edges/didpools/dids`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools-dids
   */
  async getTelephonyProvidersEdgesDidpoolsDids(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolsDidsParams, options?: RequestOptions): Promise<Schemas.DIDNumberEntityListing> {
    return this.http.request<Schemas.DIDNumberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/didpools/dids",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a DID Pool by ID.
   *
   * `GET /api/v2/telephony/providers/edges/didpools/{didPoolId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools--didPoolId-
   */
  async getTelephonyProvidersEdgesDidpool(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesDidpoolParams, options?: RequestOptions): Promise<Schemas.DIDPool> {
    return this.http.request<Schemas.DIDPool>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/didpools/{didPoolId}",
      pathParams: { didPoolId: params.didPoolId },
    });
  }

  /**
   * Update a DID Pool by ID.
   *
   * `PUT /api/v2/telephony/providers/edges/didpools/{didPoolId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-didpools--didPoolId-
   */
  async putTelephonyProvidersEdgesDidpool(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesDidpoolParams, options?: RequestOptions): Promise<Schemas.DIDPool> {
    return this.http.request<Schemas.DIDPool>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/didpools/{didPoolId}",
      pathParams: { didPoolId: params.didPoolId },
      body: params.body,
    });
  }

  /**
   * Delete a DID Pool by ID.
   *
   * `DELETE /api/v2/telephony/providers/edges/didpools/{didPoolId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-didpools--didPoolId-
   */
  async deleteTelephonyProvidersEdgesDidpool(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesDidpoolParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/didpools/{didPoolId}",
      pathParams: { didPoolId: params.didPoolId },
    });
  }

  /**
   * Get a listing of DIDs
   *
   * `GET /api/v2/telephony/providers/edges/dids`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids
   */
  async getTelephonyProvidersEdgesDids(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesDidsParams = {}, options?: RequestOptions): Promise<Schemas.DIDEntityListing> {
    return this.http.request<Schemas.DIDEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/dids",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a DID by ID.
   *
   * `GET /api/v2/telephony/providers/edges/dids/{didId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids--didId-
   */
  async getTelephonyProvidersEdgesDid(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesDidParams, options?: RequestOptions): Promise<Schemas.DID> {
    return this.http.request<Schemas.DID>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/dids/{didId}",
      pathParams: { didId: params.didId },
    });
  }

  /**
   * Get the list of edge groups.
   *
   * `GET /api/v2/telephony/providers/edges/edgegroups`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups
   */
  async getTelephonyProvidersEdgesEdgegroups(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupsParams = {}, options?: RequestOptions): Promise<Schemas.EdgeGroupEntityListing> {
    return this.http.request<Schemas.EdgeGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/edgegroups",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an edge group.
   *
   * `POST /api/v2/telephony/providers/edges/edgegroups`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-edgegroups
   */
  async postTelephonyProvidersEdgesEdgegroups(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesEdgegroupsParams, options?: RequestOptions): Promise<Schemas.EdgeGroup> {
    return this.http.request<Schemas.EdgeGroup>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/edgegroups",
      body: params.body,
    });
  }

  /**
   * Get edge group.
   *
   * `GET /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
   */
  async getTelephonyProvidersEdgesEdgegroup(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupParams, options?: RequestOptions): Promise<Schemas.EdgeGroup> {
    return this.http.request<Schemas.EdgeGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}",
      pathParams: { edgeGroupId: params.edgeGroupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an edge group.
   *
   * `PUT /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
   */
  async putTelephonyProvidersEdgesEdgegroup(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesEdgegroupParams, options?: RequestOptions): Promise<Schemas.EdgeGroup> {
    return this.http.request<Schemas.EdgeGroup>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}",
      pathParams: { edgeGroupId: params.edgeGroupId },
      body: params.body,
    });
  }

  /**
   * Delete an edge group.
   *
   * `DELETE /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
   */
  async deleteTelephonyProvidersEdgesEdgegroup(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesEdgegroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}",
      pathParams: { edgeGroupId: params.edgeGroupId },
    });
  }

  /**
   * Gets the edge trunk base associated with the edge group
   *
   * `GET /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
   */
  async getTelephonyProvidersEdgesEdgegroupEdgetrunkbase(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesEdgegroupEdgetrunkbaseParams, options?: RequestOptions): Promise<Schemas.EdgeTrunkBase> {
    return this.http.request<Schemas.EdgeTrunkBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}",
      pathParams: { edgegroupId: params.edgegroupId, edgetrunkbaseId: params.edgetrunkbaseId },
    });
  }

  /**
   * Update the edge trunk base associated with the edge group
   *
   * `PUT /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
   */
  async putTelephonyProvidersEdgesEdgegroupEdgetrunkbase(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesEdgegroupEdgetrunkbaseParams, options?: RequestOptions): Promise<Schemas.EdgeTrunkBase> {
    return this.http.request<Schemas.EdgeTrunkBase>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}",
      pathParams: { edgegroupId: params.edgegroupId, edgetrunkbaseId: params.edgetrunkbaseId },
      body: params.body,
    });
  }

  /**
   * Get the edge version report.
   *
   * The report will not have consistent data about the edge version(s) until all edges have been reset.
   *
   * `GET /api/v2/telephony/providers/edges/edgeversionreport`
   * OAuth Scopes: telephony, telephony:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgeversionreport
   */
  async getTelephonyProvidersEdgesEdgeversionreport(options?: RequestOptions): Promise<Schemas.EdgeVersionReport> {
    return this.http.request<Schemas.EdgeVersionReport>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/edgeversionreport",
    });
  }

  /**
   * List of edges more than 4 edge versions behind the latest software.
   *
   * `GET /api/v2/telephony/providers/edges/expired`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): internal:edge:view, telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-expired
   */
  async getTelephonyProvidersEdgesExpired(options?: RequestOptions): Promise<Schemas.ExpiredEdgeListing> {
    return this.http.request<Schemas.ExpiredEdgeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/expired",
    });
  }

  /**
   * Get a listing of extension pools
   *
   * `GET /api/v2/telephony/providers/edges/extensionpools`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:extensionPool:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools
   */
  async getTelephonyProvidersEdgesExtensionpools(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolsParams = {}, options?: RequestOptions): Promise<Schemas.ExtensionPoolEntityListing> {
    return this.http.request<Schemas.ExtensionPoolEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/extensionpools",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new extension pool
   *
   * `POST /api/v2/telephony/providers/edges/extensionpools`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:extensionPool:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-extensionpools
   */
  async postTelephonyProvidersEdgesExtensionpools(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesExtensionpoolsParams, options?: RequestOptions): Promise<Schemas.ExtensionPool> {
    return this.http.request<Schemas.ExtensionPool>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/extensionpools",
      body: params.body,
    });
  }

  /**
   * Get a pageable list of basic extension pool objects filterable by query parameters.
   *
   * This returns extension pools consisting of name and division. If one or more IDs are specified, the search will fetch extension pools that match the given ID(s) and not use any additional supplied query parameters in the search.
   *
   * `GET /api/v2/telephony/providers/edges/extensionpools/divisionviews`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:extensionPool:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools-divisionviews
   */
  async getTelephonyProvidersEdgesExtensionpoolsDivisionviews(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ExtensionPoolDivisionViewEntityListing> {
    return this.http.request<Schemas.ExtensionPoolDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/extensionpools/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get an extension pool by ID
   *
   * `GET /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:extensionPool:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
   */
  async getTelephonyProvidersEdgesExtensionpool(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionpoolParams, options?: RequestOptions): Promise<Schemas.ExtensionPool> {
    return this.http.request<Schemas.ExtensionPool>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}",
      pathParams: { extensionPoolId: params.extensionPoolId },
    });
  }

  /**
   * Update an extension pool by ID
   *
   * `PUT /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:extensionPool:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
   */
  async putTelephonyProvidersEdgesExtensionpool(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesExtensionpoolParams, options?: RequestOptions): Promise<Schemas.ExtensionPool> {
    return this.http.request<Schemas.ExtensionPool>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}",
      pathParams: { extensionPoolId: params.extensionPoolId },
      body: params.body,
    });
  }

  /**
   * Delete an extension pool by ID
   *
   * `DELETE /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:extensionPool:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
   */
  async deleteTelephonyProvidersEdgesExtensionpool(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesExtensionpoolParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}",
      pathParams: { extensionPoolId: params.extensionPoolId },
    });
  }

  /**
   * Get a listing of extensions
   *
   * `GET /api/v2/telephony/providers/edges/extensions`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:extensionPool:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions
   */
  async getTelephonyProvidersEdgesExtensions(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionsParams = {}, options?: RequestOptions): Promise<Schemas.ExtensionEntityListing> {
    return this.http.request<Schemas.ExtensionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/extensions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get an extension by ID.
   *
   * `GET /api/v2/telephony/providers/edges/extensions/{extensionId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:extensionPool:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions--extensionId-
   */
  async getTelephonyProvidersEdgesExtension(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesExtensionParams, options?: RequestOptions): Promise<Schemas.Extension> {
    return this.http.request<Schemas.Extension>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/extensions/{extensionId}",
      pathParams: { extensionId: params.extensionId },
    });
  }

  /**
   * Get a listing of line base settings objects
   *
   * `GET /api/v2/telephony/providers/edges/linebasesettings`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings
   */
  async getTelephonyProvidersEdgesLinebasesettings(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLinebasesettingsParams = {}, options?: RequestOptions): Promise<Schemas.LineBaseEntityListing> {
    return this.http.request<Schemas.LineBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/linebasesettings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a line base settings object by ID
   *
   * `GET /api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings--lineBaseId-
   */
  async getTelephonyProvidersEdgesLinebasesetting(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLinebasesettingParams, options?: RequestOptions): Promise<Schemas.LineBase> {
    return this.http.request<Schemas.LineBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}",
      pathParams: { lineBaseId: params.lineBaseId },
    });
  }

  /**
   * Get a list of Lines
   *
   * `GET /api/v2/telephony/providers/edges/lines`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines
   */
  async getTelephonyProvidersEdgesLines(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLinesParams = {}, options?: RequestOptions): Promise<Schemas.LineEntityListing> {
    return this.http.request<Schemas.LineEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/lines",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Line instance template based on a Line Base Settings object. This object can then be modified and saved as a new Line instance
   *
   * `GET /api/v2/telephony/providers/edges/lines/template`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines-template
   */
  async getTelephonyProvidersEdgesLinesTemplate(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLinesTemplateParams, options?: RequestOptions): Promise<Schemas.Line> {
    return this.http.request<Schemas.Line>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/lines/template",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Line by ID
   *
   * `GET /api/v2/telephony/providers/edges/lines/{lineId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines--lineId-
   */
  async getTelephonyProvidersEdgesLine(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLineParams, options?: RequestOptions): Promise<Schemas.Line> {
    return this.http.request<Schemas.Line>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/lines/{lineId}",
      pathParams: { lineId: params.lineId },
    });
  }

  /**
   * Get edge logical interfaces.
   *
   * Retrieve the configured logical interfaces for a list edges. Only 100 edges can be requested at a time.
   *
   * `GET /api/v2/telephony/providers/edges/logicalinterfaces`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-logicalinterfaces
   */
  async getTelephonyProvidersEdgesLogicalinterfaces(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesLogicalinterfacesParams, options?: RequestOptions): Promise<Schemas.LogicalInterfaceEntityListing> {
    return this.http.request<Schemas.LogicalInterfaceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/logicalinterfaces",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the metrics for a list of edges.
   *
   * `GET /api/v2/telephony/providers/edges/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-metrics
   */
  async getTelephonyProvidersEdgesMetrics(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesMetricsParams, options?: RequestOptions): Promise<Schemas.EdgeMetrics[]> {
    return this.http.request<Schemas.EdgeMetrics[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/metrics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get outbound routes
   *
   * `GET /api/v2/telephony/providers/edges/outboundroutes`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-outboundroutes
   */
  async getTelephonyProvidersEdgesOutboundroutes(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesOutboundroutesParams = {}, options?: RequestOptions): Promise<Schemas.OutboundRouteEntityListing> {
    return this.http.request<Schemas.OutboundRouteEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/outboundroutes",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of Phone Base Settings objects
   *
   * `GET /api/v2/telephony/providers/edges/phonebasesettings`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings
   */
  async getTelephonyProvidersEdgesPhonebasesettings(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsParams = {}, options?: RequestOptions): Promise<Schemas.PhoneBaseEntityListing> {
    return this.http.request<Schemas.PhoneBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phonebasesettings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new Phone Base Settings object
   *
   * `POST /api/v2/telephony/providers/edges/phonebasesettings`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phonebasesettings
   */
  async postTelephonyProvidersEdgesPhonebasesettings(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonebasesettingsParams, options?: RequestOptions): Promise<Schemas.PhoneBase> {
    return this.http.request<Schemas.PhoneBase>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/phonebasesettings",
      body: params.body,
    });
  }

  /**
   * Get a list of available makes and models to create a new Phone Base Settings
   *
   * `GET /api/v2/telephony/providers/edges/phonebasesettings/availablemetabases`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-availablemetabases
   */
  async getTelephonyProvidersEdgesPhonebasesettingsAvailablemetabases(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsAvailablemetabasesParams = {}, options?: RequestOptions): Promise<Schemas.PhoneMetaBaseEntityListing> {
    return this.http.request<Schemas.PhoneMetaBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phonebasesettings/availablemetabases",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Phone Base Settings instance template from a given make and model. This object can then be modified and saved as a new Phone Base Settings instance
   *
   * `GET /api/v2/telephony/providers/edges/phonebasesettings/template`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-template
   */
  async getTelephonyProvidersEdgesPhonebasesettingsTemplate(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingsTemplateParams, options?: RequestOptions): Promise<Schemas.PhoneBase> {
    return this.http.request<Schemas.PhoneBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phonebasesettings/template",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Phone Base Settings object by ID
   *
   * `GET /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
   */
  async getTelephonyProvidersEdgesPhonebasesetting(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonebasesettingParams, options?: RequestOptions): Promise<Schemas.PhoneBase> {
    return this.http.request<Schemas.PhoneBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}",
      pathParams: { phoneBaseId: params.phoneBaseId },
    });
  }

  /**
   * Update a Phone Base Settings by ID
   *
   * `PUT /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
   */
  async putTelephonyProvidersEdgesPhonebasesetting(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesPhonebasesettingParams, options?: RequestOptions): Promise<Schemas.PhoneBase> {
    return this.http.request<Schemas.PhoneBase>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}",
      pathParams: { phoneBaseId: params.phoneBaseId },
      body: params.body,
    });
  }

  /**
   * Delete a Phone Base Settings by ID
   *
   * `DELETE /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
   */
  async deleteTelephonyProvidersEdgesPhonebasesetting(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesPhonebasesettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}",
      pathParams: { phoneBaseId: params.phoneBaseId },
    });
  }

  /**
   * Get a list of Phone Instances. A maximum of 10,000 results is returned when filtering the results or sorting by a field other than the ID. Sorting by only the ID has no result limit. Each filter supports a wildcard, *, as a value to search for partial values.
   *
   * `GET /api/v2/telephony/providers/edges/phones`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones
   */
  async getTelephonyProvidersEdgesPhones(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonesParams = {}, options?: RequestOptions): Promise<Schemas.PhoneEntityListing> {
    return this.http.request<Schemas.PhoneEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phones",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", fields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new Phone
   *
   * `POST /api/v2/telephony/providers/edges/phones`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones
   */
  async postTelephonyProvidersEdgesPhones(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonesParams, options?: RequestOptions): Promise<Schemas.Phone> {
    return this.http.request<Schemas.Phone>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/phones",
      body: params.body,
    });
  }

  /**
   * Reboot Multiple Phones
   *
   * `POST /api/v2/telephony/providers/edges/phones/reboot`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones-reboot
   */
  async postTelephonyProvidersEdgesPhonesReboot(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesPhonesRebootParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/phones/reboot",
      body: params.body,
    });
  }

  /**
   * Get a Phone instance template based on a Phone Base Settings object. This object can then be modified and saved as a new Phone instance
   *
   * `GET /api/v2/telephony/providers/edges/phones/template`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones-template
   */
  async getTelephonyProvidersEdgesPhonesTemplate(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhonesTemplateParams, options?: RequestOptions): Promise<Schemas.Phone> {
    return this.http.request<Schemas.Phone>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phones/template",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Phone by ID
   *
   * `GET /api/v2/telephony/providers/edges/phones/{phoneId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones--phoneId-
   */
  async getTelephonyProvidersEdgesPhone(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhoneParams, options?: RequestOptions): Promise<Schemas.Phone> {
    return this.http.request<Schemas.Phone>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/phones/{phoneId}",
      pathParams: { phoneId: params.phoneId },
    });
  }

  /**
   * Update a Phone by ID
   *
   * `PUT /api/v2/telephony/providers/edges/phones/{phoneId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phones--phoneId-
   */
  async putTelephonyProvidersEdgesPhone(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesPhoneParams, options?: RequestOptions): Promise<Schemas.Phone> {
    return this.http.request<Schemas.Phone>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/phones/{phoneId}",
      pathParams: { phoneId: params.phoneId },
      body: params.body,
    });
  }

  /**
   * Delete a Phone by ID
   *
   * `DELETE /api/v2/telephony/providers/edges/phones/{phoneId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phones--phoneId-
   */
  async deleteTelephonyProvidersEdgesPhone(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesPhoneParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/phones/{phoneId}",
      pathParams: { phoneId: params.phoneId },
    });
  }

  /**
   * Reboot a Phone
   *
   * `POST /api/v2/telephony/providers/edges/phones/{phoneId}/reboot`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones--phoneId--reboot
   */
  async postTelephonyProvidersEdgesPhoneReboot(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesPhoneRebootParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/phones/{phoneId}/reboot",
      pathParams: { phoneId: params.phoneId },
    });
  }

  /**
   * Get physical interfaces for edges.
   *
   * Retrieves a list of all configured physical interfaces for a list of edges. Only 100 edges can be requested at a time.
   *
   * `GET /api/v2/telephony/providers/edges/physicalinterfaces`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-physicalinterfaces
   */
  async getTelephonyProvidersEdgesPhysicalinterfaces(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesPhysicalinterfacesParams, options?: RequestOptions): Promise<Schemas.PhysicalInterfaceEntityListing> {
    return this.http.request<Schemas.PhysicalInterfaceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/physicalinterfaces",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the list of Sites.
   *
   * `GET /api/v2/telephony/providers/edges/sites`
   * OAuth Scopes: telephony, telephony:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites
   */
  async getTelephonyProvidersEdgesSites(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSitesParams = {}, options?: RequestOptions): Promise<Schemas.SiteEntityListing> {
    return this.http.request<Schemas.SiteEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Site.
   *
   * `POST /api/v2/telephony/providers/edges/sites`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites
   */
  async postTelephonyProvidersEdgesSites(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesSitesParams, options?: RequestOptions): Promise<Schemas.Site> {
    return this.http.request<Schemas.Site>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/sites",
      body: params.body,
    });
  }

  /**
   * Search sites using the q64 value returned from a previous search
   *
   * `GET /api/v2/telephony/providers/edges/sites/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
   */
  async getTelephonyProvidersEdgesSitesSearch(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSitesSearchParams, options?: RequestOptions): Promise<Schemas.SitesSearchResponse> {
    return this.http.request<Schemas.SitesSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search sites
   *
   * `POST /api/v2/telephony/providers/edges/sites/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
   */
  async postTelephonyProvidersEdgesSitesSearch(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesSitesSearchParams, options?: RequestOptions): Promise<Schemas.SitesSearchResponse> {
    return this.http.request<Schemas.SitesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/sites/search",
      body: params.body,
    });
  }

  /**
   * Get a Site by ID.
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId-
   */
  async getTelephonyProvidersEdgesSite(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteParams, options?: RequestOptions): Promise<Schemas.Site> {
    return this.http.request<Schemas.Site>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}",
      pathParams: { siteId: params.siteId },
    });
  }

  /**
   * Update a Site by ID.
   *
   * `PUT /api/v2/telephony/providers/edges/sites/{siteId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId-
   */
  async putTelephonyProvidersEdgesSite(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteParams, options?: RequestOptions): Promise<Schemas.Site> {
    return this.http.request<Schemas.Site>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}",
      pathParams: { siteId: params.siteId },
      body: params.body,
    });
  }

  /**
   * Delete a Site by ID
   *
   * `DELETE /api/v2/telephony/providers/edges/sites/{siteId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId-
   */
  async deleteTelephonyProvidersEdgesSite(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesSiteParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}",
      pathParams: { siteId: params.siteId },
    });
  }

  /**
   * Get the list of Number Plans for this Site. Only fetches the first 200 records.
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans
   */
  async getTelephonyProvidersEdgesSiteNumberplans(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplansParams, options?: RequestOptions): Promise<Schemas.NumberPlan[]> {
    return this.http.request<Schemas.NumberPlan[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/numberplans",
      pathParams: { siteId: params.siteId },
    });
  }

  /**
   * Update the list of Number Plans. A user can update maximum 200 number plans at a time.
   *
   * `PUT /api/v2/telephony/providers/edges/sites/{siteId}/numberplans`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--numberplans
   */
  async putTelephonyProvidersEdgesSiteNumberplans(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteNumberplansParams, options?: RequestOptions): Promise<Schemas.NumberPlan[]> {
    return this.http.request<Schemas.NumberPlan[]>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/numberplans",
      pathParams: { siteId: params.siteId },
      body: params.body,
    });
  }

  /**
   * Get a list of Classifications for this Site
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans-classifications
   */
  async getTelephonyProvidersEdgesSiteNumberplansClassifications(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplansClassificationsParams, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications",
      pathParams: { siteId: params.siteId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Number Plan by ID.
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans--numberPlanId-
   */
  async getTelephonyProvidersEdgesSiteNumberplan(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteNumberplanParams, options?: RequestOptions): Promise<Schemas.NumberPlan> {
    return this.http.request<Schemas.NumberPlan>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}",
      pathParams: { siteId: params.siteId, numberPlanId: params.numberPlanId },
    });
  }

  /**
   * Get outbound routes
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
   */
  async getTelephonyProvidersEdgesSiteOutboundroutes(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteOutboundroutesParams, options?: RequestOptions): Promise<Schemas.OutboundRouteBaseEntityListing> {
    return this.http.request<Schemas.OutboundRouteBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes",
      pathParams: { siteId: params.siteId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create outbound route
   *
   * `POST /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
   */
  async postTelephonyProvidersEdgesSiteOutboundroutes(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesSiteOutboundroutesParams, options?: RequestOptions): Promise<Schemas.OutboundRouteBase> {
    return this.http.request<Schemas.OutboundRouteBase>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes",
      pathParams: { siteId: params.siteId },
      body: params.body,
    });
  }

  /**
   * Get an outbound route
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
   */
  async getTelephonyProvidersEdgesSiteOutboundroute(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteOutboundrouteParams, options?: RequestOptions): Promise<Schemas.OutboundRouteBase> {
    return this.http.request<Schemas.OutboundRouteBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}",
      pathParams: { siteId: params.siteId, outboundRouteId: params.outboundRouteId },
    });
  }

  /**
   * Update outbound route
   *
   * `PUT /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
   */
  async putTelephonyProvidersEdgesSiteOutboundroute(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteOutboundrouteParams, options?: RequestOptions): Promise<Schemas.OutboundRouteBase> {
    return this.http.request<Schemas.OutboundRouteBase>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}",
      pathParams: { siteId: params.siteId, outboundRouteId: params.outboundRouteId },
      body: params.body,
    });
  }

  /**
   * Delete Outbound Route
   *
   * `DELETE /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
   */
  async deleteTelephonyProvidersEdgesSiteOutboundroute(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesSiteOutboundrouteParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}",
      pathParams: { siteId: params.siteId, outboundRouteId: params.outboundRouteId },
    });
  }

  /**
   * Get site connections for a site.
   *
   * `GET /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--siteconnections
   */
  async getTelephonyProvidersEdgesSiteSiteconnections(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesSiteSiteconnectionsParams, options?: RequestOptions): Promise<Schemas.SiteConnections> {
    return this.http.request<Schemas.SiteConnections>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections",
      pathParams: { siteId: params.siteId },
    });
  }

  /**
   * Update site connections for a site.
   *
   * `PUT /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--siteconnections
   */
  async putTelephonyProvidersEdgesSiteSiteconnections(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesSiteSiteconnectionsParams, options?: RequestOptions): Promise<Schemas.SiteConnections> {
    return this.http.request<Schemas.SiteConnections>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections",
      pathParams: { siteId: params.siteId },
      body: params.body,
    });
  }

  /**
   * Disable site connections for a site.
   *
   * `PATCH /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-providers-edges-sites--siteId--siteconnections
   */
  async patchTelephonyProvidersEdgesSiteSiteconnections(params: TelephonyProvidersEdge_patchTelephonyProvidersEdgesSiteSiteconnectionsParams, options?: RequestOptions): Promise<Schemas.SiteConnections> {
    return this.http.request<Schemas.SiteConnections>({
      ...options,
      method: "PATCH",
      path: "/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections",
      pathParams: { siteId: params.siteId },
      body: params.body,
    });
  }

  /**
   * Get a list of Edge-compatible time zones
   *
   * `GET /api/v2/telephony/providers/edges/timezones`
   * OAuth Scopes: telephony, telephony:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-timezones
   */
  async getTelephonyProvidersEdgesTimezones(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTimezonesParams = {}, options?: RequestOptions): Promise<Schemas.TimeZoneEntityListing> {
    return this.http.request<Schemas.TimeZoneEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/timezones",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Trunk Base Settings listing
   *
   * Managed properties will not be returned unless the user is assigned the internal:trunk:edit permission.
   *
   * `GET /api/v2/telephony/providers/edges/trunkbasesettings`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings
   */
  async getTelephonyProvidersEdgesTrunkbasesettings(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsParams = {}, options?: RequestOptions): Promise<Schemas.TrunkBaseEntityListing> {
    return this.http.request<Schemas.TrunkBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Trunk Base Settings object
   *
   * `POST /api/v2/telephony/providers/edges/trunkbasesettings`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings
   */
  async postTelephonyProvidersEdgesTrunkbasesettings(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunkbasesettingsParams, options?: RequestOptions): Promise<Schemas.TrunkBase> {
    return this.http.request<Schemas.TrunkBase>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings",
      body: params.body,
    });
  }

  /**
   * Get a list of available makes and models to create a new Trunk Base Settings
   *
   * `GET /api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-availablemetabases
   */
  async getTelephonyProvidersEdgesTrunkbasesettingsAvailablemetabases(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsAvailablemetabasesParams = {}, options?: RequestOptions): Promise<Schemas.TrunkMetabaseEntityListing> {
    return this.http.request<Schemas.TrunkMetabaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Search Trunk Base Settings
   *
   * Managed properties will not be returned unless the user is assigned the internal:trunk:edit permission.
   *
   * `POST /api/v2/telephony/providers/edges/trunkbasesettings/search`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings-search
   */
  async postTelephonyProvidersEdgesTrunkbasesettingsSearch(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunkbasesettingsSearchParams, options?: RequestOptions): Promise<Schemas.TrunkBasesSearchResponse> {
    return this.http.request<Schemas.TrunkBasesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/search",
      body: params.body,
    });
  }

  /**
   * Get Trunk Base Settings listing for site
   *
   * Managed properties will not be returned unless the user is assigned the internal:trunk:edit permission.
   *
   * `GET /api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-site--siteId-
   */
  async getTelephonyProvidersEdgesTrunkbasesettingsSiteSiteId(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsSiteSiteIdParams, options?: RequestOptions): Promise<Schemas.TrunkBaseEntityListing> {
    return this.http.request<Schemas.TrunkBaseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}",
      pathParams: { siteId: params.siteId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Trunk Base Settings instance template from a given make and model. This object can then be modified and saved as a new Trunk Base Settings instance
   *
   * `GET /api/v2/telephony/providers/edges/trunkbasesettings/template`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-template
   */
  async getTelephonyProvidersEdgesTrunkbasesettingsTemplate(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingsTemplateParams, options?: RequestOptions): Promise<Schemas.TrunkBase> {
    return this.http.request<Schemas.TrunkBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/template",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Trunk Base Settings object by ID
   *
   * Managed properties will not be returned unless the user is assigned the internal:trunk:edit permission.
   *
   * `GET /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
   */
  async getTelephonyProvidersEdgesTrunkbasesetting(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkbasesettingParams, options?: RequestOptions): Promise<Schemas.TrunkBase> {
    return this.http.request<Schemas.TrunkBase>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}",
      pathParams: { trunkBaseSettingsId: params.trunkBaseSettingsId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a Trunk Base Settings object by ID
   *
   * `PUT /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
   */
  async putTelephonyProvidersEdgesTrunkbasesetting(params: TelephonyProvidersEdge_putTelephonyProvidersEdgesTrunkbasesettingParams, options?: RequestOptions): Promise<Schemas.TrunkBase> {
    return this.http.request<Schemas.TrunkBase>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}",
      pathParams: { trunkBaseSettingsId: params.trunkBaseSettingsId },
      body: params.body,
    });
  }

  /**
   * Delete a Trunk Base Settings object by ID
   *
   * `DELETE /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
   */
  async deleteTelephonyProvidersEdgesTrunkbasesetting(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgesTrunkbasesettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}",
      pathParams: { trunkBaseSettingsId: params.trunkBaseSettingsId },
    });
  }

  /**
   * Get the list of available trunks.
   *
   * Trunks are created by assigning trunk base settings to an Edge or Edge Group.
   *
   * `GET /api/v2/telephony/providers/edges/trunks`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks
   */
  async getTelephonyProvidersEdgesTrunks(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunksParams = {}, options?: RequestOptions): Promise<Schemas.TrunkEntityListing> {
    return this.http.request<Schemas.TrunkEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunks",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the metrics for a list of trunks.
   *
   * `GET /api/v2/telephony/providers/edges/trunks/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks-metrics
   */
  async getTelephonyProvidersEdgesTrunksMetrics(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunksMetricsParams, options?: RequestOptions): Promise<Schemas.TrunkMetrics[]> {
    return this.http.request<Schemas.TrunkMetrics[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunks/metrics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Search for trunks
   *
   * `POST /api/v2/telephony/providers/edges/trunks/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunks-search
   */
  async postTelephonyProvidersEdgesTrunksSearch(params: TelephonyProvidersEdge_postTelephonyProvidersEdgesTrunksSearchParams, options?: RequestOptions): Promise<Schemas.TrunkInstanceSearchResponse> {
    return this.http.request<Schemas.TrunkInstanceSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/trunks/search",
      body: params.body,
    });
  }

  /**
   * Get a Trunk by ID
   *
   * `GET /api/v2/telephony/providers/edges/trunks/{trunkId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId-
   */
  async getTelephonyProvidersEdgesTrunk(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkParams, options?: RequestOptions): Promise<Schemas.Trunk> {
    return this.http.request<Schemas.Trunk>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunks/{trunkId}",
      pathParams: { trunkId: params.trunkId },
    });
  }

  /**
   * Get the trunk metrics.
   *
   * `GET /api/v2/telephony/providers/edges/trunks/{trunkId}/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId--metrics
   */
  async getTelephonyProvidersEdgesTrunkMetrics(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkMetricsParams, options?: RequestOptions): Promise<Schemas.TrunkMetrics> {
    return this.http.request<Schemas.TrunkMetrics>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunks/{trunkId}/metrics",
      pathParams: { trunkId: params.trunkId },
    });
  }

  /**
   * Get Counts of trunks that have recording disabled or enabled
   *
   * `GET /api/v2/telephony/providers/edges/trunkswithrecording`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): recording:retentionPolicy:view, telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkswithrecording
   */
  async getTelephonyProvidersEdgesTrunkswithrecording(params: TelephonyProvidersEdge_getTelephonyProvidersEdgesTrunkswithrecordingParams = {}, options?: RequestOptions): Promise<Schemas.TrunkRecordingEnabledCount> {
    return this.http.request<Schemas.TrunkRecordingEnabledCount>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/trunkswithrecording",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId-
   */
  async getTelephonyProvidersEdge(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeParams, options?: RequestOptions): Promise<Schemas.Edge> {
    return this.http.request<Schemas.Edge>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}",
      pathParams: { edgeId: params.edgeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a edge.
   *
   * `PUT /api/v2/telephony/providers/edges/{edgeId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId-
   */
  async putTelephonyProvidersEdge(params: TelephonyProvidersEdge_putTelephonyProvidersEdgeParams, options?: RequestOptions): Promise<Schemas.Edge> {
    return this.http.request<Schemas.Edge>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/{edgeId}",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Delete a edge.
   *
   * `DELETE /api/v2/telephony/providers/edges/{edgeId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId-
   */
  async deleteTelephonyProvidersEdge(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/{edgeId}",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Get networking-related information from an Edge for a target IP or host.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
   */
  async getTelephonyProvidersEdgeDiagnosticNslookup(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticNslookupParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnosticResponse> {
    return this.http.request<Schemas.EdgeNetworkDiagnosticResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Nslookup request command to collect networking-related information from an Edge for a target IP or host.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
   */
  async postTelephonyProvidersEdgeDiagnosticNslookup(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticNslookupParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnostic> {
    return this.http.request<Schemas.EdgeNetworkDiagnostic>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get networking-related information from an Edge for a target IP or host.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
   */
  async getTelephonyProvidersEdgeDiagnosticPing(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticPingParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnosticResponse> {
    return this.http.request<Schemas.EdgeNetworkDiagnosticResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Ping Request command to collect networking-related information from an Edge for a target IP or host.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
   */
  async postTelephonyProvidersEdgeDiagnosticPing(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticPingParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnostic> {
    return this.http.request<Schemas.EdgeNetworkDiagnostic>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get networking-related information from an Edge for a target IP or host.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-route
   */
  async getTelephonyProvidersEdgeDiagnosticRoute(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticRouteParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnosticResponse> {
    return this.http.request<Schemas.EdgeNetworkDiagnosticResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Route request command to collect networking-related information from an Edge for a target IP or host.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-route
   */
  async postTelephonyProvidersEdgeDiagnosticRoute(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticRouteParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnostic> {
    return this.http.request<Schemas.EdgeNetworkDiagnostic>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get networking-related information from an Edge for a target IP or host.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
   */
  async getTelephonyProvidersEdgeDiagnosticTracepath(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeDiagnosticTracepathParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnosticResponse> {
    return this.http.request<Schemas.EdgeNetworkDiagnosticResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Tracepath request command to collect networking-related information from an Edge for a target IP or host.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
   */
  async postTelephonyProvidersEdgeDiagnosticTracepath(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeDiagnosticTracepathParams, options?: RequestOptions): Promise<Schemas.EdgeNetworkDiagnostic> {
    return this.http.request<Schemas.EdgeNetworkDiagnostic>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get edge logical interfaces.
   *
   * Retrieve a list of all configured logical interfaces from a specific edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
   */
  async getTelephonyProvidersEdgeLogicalinterfaces(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeLogicalinterfacesParams, options?: RequestOptions): Promise<Schemas.LogicalInterfaceEntityListing> {
    return this.http.request<Schemas.LogicalInterfaceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces",
      pathParams: { edgeId: params.edgeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an edge logical interface.
   *
   * Create
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
   */
  async postTelephonyProvidersEdgeLogicalinterfaces(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeLogicalinterfacesParams, options?: RequestOptions): Promise<Schemas.DomainLogicalInterface> {
    return this.http.request<Schemas.DomainLogicalInterface>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get an edge logical interface
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
   */
  async getTelephonyProvidersEdgeLogicalinterface(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeLogicalinterfaceParams, options?: RequestOptions): Promise<Schemas.DomainLogicalInterface> {
    return this.http.request<Schemas.DomainLogicalInterface>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}",
      pathParams: { edgeId: params.edgeId, interfaceId: params.interfaceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update an edge logical interface.
   *
   * `PUT /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
   */
  async putTelephonyProvidersEdgeLogicalinterface(params: TelephonyProvidersEdge_putTelephonyProvidersEdgeLogicalinterfaceParams, options?: RequestOptions): Promise<Schemas.DomainLogicalInterface> {
    return this.http.request<Schemas.DomainLogicalInterface>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}",
      pathParams: { edgeId: params.edgeId, interfaceId: params.interfaceId },
      body: params.body,
    });
  }

  /**
   * Delete an edge logical interface
   *
   * `DELETE /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
   */
  async deleteTelephonyProvidersEdgeLogicalinterface(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgeLogicalinterfaceParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}",
      pathParams: { edgeId: params.edgeId, interfaceId: params.interfaceId },
    });
  }

  /**
   * Create a job to upload a list of Edge logs.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs
   */
  async postTelephonyProvidersEdgeLogsJobs(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeLogsJobsParams, options?: RequestOptions): Promise<Schemas.EdgeLogsJobResponse> {
    return this.http.request<Schemas.EdgeLogsJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logs/jobs",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get an Edge logs job.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId-
   */
  async getTelephonyProvidersEdgeLogsJob(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeLogsJobParams, options?: RequestOptions): Promise<Schemas.EdgeLogsJob | void> {
    return this.http.request<Schemas.EdgeLogsJob | void>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}",
      pathParams: { edgeId: params.edgeId, jobId: params.jobId },
    });
  }

  /**
   * Request that the specified fileIds be uploaded from the Edge.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId--upload
   */
  async postTelephonyProvidersEdgeLogsJobUpload(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeLogsJobUploadParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload",
      pathParams: { edgeId: params.edgeId, jobId: params.jobId },
      body: params.body,
    });
  }

  /**
   * Get the edge metrics.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--metrics
   */
  async getTelephonyProvidersEdgeMetrics(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeMetricsParams, options?: RequestOptions): Promise<Schemas.EdgeMetrics> {
    return this.http.request<Schemas.EdgeMetrics>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/metrics",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Create a file that can be used to configure a hardware Edge's settings.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--offlineconfiguration
   */
  async postTelephonyProvidersEdgeOfflineconfiguration(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeOfflineconfigurationParams, options?: RequestOptions): Promise<Schemas.EdgeOfflineConfigurationResponse> {
    return this.http.request<Schemas.EdgeOfflineConfigurationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Retrieve a list of all configured physical interfaces from a specific edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces
   */
  async getTelephonyProvidersEdgePhysicalinterfaces(params: TelephonyProvidersEdge_getTelephonyProvidersEdgePhysicalinterfacesParams, options?: RequestOptions): Promise<Schemas.PhysicalInterfaceEntityListing> {
    return this.http.request<Schemas.PhysicalInterfaceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Get edge physical interface.
   *
   * Retrieve a physical interface from a specific edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces--interfaceId-
   */
  async getTelephonyProvidersEdgePhysicalinterface(params: TelephonyProvidersEdge_getTelephonyProvidersEdgePhysicalinterfaceParams, options?: RequestOptions): Promise<Schemas.DomainPhysicalInterface> {
    return this.http.request<Schemas.DomainPhysicalInterface>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}",
      pathParams: { edgeId: params.edgeId, interfaceId: params.interfaceId },
    });
  }

  /**
   * Reboot an Edge
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/reboot`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--reboot
   */
  async postTelephonyProvidersEdgeReboot(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeRebootParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/reboot",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get the setup package for a locally deployed edge device. This is needed to complete the setup process for the virtual edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/setuppackage`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--setuppackage
   */
  async getTelephonyProvidersEdgeSetuppackage(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeSetuppackageParams, options?: RequestOptions): Promise<Schemas.VmPairingInfo> {
    return this.http.request<Schemas.VmPairingInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/setuppackage",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Gets software update status information about any edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/softwareupdate`
   * OAuth Scopes: telephony, telephony:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareupdate
   */
  async getTelephonyProvidersEdgeSoftwareupdate(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeSoftwareupdateParams, options?: RequestOptions): Promise<Schemas.DomainEdgeSoftwareUpdateDto> {
    return this.http.request<Schemas.DomainEdgeSoftwareUpdateDto>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/softwareupdate",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Starts a software update for this edge.
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/softwareupdate`
   * OAuth Scopes: telephony
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--softwareupdate
   */
  async postTelephonyProvidersEdgeSoftwareupdate(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeSoftwareupdateParams, options?: RequestOptions): Promise<Schemas.DomainEdgeSoftwareUpdateDto> {
    return this.http.request<Schemas.DomainEdgeSoftwareUpdateDto>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/softwareupdate",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Cancels any in-progress update for this edge.
   *
   * `DELETE /api/v2/telephony/providers/edges/{edgeId}/softwareupdate`
   * OAuth Scopes: telephony
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--softwareupdate
   */
  async deleteTelephonyProvidersEdgeSoftwareupdate(params: TelephonyProvidersEdge_deleteTelephonyProvidersEdgeSoftwareupdateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/providers/edges/{edgeId}/softwareupdate",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Gets all the available software versions for this edge.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/softwareversions`
   * OAuth Scopes: telephony, telephony:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareversions
   */
  async getTelephonyProvidersEdgeSoftwareversions(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeSoftwareversionsParams, options?: RequestOptions): Promise<Schemas.DomainEdgeSoftwareVersionDtoEntityListing> {
    return this.http.request<Schemas.DomainEdgeSoftwareVersionDtoEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/softwareversions",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Take an Edge in or out of service
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/statuscode`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--statuscode
   */
  async postTelephonyProvidersEdgeStatuscode(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeStatuscodeParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/statuscode",
      pathParams: { edgeId: params.edgeId },
      body: params.body,
    });
  }

  /**
   * Get the list of available trunks for the given Edge.
   *
   * Trunks are created by assigning trunk base settings to an Edge or Edge Group.
   *
   * `GET /api/v2/telephony/providers/edges/{edgeId}/trunks`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--trunks
   */
  async getTelephonyProvidersEdgeTrunks(params: TelephonyProvidersEdge_getTelephonyProvidersEdgeTrunksParams, options?: RequestOptions): Promise<Schemas.TrunkEntityListing> {
    return this.http.request<Schemas.TrunkEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/{edgeId}/trunks",
      pathParams: { edgeId: params.edgeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Unpair an Edge
   *
   * `POST /api/v2/telephony/providers/edges/{edgeId}/unpair`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--unpair
   */
  async postTelephonyProvidersEdgeUnpair(params: TelephonyProvidersEdge_postTelephonyProvidersEdgeUnpairParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/{edgeId}/unpair",
      pathParams: { edgeId: params.edgeId },
    });
  }

  /**
   * Get the trunkbase metrics for the specified ids.
   *
   * `GET /api/v2/telephony/trunkbasesettings/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings-metrics
   */
  async getTelephonyTrunkbasesettingsMetrics(params: TelephonyProvidersEdge_getTelephonyTrunkbasesettingsMetricsParams, options?: RequestOptions): Promise<Schemas.TrunkBaseMetricsEntityListing> {
    return this.http.request<Schemas.TrunkBaseMetricsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/trunkbasesettings/metrics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the trunkbase metrics.
   *
   * `GET /api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings--trunkBaseId--metrics
   */
  async getTelephonyTrunkbasesettingMetrics(params: TelephonyProvidersEdge_getTelephonyTrunkbasesettingMetricsParams, options?: RequestOptions): Promise<Schemas.TrunkBaseMetrics> {
    return this.http.request<Schemas.TrunkBaseMetrics>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics",
      pathParams: { trunkBaseId: params.trunkBaseId },
    });
  }

}
