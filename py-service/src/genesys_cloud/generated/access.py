"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

OAuth scope and permission manifest for all 87 Genesys Cloud API domains.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Literal, TypedDict

GenesysDomainSlug = Literal['agent-assistants', 'agent-copilot', 'agent-ui', 'ai-studio', 'alerting', 'analytics', 'anomaly-detection', 'architect', 'assistant-copilot-variations', 'audit', 'authorization', 'background-assistant', 'billing', 'business-rules', 'carrier-services', 'case-management', 'chat', 'coaching', 'content-management', 'conversations', 'data-extensions', 'data-privacy', 'dependencies', 'downloads', 'emails', 'employee-engagement', 'events', 'external-contacts', 'fax', 'flows', 'gamification', 'general-data-protection-regulation', 'geolocation', 'greetings', 'groups', 'identity-provider', 'infrastructure-as-code', 'integrations', 'intents', 'journey', 'knowledge', 'language-understanding', 'languages', 'learning', 'license', 'locations', 'log-capture', 'messaging', 'notifications', 'oauth', 'objects', 'operational-events', 'organization', 'organization-authorization', 'outbound', 'presence', 'process-automation', 'quality', 'recording', 'response-management', 'routing', 'scim', 'screen-monitoring', 'scripts', 'search', 'settings', 'social-media', 'speech-text-analytics', 'stations', 'suggest', 'task-management', 'teams', 'telephony', 'telephony-providers-edge', 'textbots', 'tokens', 'uploads', 'usage', 'user-recordings', 'users', 'users-rules', 'utilities', 'virtual-agents', 'voicemail', 'web-deployments', 'webmessaging', 'workforce-management']


class DomainAccessInfo(TypedDict):
    name: str
    operation_count: int
    oauth_scopes: list[str]
    permissions: list[str]


DOMAIN_ACCESS_MANIFEST: dict[str, DomainAccessInfo] = {
  "agent-assistants": {
    "name": "Agent Assistants",
    "operation_count": 23,
    "oauth_scopes": [
      "assistants",
      "assistants:readonly"
    ],
    "permissions": [
      "assistants:agentchecklist:add",
      "assistants:agentchecklist:delete",
      "assistants:agentchecklist:edit",
      "assistants:agentchecklist:view",
      "assistants:assistant:add",
      "assistants:assistant:delete",
      "assistants:assistant:edit",
      "assistants:assistant:view",
      "assistants:queue:delete",
      "assistants:queue:edit",
      "assistants:queue:view",
      "assistants:queueUserAssignment:add",
      "assistants:queueUserAssignment:delete",
      "assistants:queueUserAssignment:view",
      "assistants:queueUserJob:add",
      "assistants:queueUserJob:view"
    ]
  },
  "agent-copilot": {
    "name": "Agent Copilot",
    "operation_count": 3,
    "oauth_scopes": [
      "assistants",
      "assistants:readonly"
    ],
    "permissions": [
      "assistants:copilot:edit",
      "assistants:copilot:view",
      "assistants:copilotFeatureSupport:view"
    ]
  },
  "agent-ui": {
    "name": "Agent UI",
    "operation_count": 4,
    "oauth_scopes": [
      "users",
      "users:readonly"
    ],
    "permissions": [
      "agentUI:agents:delete",
      "agentUI:agents:edit",
      "agentUI:agents:view"
    ]
  },
  "ai-studio": {
    "name": "AI Studio",
    "operation_count": 43,
    "oauth_scopes": [
      "agentic-virtualagents",
      "agentic-virtualagents:readonly",
      "ai-studio",
      "ai-studio:readonly"
    ],
    "permissions": [
      "agentic:virtualAgent:add",
      "agentic:virtualAgent:edit",
      "agentic:virtualAgent:view",
      "agentic:virtualAgentJob:add",
      "agentic:virtualAgentJob:view",
      "agentic:virtualAgentVersion:add",
      "agentic:virtualAgentVersion:edit",
      "agentic:virtualAgentVersion:view",
      "agentic:virtualAgentVersionJob:add",
      "agentic:virtualAgentVersionJob:view",
      "aiStudio:guide:add",
      "aiStudio:guide:edit",
      "aiStudio:guide:upload",
      "aiStudio:guide:view",
      "aiStudio:guideJob:add",
      "aiStudio:guideJob:view",
      "aiStudio:guideSessionTurn:add",
      "aiStudio:guideVersion:add",
      "aiStudio:guideVersion:edit",
      "aiStudio:guideVersion:view",
      "aiStudio:guideVersionJob:add",
      "aiStudio:guideVersionJob:view",
      "aiStudio:summaryConfig:add",
      "aiStudio:summaryConfig:delete",
      "aiStudio:summaryConfig:edit",
      "aiStudio:summaryConfig:view",
      "aiStudio:summaryPreview:view"
    ]
  },
  "alerting": {
    "name": "Alerting",
    "operation_count": 15,
    "oauth_scopes": [
      "alerting",
      "alerting:readonly"
    ],
    "permissions": [
      "alerting:alert:delete",
      "alerting:alert:edit",
      "alerting:alert:view",
      "alerting:rule:add",
      "alerting:rule:delete",
      "alerting:rule:edit",
      "alerting:rule:view"
    ]
  },
  "analytics": {
    "name": "Analytics",
    "operation_count": 143,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly"
    ],
    "permissions": [
      "analytics:agentConversationDetail:view",
      "analytics:agentCopilotAggregate:view",
      "analytics:agentState:view",
      "analytics:agenticVirtualAgentAggregate:view",
      "analytics:botAggregate:view",
      "analytics:botFlowDivisionAwareReportingTurn:view",
      "analytics:botFlowReportingTurn:view",
      "analytics:botFlowSession:view",
      "analytics:caseManagementAggregate:view",
      "analytics:conversationAggregate:view",
      "analytics:conversationDetail:view",
      "analytics:conversationProperties:index",
      "analytics:copilotsAggregate:view",
      "analytics:customKpiAttributionAggregate:view",
      "analytics:dashboardConfigurations:deleteActive",
      "analytics:dashboardConfigurations:deleteInactive",
      "analytics:dashboardConfigurations:edit",
      "analytics:dashboardConfigurations:view",
      "analytics:dashboardConfigurations:viewPrivate",
      "analytics:dataExport:add",
      "analytics:dataExport:view",
      "analytics:dataRetention:edit",
      "analytics:dataRetention:view",
      "analytics:datawarehouse:view",
      "analytics:evaluationAggregate:view",
      "analytics:flowAggregate:view",
      "analytics:flowExecutionAggregate:view",
      "analytics:flowObservation:view",
      "analytics:journeyAggregate:view",
      "analytics:knowledgeAggregate:view",
      "analytics:queueObservation:view",
      "analytics:rateLimitAggregate:view",
      "analytics:reportingSettings:edit",
      "analytics:resolutionAggregate:view",
      "analytics:speechAndTextAnalyticsAggregates:view",
      "analytics:summaryAggregate:view",
      "analytics:surveyAggregate:view",
      "analytics:taskManagementAggregate:view",
      "analytics:taskManagementObservation:view",
      "analytics:teamObservation:view",
      "analytics:userAggregate:view",
      "analytics:userDetail:view",
      "analytics:userObservation:view",
      "bridge:actions:view",
      "externalContacts:conversation:viewAll",
      "integrations:action:view"
    ]
  },
  "anomaly-detection": {
    "name": "Anomaly Detection",
    "operation_count": 12,
    "oauth_scopes": [
      "signals",
      "signals:readonly"
    ],
    "permissions": [
      "signals:anomalyDetectionAvailableQueues:view",
      "signals:anomalyDetectionMonitoredQueues:edit",
      "signals:anomalyDetectionMonitoredQueues:view",
      "signals:anomalyDetectionSettings:edit",
      "signals:anomalyDetectionSettings:view",
      "signals:queueAnalysis:view",
      "signals:queueAnomaly:edit",
      "signals:queueAnomaly:view",
      "signals:queueAnomalyExportJob:add",
      "signals:queueAnomalyExportJob:view",
      "signals:queueAnomalyQuery:view",
      "signals:queueAnomalySummary:view"
    ]
  },
  "architect": {
    "name": "Architect",
    "operation_count": 150,
    "oauth_scopes": [
      "architect",
      "architect:readonly"
    ],
    "permissions": [
      "architect:datatable:add",
      "architect:datatable:delete",
      "architect:datatable:edit",
      "architect:datatable:search",
      "architect:datatable:view",
      "architect:datatableRow:add",
      "architect:datatableRow:delete",
      "architect:datatableRow:edit",
      "architect:datatableRow:view",
      "architect:dependencyTracking:rebuild",
      "architect:dependencyTracking:view",
      "architect:flow:add",
      "architect:flow:delete",
      "architect:flow:edit",
      "architect:flow:launch",
      "architect:flow:publish",
      "architect:flow:search",
      "architect:flow:unlock",
      "architect:flow:view",
      "architect:flowExecution:view",
      "architect:flowInstance:search",
      "architect:flowInstance:view",
      "architect:flowLogLevel:add",
      "architect:flowLogLevel:delete",
      "architect:flowLogLevel:edit",
      "architect:flowLogLevel:view",
      "architect:flowLogLevelDefault:delete",
      "architect:flowLogLevelDefault:edit",
      "architect:flowLogLevelDefault:view",
      "architect:flowMilestone:add",
      "architect:flowMilestone:delete",
      "architect:flowMilestone:edit",
      "architect:flowMilestone:search",
      "architect:flowMilestone:view",
      "architect:flowOutcome:add",
      "architect:flowOutcome:edit",
      "architect:flowOutcome:search",
      "architect:flowOutcome:view",
      "architect:flowinstanceexecutiondata:edit",
      "architect:flowinstanceexecutiondata:view",
      "architect:grammar:add",
      "architect:grammar:delete",
      "architect:grammar:edit",
      "architect:grammar:view",
      "architect:job:create",
      "architect:job:view",
      "architect:jobExport:create",
      "architect:jobExport:view",
      "architect:jobValidate:create",
      "architect:jobValidate:view",
      "architect:systemPrompt:edit",
      "architect:systemPrompt:view",
      "architect:ui:view",
      "architect:userPrompt:add",
      "architect:userPrompt:delete",
      "architect:userPrompt:edit",
      "architect:userPrompt:view",
      "routing:callRoute:add",
      "routing:callRoute:delete",
      "routing:callRoute:edit",
      "routing:callRoute:search",
      "routing:callRoute:view",
      "routing:emergencyGroup:add",
      "routing:emergencyGroup:delete",
      "routing:emergencyGroup:edit",
      "routing:emergencyGroup:search",
      "routing:emergencyGroup:view",
      "routing:identityResolutionIvr:edit",
      "routing:identityResolutionIvr:view",
      "routing:schedule:add",
      "routing:schedule:delete",
      "routing:schedule:edit",
      "routing:schedule:search",
      "routing:schedule:view",
      "routing:scheduleGroup:add",
      "routing:scheduleGroup:delete",
      "routing:scheduleGroup:edit",
      "routing:scheduleGroup:search",
      "routing:scheduleGroup:view"
    ]
  },
  "assistant-copilot-variations": {
    "name": "Assistant Copilot Variations",
    "operation_count": 5,
    "oauth_scopes": [
      "assistants",
      "assistants:readonly"
    ],
    "permissions": [
      "assistants:copilot:edit",
      "assistants:copilot:view"
    ]
  },
  "audit": {
    "name": "Audit",
    "operation_count": 7,
    "oauth_scopes": [
      "audits:readonly"
    ],
    "permissions": [
      "audits:audit:view"
    ]
  },
  "authorization": {
    "name": "Authorization",
    "operation_count": 63,
    "oauth_scopes": [
      "authorization",
      "authorization:readonly"
    ],
    "permissions": [
      "authorization:defaultSearchCriteria:add",
      "authorization:defaultSearchCriteria:delete",
      "authorization:defaultSearchCriteria:view",
      "authorization:division:add",
      "authorization:division:delete",
      "authorization:division:edit",
      "authorization:divisionDeleted:view",
      "authorization:grant:add",
      "authorization:grant:delete",
      "authorization:grant:view",
      "authorization:policy:add",
      "authorization:policy:delete",
      "authorization:policy:edit",
      "authorization:policy:view",
      "authorization:role:add",
      "authorization:role:delete",
      "authorization:role:edit",
      "authorization:role:view",
      "authorization:settings:edit",
      "authorization:settings:view",
      "directory:organization:admin"
    ]
  },
  "background-assistant": {
    "name": "Background Assistant",
    "operation_count": 1,
    "oauth_scopes": [
      "authorization",
      "authorization:readonly"
    ],
    "permissions": []
  },
  "billing": {
    "name": "Billing",
    "operation_count": 3,
    "oauth_scopes": [
      "billing",
      "billing:readonly"
    ],
    "permissions": [
      "affiliateOrganization:clientBilling:view",
      "billing:meteredAppUsage:add",
      "billing:subscription:read",
      "billing:subscription:view"
    ]
  },
  "business-rules": {
    "name": "Business Rules",
    "operation_count": 46,
    "oauth_scopes": [
      "business-rules",
      "business-rules:readonly"
    ],
    "permissions": [
      "businessrules:businessRulesSchema:add",
      "businessrules:businessRulesSchema:delete",
      "businessrules:businessRulesSchema:edit",
      "businessrules:businessRulesSchema:view",
      "businessrules:decisionTable:add",
      "businessrules:decisionTable:copy",
      "businessrules:decisionTable:delete",
      "businessrules:decisionTable:edit",
      "businessrules:decisionTable:execute",
      "businessrules:decisionTable:publish",
      "businessrules:decisionTable:rollback",
      "businessrules:decisionTable:search",
      "businessrules:decisionTable:view",
      "businessrules:decisionTableExportJob:add",
      "businessrules:decisionTableExportJob:delete",
      "businessrules:decisionTableExportJob:view",
      "businessrules:decisionTableImportJob:add",
      "businessrules:decisionTableImportJob:delete",
      "businessrules:decisionTableImportJob:edit",
      "businessrules:decisionTableImportJob:view",
      "businessrules:decisionTableRow:add",
      "businessrules:decisionTableRow:delete",
      "businessrules:decisionTableRow:edit",
      "businessrules:decisionTableRow:search",
      "businessrules:decisionTableRow:view",
      "businessrules:decisionTableSnapshot:add",
      "businessrules:decisionTableSnapshot:delete",
      "routing:queue:view"
    ]
  },
  "carrier-services": {
    "name": "Carrier Services",
    "operation_count": 2,
    "oauth_scopes": [],
    "permissions": []
  },
  "case-management": {
    "name": "Case Management",
    "operation_count": 50,
    "oauth_scopes": [
      "case-management",
      "case-management:readonly"
    ],
    "permissions": [
      "caseManagement:case:add",
      "caseManagement:case:delete",
      "caseManagement:case:view",
      "caseManagement:caseAssociation:add",
      "caseManagement:caseAssociation:view",
      "caseManagement:caseDateDue:edit",
      "caseManagement:caseExternalContact:view",
      "caseManagement:caseOwner:edit",
      "caseManagement:casePriority:edit",
      "caseManagement:caseReference:view",
      "caseManagement:caseSummary:edit",
      "caseManagement:caseplan:add",
      "caseManagement:caseplan:delete",
      "caseManagement:caseplan:edit",
      "caseManagement:caseplan:publish",
      "caseManagement:caseplan:version",
      "caseManagement:caseplan:view",
      "caseManagement:caseplanDataSchemas:add",
      "caseManagement:caseplanDataSchemas:delete",
      "caseManagement:caseplanDataSchemas:edit",
      "caseManagement:caseplanDataSchemas:view",
      "caseManagement:caseplanIntakeSettings:edit",
      "caseManagement:caseplanIntakeSettings:view",
      "caseManagement:comment:add",
      "caseManagement:comment:view",
      "caseManagement:commentSelf:delete",
      "caseManagement:queryJob:add",
      "caseManagement:queryJob:view",
      "caseManagement:queryJobResults:view",
      "caseManagement:stage:view",
      "caseManagement:stageplan:add",
      "caseManagement:stageplan:delete",
      "caseManagement:stageplan:edit",
      "caseManagement:stageplan:reposition",
      "caseManagement:stageplan:view",
      "caseManagement:step:view",
      "caseManagement:stepplan:edit",
      "caseManagement:stepplan:view",
      "caseManagement:terminateJob:add",
      "caseManagement:terminateJob:view"
    ]
  },
  "chat": {
    "name": "Chat",
    "operation_count": 34,
    "oauth_scopes": [
      "organization",
      "organization:readonly"
    ],
    "permissions": [
      "chat:1on1:edit",
      "chat:1on1:view",
      "chat:1on1Message:add",
      "chat:1on1Message:delete",
      "chat:1on1Message:view",
      "chat:chat:access",
      "chat:participant:add",
      "chat:participant:delete",
      "chat:reactions:edit",
      "chat:room:add",
      "chat:room:edit",
      "chat:room:view",
      "chat:roomMessage:add",
      "chat:roomMessage:delete",
      "chat:roomMessage:edit",
      "chat:setting:edit",
      "chat:setting:view",
      "chat:usersettings:edit",
      "chat:usersettings:view"
    ]
  },
  "coaching": {
    "name": "Coaching",
    "operation_count": 21,
    "oauth_scopes": [
      "coaching",
      "coaching:readonly"
    ],
    "permissions": [
      "coaching:annotation:add",
      "coaching:annotation:delete",
      "coaching:annotation:edit",
      "coaching:annotation:view",
      "coaching:appointment:add",
      "coaching:appointment:delete",
      "coaching:appointment:edit",
      "coaching:appointment:view",
      "coaching:appointmentConversation:add",
      "coaching:appointmentOnSchedule:add",
      "coaching:appointmentStatus:edit",
      "coaching:appointmentStatus:view",
      "coaching:notification:view",
      "coaching:privateAnnotation:add",
      "coaching:privateAnnotation:delete",
      "coaching:privateAnnotation:edit",
      "coaching:privateAnnotation:view",
      "coaching:scheduleSlot:view",
      "coaching:scheduleSlotJob:add",
      "coaching:scheduleSlotJob:view"
    ]
  },
  "content-management": {
    "name": "Content Management",
    "operation_count": 36,
    "oauth_scopes": [
      "content-management",
      "content-management:readonly"
    ],
    "permissions": [
      "content_management_user"
    ]
  },
  "conversations": {
    "name": "Conversations",
    "operation_count": 309,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "conversations",
      "conversations:readonly",
      "messaging",
      "messaging:readonly"
    ],
    "permissions": [
      "analytics:agentConversationDetail:view",
      "analytics:conversationAggregate:view",
      "analytics:conversationDetail:view",
      "analytics:conversationProperties:index",
      "analytics:queueObservation:view",
      "conversation:accessAttributes:edit",
      "conversation:accessAttributes:view",
      "conversation:agentchecklist:edit",
      "conversation:agentchecklist:view",
      "conversation:agentlessCall:add",
      "conversation:agentlessEmail:send",
      "conversation:cachedMedia:delete",
      "conversation:cachedMedia:view",
      "conversation:call:add",
      "conversation:call:assign",
      "conversation:call:barge",
      "conversation:call:coach",
      "conversation:call:deleteMandatoryPostFlowAction",
      "conversation:call:monitor",
      "conversation:call:pull",
      "conversation:call:record",
      "conversation:call:setMandatoryPostFlowAction",
      "conversation:callback:assign",
      "conversation:callback:create",
      "conversation:callback:edit",
      "conversation:callback:pull",
      "conversation:cobrowse:add",
      "conversation:cobrowseVoice:add",
      "conversation:communication:blindTransfer",
      "conversation:communication:blindTransferAgent",
      "conversation:communication:blindTransferExternal",
      "conversation:communication:blindTransferExternalContact",
      "conversation:communication:blindTransferQueue",
      "conversation:communication:consultTransfer",
      "conversation:communication:consultTransferAgent",
      "conversation:communication:consultTransferExternal",
      "conversation:communication:consultTransferExternalContact",
      "conversation:communication:consultTransferQueue",
      "conversation:communication:disconnect",
      "conversation:communication:reconnect",
      "conversation:communication:view",
      "conversation:conference:add",
      "conversation:customAttributes:delete",
      "conversation:customAttributes:edit",
      "conversation:customAttributes:schemaAdd",
      "conversation:customAttributes:schemaEdit",
      "conversation:customAttributes:schemaView",
      "conversation:customAttributes:view",
      "conversation:email:assign",
      "conversation:email:create",
      "conversation:email:park",
      "conversation:email:pull",
      "conversation:email:send",
      "conversation:emailAttachment:add",
      "conversation:emailDraft:add",
      "conversation:emailDraft:delete",
      "conversation:emailDraft:edit",
      "conversation:emailSummary:add",
      "conversation:encryptionKey:edit",
      "conversation:encryptionKey:view",
      "conversation:externalTag:edit",
      "conversation:internalMessaging:create",
      "conversation:internalMessaging:setupWithUser",
      "conversation:internalMessaging:view",
      "conversation:message:assign",
      "conversation:message:create",
      "conversation:message:monitor",
      "conversation:message:park",
      "conversation:message:pull",
      "conversation:message:receive",
      "conversation:message:takeover",
      "conversation:message:view",
      "conversation:messageMedia:view",
      "conversation:participant:attributesedit",
      "conversation:participant:attributesview",
      "conversation:participant:wrapup",
      "conversation:recording:pauseOthers",
      "conversation:recording:snippetRecord",
      "conversation:screenMonitor:view",
      "conversation:settings:edit",
      "conversation:settings:view",
      "conversation:socialmedia:create",
      "conversation:suggestion:edit",
      "conversation:suggestion:view",
      "conversation:suggestionEngagement:add",
      "conversation:suggestionFeedback:add",
      "conversation:summary:add",
      "conversation:summary:view",
      "conversation:summaryEngagement:edit",
      "conversation:summaryFeedback:add",
      "conversation:summaryFeedback:edit",
      "conversation:threadingTimeline:edit",
      "conversation:threadingTimeline:view",
      "conversation:utilizationLabel:edit",
      "conversation:webchat:assign",
      "conversation:webchat:pull",
      "conversation:webmessaging:create",
      "conversation:webmessaging:view",
      "externalContacts:conversation:viewAll",
      "messaging:XIntegration:add",
      "messaging:XIntegration:edit",
      "messaging:appleIntegration:add",
      "messaging:appleIntegration:edit",
      "messaging:conversationInstagramIntegration:add",
      "messaging:identityResolutionApple:edit",
      "messaging:identityResolutionApple:view",
      "messaging:identityResolutionFacebook:edit",
      "messaging:identityResolutionFacebook:view",
      "messaging:identityResolutionInstagram:edit",
      "messaging:identityResolutionInstagram:view",
      "messaging:identityResolutionOpen:edit",
      "messaging:identityResolutionOpen:view",
      "messaging:identityResolutionWhatsApp:edit",
      "messaging:identityResolutionWhatsApp:view",
      "messaging:identityResolutionX:edit",
      "messaging:identityResolutionX:view",
      "messaging:integration:add",
      "messaging:integration:delete",
      "messaging:integration:edit",
      "messaging:integration:view",
      "messaging:setting:add",
      "messaging:setting:delete",
      "messaging:setting:edit",
      "messaging:setting:view",
      "messaging:supportedContent:add",
      "messaging:supportedContent:delete",
      "messaging:supportedContent:edit",
      "messaging:supportedContent:view",
      "messaging:whatsappIntegration:add",
      "video:video:access"
    ]
  },
  "data-extensions": {
    "name": "Data Extensions",
    "operation_count": 3,
    "oauth_scopes": [
      "data-extensions"
    ],
    "permissions": [
      "externalContacts:customFields:view"
    ]
  },
  "data-privacy": {
    "name": "Data Privacy",
    "operation_count": 6,
    "oauth_scopes": [
      "data-privacy",
      "data-privacy:readonly"
    ],
    "permissions": [
      "dataprivacy:maskingrule:add",
      "dataprivacy:maskingrule:delete",
      "dataprivacy:maskingrule:edit",
      "dataprivacy:maskingrule:execute",
      "dataprivacy:maskingrule:view"
    ]
  },
  "dependencies": {
    "name": "Dependencies",
    "operation_count": 3,
    "oauth_scopes": [
      "dependencies:readonly"
    ],
    "permissions": [
      "dependencies:dependency:view"
    ]
  },
  "downloads": {
    "name": "Downloads",
    "operation_count": 1,
    "oauth_scopes": [],
    "permissions": []
  },
  "emails": {
    "name": "Emails",
    "operation_count": 5,
    "oauth_scopes": [
      "conversations",
      "conversations:readonly"
    ],
    "permissions": [
      "conversation:emailThreadingSettings:edit",
      "conversation:emailThreadingSettings:view",
      "conversation:settings:edit",
      "conversation:settings:view"
    ]
  },
  "employee-engagement": {
    "name": "Employee Engagement",
    "operation_count": 6,
    "oauth_scopes": [
      "employee-engagement",
      "employee-engagement:readonly"
    ],
    "permissions": [
      "engagement:celebration:delete",
      "engagement:celebration:edit",
      "engagement:celebration:view",
      "engagement:recognition:add",
      "engagement:recognition:view"
    ]
  },
  "events": {
    "name": "Events",
    "operation_count": 4,
    "oauth_scopes": [
      "conversations",
      "presence",
      "routing"
    ],
    "permissions": [
      "conversation:conversation:inject",
      "presence:userPresence:inject",
      "routing:customKpiAttribution:inject",
      "routing:routingstatus:inject"
    ]
  },
  "external-contacts": {
    "name": "External Contacts",
    "operation_count": 145,
    "oauth_scopes": [
      "external-contacts",
      "external-contacts:readonly"
    ],
    "permissions": [
      "externalContacts:contact:add",
      "externalContacts:contact:delete",
      "externalContacts:contact:edit",
      "externalContacts:contact:enrich",
      "externalContacts:contact:search",
      "externalContacts:contact:view",
      "externalContacts:contact:viewAll",
      "externalContacts:conversation:associate",
      "externalContacts:customFields:add",
      "externalContacts:customFields:edit",
      "externalContacts:customFields:view",
      "externalContacts:export:add",
      "externalContacts:export:view",
      "externalContacts:externalOrganization:add",
      "externalContacts:externalOrganization:delete",
      "externalContacts:externalOrganization:edit",
      "externalContacts:externalOrganization:enrich",
      "externalContacts:externalOrganization:search",
      "externalContacts:externalOrganization:view",
      "externalContacts:externalOrganization:viewAll",
      "externalContacts:externalSource:add",
      "externalContacts:externalSource:delete",
      "externalContacts:externalSource:edit",
      "externalContacts:externalSource:view",
      "externalContacts:graphCluster:merge",
      "externalContacts:graphCluster:view",
      "externalContacts:graphClusterScan:view",
      "externalContacts:graphSettingsGlobal:edit",
      "externalContacts:graphSettingsGlobal:view",
      "externalContacts:identity:merge",
      "externalContacts:identity:promote",
      "externalContacts:importCsvJob:add",
      "externalContacts:importCsvSettings:add",
      "externalContacts:importCsvSettings:delete",
      "externalContacts:importCsvSettings:edit",
      "externalContacts:importCsvSettings:view",
      "externalContacts:importCsvUpload:add",
      "externalContacts:importCsvUpload:view",
      "externalContacts:importJob:add",
      "externalContacts:importJob:edit",
      "externalContacts:importJob:view",
      "externalContacts:importJob:viewAll",
      "externalContacts:importSettings:add",
      "externalContacts:importSettings:delete",
      "externalContacts:importSettings:edit",
      "externalContacts:importSettings:view",
      "externalContacts:importSettings:viewAll",
      "externalContacts:segmentAssignment:add",
      "externalContacts:segmentAssignment:delete",
      "externalContacts:segmentAssignment:view",
      "externalContacts:session:view",
      "relate:contact:add",
      "relate:contact:delete",
      "relate:contact:edit",
      "relate:contact:view",
      "relate:conversation:associate",
      "relate:externalOrganization:add",
      "relate:externalOrganization:delete",
      "relate:externalOrganization:edit",
      "relate:externalOrganization:view"
    ]
  },
  "fax": {
    "name": "Fax",
    "operation_count": 9,
    "oauth_scopes": [
      "fax",
      "fax:readonly"
    ],
    "permissions": [
      "conversation:fax:send",
      "directory:organization:admin"
    ]
  },
  "flows": {
    "name": "Flows",
    "operation_count": 7,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly"
    ],
    "permissions": [
      "analytics:flowAggregate:view",
      "analytics:flowObservation:view"
    ]
  },
  "gamification": {
    "name": "Gamification",
    "operation_count": 78,
    "oauth_scopes": [
      "employee-performance",
      "employee-performance:readonly",
      "gamification",
      "gamification:readonly"
    ],
    "permissions": [
      "employeePerformance:externalMetricData:add",
      "employeePerformance:externalMetricDefinition:add",
      "employeePerformance:externalMetricDefinition:delete",
      "employeePerformance:externalMetricDefinition:edit",
      "employeePerformance:externalMetricDefinition:view",
      "gamification:agentProfileMembership:view",
      "gamification:contest:add",
      "gamification:contest:delete",
      "gamification:contest:deleteAll",
      "gamification:contest:edit",
      "gamification:contest:editAll",
      "gamification:contest:view",
      "gamification:contest:viewAll",
      "gamification:contestPrizeImage:upload",
      "gamification:contestStatus:edit",
      "gamification:contestStatus:editAll",
      "gamification:insights:view",
      "gamification:insights:viewAll",
      "gamification:leaderboard:view",
      "gamification:leaderboard:viewAll",
      "gamification:profile:update",
      "gamification:profile:view",
      "gamification:scorecard:view",
      "gamification:scorecard:viewAll"
    ]
  },
  "general-data-protection-regulation": {
    "name": "General Data Protection Regulation",
    "operation_count": 4,
    "oauth_scopes": [
      "gdpr",
      "gdpr:readonly"
    ],
    "permissions": [
      "gdpr:request:add",
      "gdpr:request:view",
      "gdpr:subject:view"
    ]
  },
  "geolocation": {
    "name": "Geolocation",
    "operation_count": 4,
    "oauth_scopes": [
      "geolocation",
      "geolocation:readonly"
    ],
    "permissions": [
      "geolocation:settings:edit"
    ]
  },
  "greetings": {
    "name": "Greetings",
    "operation_count": 19,
    "oauth_scopes": [
      "greetings",
      "greetings:readonly"
    ],
    "permissions": [
      "greetings:greeting:download",
      "greetings:groupGreeting:download"
    ]
  },
  "groups": {
    "name": "Groups",
    "operation_count": 14,
    "oauth_scopes": [
      "groups",
      "groups:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "directory:group:add",
      "directory:group:delete",
      "directory:group:edit"
    ]
  },
  "identity-provider": {
    "name": "Identity Provider",
    "operation_count": 38,
    "oauth_scopes": [
      "identity-providers",
      "identity-providers:readonly"
    ],
    "permissions": [
      "sso:provider:add",
      "sso:provider:delete",
      "sso:provider:edit",
      "sso:provider:view"
    ]
  },
  "infrastructure-as-code": {
    "name": "Infrastructure as Code",
    "operation_count": 5,
    "oauth_scopes": [
      "infrastructureascode",
      "infrastructureascode:readonly"
    ],
    "permissions": [
      "infrastructureascode:accelerator:view",
      "infrastructureascode:job:add",
      "infrastructureascode:job:view"
    ]
  },
  "integrations": {
    "name": "Integrations",
    "operation_count": 86,
    "oauth_scopes": [
      "integrations",
      "integrations:readonly",
      "presence",
      "textbots",
      "textbots:readonly",
      "upload"
    ],
    "permissions": [
      "bridge:actions:execute",
      "bridge:actions:view",
      "integration:botconnector:edit",
      "integration:botconnector:view",
      "integration:presence:edit",
      "integration:unifiedCommunications:view",
      "integrations:action:add",
      "integrations:action:delete",
      "integrations:action:edit",
      "integrations:action:execute",
      "integrations:action:view",
      "integrations:actionCertificate:view",
      "integrations:actionFunction:edit",
      "integrations:actionFunction:view",
      "integrations:integration:add",
      "integrations:integration:delete",
      "integrations:integration:edit",
      "integrations:integration:view"
    ]
  },
  "intents": {
    "name": "Intents",
    "operation_count": 17,
    "oauth_scopes": [
      "external-contacts",
      "external-contacts:readonly"
    ],
    "permissions": [
      "externalContacts:customerIntentAssignments:add",
      "externalContacts:customerIntentAssignments:view",
      "externalContacts:customerIntentTaxonomy:add",
      "externalContacts:customerIntentTaxonomy:delete",
      "externalContacts:customerIntentTaxonomy:edit",
      "externalContacts:customerIntentTaxonomy:view"
    ]
  },
  "journey": {
    "name": "Journey",
    "operation_count": 87,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "external-contacts",
      "external-contacts:readonly",
      "journey",
      "journey:readonly"
    ],
    "permissions": [
      "analytics:journeyAggregate:view",
      "externalContacts:segmentAssignment:add",
      "externalContacts:segmentAssignment:delete",
      "externalContacts:segmentAssignment:view",
      "externalContacts:session:view",
      "journey:actionmap:add",
      "journey:actionmap:delete",
      "journey:actionmap:edit",
      "journey:actionmap:view",
      "journey:actionmapEstimate:view",
      "journey:actionmapEstimateJob:add",
      "journey:actionmapEstimateJob:view",
      "journey:actiontarget:view",
      "journey:actiontemplate:add",
      "journey:actiontemplate:delete",
      "journey:actiontemplate:edit",
      "journey:actiontemplate:view",
      "journey:dataDetails:view",
      "journey:event:view",
      "journey:eventDefinition:view",
      "journey:externalEvents:activate",
      "journey:externalEvents:edit",
      "journey:externalEvents:view",
      "journey:externalEventsConfiguration:add",
      "journey:externalEventsConfiguration:delete",
      "journey:externalEventsConfiguration:edit",
      "journey:externalEventsConfiguration:view",
      "journey:externalEventsEvent:add",
      "journey:externalEventsSchema:add",
      "journey:externalEventsSchema:delete",
      "journey:externalEventsSchema:edit",
      "journey:externalEventsSchema:view",
      "journey:flowpaths:view",
      "journey:outcomepredictor:add",
      "journey:outcomepredictor:delete",
      "journey:outcomepredictor:view",
      "journey:outcomescores:view",
      "journey:segment:add",
      "journey:segment:delete",
      "journey:segment:edit",
      "journey:segment:view",
      "journey:session:view",
      "journey:views:add",
      "journey:views:delete",
      "journey:views:edit",
      "journey:views:view",
      "journey:viewsEffort:view",
      "journey:viewsEncodings:view",
      "journey:viewsJobs:add",
      "journey:viewsJobs:edit",
      "journey:viewsJobs:view",
      "journey:viewsResults:view",
      "journey:viewsSchedule:add",
      "journey:viewsSchedule:delete",
      "journey:viewsSchedule:edit",
      "journey:viewsSchedule:view"
    ]
  },
  "knowledge": {
    "name": "Knowledge",
    "operation_count": 130,
    "oauth_scopes": [
      "knowledge",
      "knowledge:readonly",
      "upload"
    ],
    "permissions": [
      "knowledge:category:add",
      "knowledge:category:delete",
      "knowledge:category:edit",
      "knowledge:category:view",
      "knowledge:connection:add",
      "knowledge:connection:delete",
      "knowledge:connection:edit",
      "knowledge:connection:view",
      "knowledge:connectionOptions:view",
      "knowledge:document:add",
      "knowledge:document:delete",
      "knowledge:document:edit",
      "knowledge:document:upload",
      "knowledge:document:view",
      "knowledge:documentAnswer:view",
      "knowledge:documentCopy:add",
      "knowledge:documentPresentation:add",
      "knowledge:documentVersion:add",
      "knowledge:documentVersion:view",
      "knowledge:documentView:add",
      "knowledge:exportJob:add",
      "knowledge:exportJob:delete",
      "knowledge:exportJob:view",
      "knowledge:feedback:create",
      "knowledge:feedback:edit",
      "knowledge:feedback:view",
      "knowledge:groups:edit",
      "knowledge:groups:view",
      "knowledge:importExportOperationsList:view",
      "knowledge:importJob:add",
      "knowledge:importJob:delete",
      "knowledge:importJob:edit",
      "knowledge:importJob:view",
      "knowledge:integrationOptions:view",
      "knowledge:integrationSource:add",
      "knowledge:integrationSource:delete",
      "knowledge:integrationSource:edit",
      "knowledge:integrationSource:view",
      "knowledge:knowledgeSetting:add",
      "knowledge:knowledgeSetting:delete",
      "knowledge:knowledgeSetting:edit",
      "knowledge:knowledgeSetting:search",
      "knowledge:knowledgeSetting:searchPreview",
      "knowledge:knowledgeSetting:view",
      "knowledge:knowledgebase:add",
      "knowledge:knowledgebase:delete",
      "knowledge:knowledgebase:edit",
      "knowledge:knowledgebase:search",
      "knowledge:knowledgebase:view",
      "knowledge:label:add",
      "knowledge:label:delete",
      "knowledge:label:edit",
      "knowledge:label:view",
      "knowledge:search:edit",
      "knowledge:source:add",
      "knowledge:source:delete",
      "knowledge:source:edit",
      "knowledge:source:view",
      "knowledge:sourceFileCount:view",
      "knowledge:sourceTagList:view",
      "knowledge:syncJob:add",
      "knowledge:syncJob:delete",
      "knowledge:syncJob:edit",
      "knowledge:syncJob:view",
      "knowledge:synchronization:add",
      "knowledge:synchronization:deleteFile",
      "knowledge:synchronization:edit",
      "knowledge:synchronization:upload",
      "knowledge:synchronization:view",
      "knowledge:synchronizationFileDeletion:delete",
      "knowledge:synchronizationFileDeletion:view",
      "knowledge:synchronizationFileUpload:delete",
      "knowledge:synchronizationFileUpload:view",
      "knowledge:uploadSourceUrlJob:add",
      "knowledge:uploadSourceUrlJob:view"
    ]
  },
  "language-understanding": {
    "name": "Language Understanding",
    "operation_count": 40,
    "oauth_scopes": [
      "dialog",
      "dialog:readonly",
      "language-understanding",
      "language-understanding:readonly"
    ],
    "permissions": [
      "dialog:bot:add",
      "dialog:bot:delete",
      "dialog:bot:edit",
      "dialog:bot:view",
      "dialog:botVersion:add",
      "dialog:botVersion:delete",
      "dialog:botVersion:edit",
      "dialog:botVersion:view",
      "languageUnderstanding:draft:add",
      "languageUnderstanding:draft:delete",
      "languageUnderstanding:draft:edit",
      "languageUnderstanding:draft:view",
      "languageUnderstanding:feedback:add",
      "languageUnderstanding:feedback:delete",
      "languageUnderstanding:feedback:view",
      "languageUnderstanding:ignoredPhrase:add",
      "languageUnderstanding:ignoredPhrase:delete",
      "languageUnderstanding:ignoredPhrase:view",
      "languageUnderstanding:ignoredTopic:add",
      "languageUnderstanding:ignoredTopic:delete",
      "languageUnderstanding:ignoredTopic:view",
      "languageUnderstanding:miner:add",
      "languageUnderstanding:miner:delete",
      "languageUnderstanding:miner:execute",
      "languageUnderstanding:miner:view",
      "languageUnderstanding:minerIntent:view",
      "languageUnderstanding:nluDomain:add",
      "languageUnderstanding:nluDomain:delete",
      "languageUnderstanding:nluDomain:edit",
      "languageUnderstanding:nluDomain:view",
      "languageUnderstanding:nluDomainVersion:add",
      "languageUnderstanding:nluDomainVersion:delete",
      "languageUnderstanding:nluDomainVersion:edit",
      "languageUnderstanding:nluDomainVersion:view",
      "languageUnderstanding:settings:view"
    ]
  },
  "languages": {
    "name": "Languages",
    "operation_count": 8,
    "oauth_scopes": [
      "routing",
      "routing:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "routing:skill:manage"
    ]
  },
  "learning": {
    "name": "Learning",
    "operation_count": 37,
    "oauth_scopes": [
      "learning",
      "learning:readonly"
    ],
    "permissions": [
      "learning:assignment:add",
      "learning:assignment:delete",
      "learning:assignment:editOwn",
      "learning:assignment:reschedule",
      "learning:assignment:reset",
      "learning:assignment:view",
      "learning:assignment:viewOwn",
      "learning:assignmentOnSchedule:add",
      "learning:coverart:view",
      "learning:externalAssignment:edit",
      "learning:module:add",
      "learning:module:delete",
      "learning:module:edit",
      "learning:module:preview",
      "learning:module:publish",
      "learning:module:view",
      "learning:rule:edit",
      "learning:rule:view",
      "learning:scheduleSlot:view",
      "learning:scheduleSlotJob:add",
      "learning:scheduleSlotJob:view",
      "learning:scorm:add",
      "learning:scorm:view"
    ]
  },
  "license": {
    "name": "License",
    "operation_count": 9,
    "oauth_scopes": [
      "license",
      "license:readonly"
    ],
    "permissions": [
      "authorization:grant:add",
      "authorization:license:view"
    ]
  },
  "locations": {
    "name": "Locations",
    "operation_count": 8,
    "oauth_scopes": [
      "locations",
      "locations:readonly",
      "search:readonly"
    ],
    "permissions": [
      "directory:location:add",
      "directory:location:delete",
      "directory:location:edit"
    ]
  },
  "log-capture": {
    "name": "Log Capture",
    "operation_count": 7,
    "oauth_scopes": [
      "logcapture",
      "logcapture:readonly"
    ],
    "permissions": [
      "troubleshooting:logCapture:add",
      "troubleshooting:logCapture:delete",
      "troubleshooting:logCapture:view"
    ]
  },
  "messaging": {
    "name": "Messaging",
    "operation_count": 13,
    "oauth_scopes": [
      "messaging-platform",
      "messaging-platform:readonly"
    ],
    "permissions": [
      "messaging:setting:add",
      "messaging:setting:delete",
      "messaging:setting:edit",
      "messaging:setting:view",
      "messaging:supportedContent:add",
      "messaging:supportedContent:delete",
      "messaging:supportedContent:edit",
      "messaging:supportedContent:view"
    ]
  },
  "notifications": {
    "name": "Notifications",
    "operation_count": 8,
    "oauth_scopes": [
      "notifications"
    ],
    "permissions": []
  },
  "oauth": {
    "name": "OAuth",
    "operation_count": 13,
    "oauth_scopes": [
      "oauth",
      "oauth:readonly"
    ],
    "permissions": [
      "oauth:client:add",
      "oauth:client:authorize",
      "oauth:client:delete",
      "oauth:client:edit",
      "oauth:client:view",
      "usage:client:view"
    ]
  },
  "objects": {
    "name": "Objects",
    "operation_count": 14,
    "oauth_scopes": [
      "authorization",
      "authorization:readonly"
    ],
    "permissions": [
      "authorization:defaultSearchCriteria:add",
      "authorization:defaultSearchCriteria:delete",
      "authorization:defaultSearchCriteria:view",
      "authorization:division:add",
      "authorization:division:delete",
      "authorization:division:edit",
      "authorization:divisionDeleted:view",
      "authorization:grant:add"
    ]
  },
  "operational-events": {
    "name": "Operational Events",
    "operation_count": 4,
    "oauth_scopes": [
      "usage",
      "usage:readonly"
    ],
    "permissions": [
      "usage:events:view"
    ]
  },
  "organization": {
    "name": "Organization",
    "operation_count": 19,
    "oauth_scopes": [
      "organization",
      "organization:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "directory:organization:admin",
      "limits:organization:view"
    ]
  },
  "organization-authorization": {
    "name": "Organization Authorization",
    "operation_count": 46,
    "oauth_scopes": [
      "organization-authorization",
      "organization-authorization:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "authorization:audit:view",
      "authorization:orgTrustee:add",
      "authorization:orgTrustee:delete",
      "authorization:orgTrustee:edit",
      "authorization:orgTrustee:view",
      "authorization:orgTrusteeClonedUser:add",
      "authorization:orgTrusteeClonedUser:delete",
      "authorization:orgTrusteeClonedUser:view",
      "authorization:orgTrusteeGroup:add",
      "authorization:orgTrusteeGroup:delete",
      "authorization:orgTrusteeGroup:edit",
      "authorization:orgTrusteeGroup:view",
      "authorization:orgTrusteeUser:add",
      "authorization:orgTrusteeUser:delete",
      "authorization:orgTrusteeUser:edit",
      "authorization:orgTrusteeUser:view",
      "authorization:orgTrustor:delete",
      "authorization:orgTrustor:view",
      "directory:user:delete",
      "directory:user:view"
    ]
  },
  "outbound": {
    "name": "Outbound",
    "operation_count": 180,
    "oauth_scopes": [
      "outbound",
      "outbound:readonly",
      "upload"
    ],
    "permissions": [
      "directory:user:view",
      "outbound:attemptLimits:add",
      "outbound:attemptLimits:delete",
      "outbound:attemptLimits:edit",
      "outbound:attemptLimits:view",
      "outbound:callableTimeSet:add",
      "outbound:callableTimeSet:delete",
      "outbound:callableTimeSet:edit",
      "outbound:callableTimeSet:view",
      "outbound:campaign:add",
      "outbound:campaign:delete",
      "outbound:campaign:deleteSchedule",
      "outbound:campaign:edit",
      "outbound:campaign:editSchedule",
      "outbound:campaign:recycle",
      "outbound:campaign:search",
      "outbound:campaign:start",
      "outbound:campaign:stop",
      "outbound:campaign:view",
      "outbound:campaign:viewSchedule",
      "outbound:campaignDiagnostic:view",
      "outbound:campaignDiagnosticCurrentState:view",
      "outbound:campaignRule:add",
      "outbound:campaignRule:delete",
      "outbound:campaignRule:edit",
      "outbound:campaignRule:view",
      "outbound:campaignSequence:add",
      "outbound:campaignSequence:delete",
      "outbound:campaignSequence:edit",
      "outbound:campaignSequence:view",
      "outbound:campaignSequenceSchedule:delete",
      "outbound:campaignSequenceSchedule:edit",
      "outbound:campaignSequenceSchedule:view",
      "outbound:contact:add",
      "outbound:contact:delete",
      "outbound:contact:edit",
      "outbound:contact:view",
      "outbound:contactList:add",
      "outbound:contactList:delete",
      "outbound:contactList:edit",
      "outbound:contactList:search",
      "outbound:contactList:upload",
      "outbound:contactList:view",
      "outbound:contactListFilter:add",
      "outbound:contactListFilter:delete",
      "outbound:contactListFilter:edit",
      "outbound:contactListFilter:view",
      "outbound:contactListTemplate:add",
      "outbound:contactListTemplate:delete",
      "outbound:contactListTemplate:edit",
      "outbound:contactListTemplate:view",
      "outbound:digitalRuleSet:add",
      "outbound:digitalRuleSet:delete",
      "outbound:digitalRuleSet:edit",
      "outbound:digitalRuleSet:view",
      "outbound:dnc:add",
      "outbound:dnc:delete",
      "outbound:dnc:edit",
      "outbound:dnc:view",
      "outbound:dncList:add",
      "outbound:dncList:delete",
      "outbound:dncList:edit",
      "outbound:dncList:search",
      "outbound:dncList:upload",
      "outbound:dncList:view",
      "outbound:emailCampaign:add",
      "outbound:emailCampaign:delete",
      "outbound:emailCampaign:deleteSchedule",
      "outbound:emailCampaign:edit",
      "outbound:emailCampaign:editSchedule",
      "outbound:emailCampaign:recycle",
      "outbound:emailCampaign:search",
      "outbound:emailCampaign:start",
      "outbound:emailCampaign:stop",
      "outbound:emailCampaign:view",
      "outbound:emailCampaign:viewSchedule",
      "outbound:emailCampaignSchedule:delete",
      "outbound:emailCampaignSchedule:edit",
      "outbound:emailCampaignSchedule:view",
      "outbound:eventLog:view",
      "outbound:fileSpecificationTemplate:add",
      "outbound:fileSpecificationTemplate:delete",
      "outbound:fileSpecificationTemplate:edit",
      "outbound:fileSpecificationTemplate:view",
      "outbound:importTemplate:add",
      "outbound:importTemplate:delete",
      "outbound:importTemplate:edit",
      "outbound:importTemplate:view",
      "outbound:lineDistribution:view",
      "outbound:messagingCampaign:add",
      "outbound:messagingCampaign:delete",
      "outbound:messagingCampaign:deleteSchedule",
      "outbound:messagingCampaign:edit",
      "outbound:messagingCampaign:editSchedule",
      "outbound:messagingCampaign:recycle",
      "outbound:messagingCampaign:search",
      "outbound:messagingCampaign:start",
      "outbound:messagingCampaign:stop",
      "outbound:messagingCampaign:view",
      "outbound:messagingCampaign:viewSchedule",
      "outbound:messagingCampaignSchedule:delete",
      "outbound:messagingCampaignSchedule:edit",
      "outbound:messagingCampaignSchedule:view",
      "outbound:performance:view",
      "outbound:responseSet:add",
      "outbound:responseSet:delete",
      "outbound:responseSet:edit",
      "outbound:responseSet:view",
      "outbound:ruleSet:add",
      "outbound:ruleSet:delete",
      "outbound:ruleSet:edit",
      "outbound:ruleSet:view",
      "outbound:schedule:delete",
      "outbound:schedule:edit",
      "outbound:schedule:view",
      "outbound:settings:edit",
      "outbound:settings:view",
      "outbound:whatsAppCampaign:add",
      "outbound:whatsAppCampaign:delete",
      "outbound:whatsAppCampaign:deleteSchedule",
      "outbound:whatsAppCampaign:edit",
      "outbound:whatsAppCampaign:editSchedule",
      "outbound:whatsAppCampaign:recycle",
      "outbound:whatsAppCampaign:search",
      "outbound:whatsAppCampaign:start",
      "outbound:whatsAppCampaign:stop",
      "outbound:whatsAppCampaign:view",
      "outbound:whatsAppCampaign:viewSchedule",
      "outbound:whatsAppCampaignSchedule:delete",
      "outbound:whatsAppCampaignSchedule:edit",
      "outbound:whatsAppCampaignSchedule:view",
      "outbound:wrapUpCodeMapping:edit",
      "outbound:wrapUpCodeMapping:view",
      "routing:queue:view"
    ]
  },
  "presence": {
    "name": "Presence",
    "operation_count": 27,
    "oauth_scopes": [
      "presence",
      "presence:readonly"
    ],
    "permissions": [
      "presence:presenceDefinition:add",
      "presence:presenceDefinition:delete",
      "presence:presenceDefinition:edit",
      "presence:presenceDefinition:view",
      "presence:settings:edit",
      "presence:settings:view",
      "presence:source:add",
      "presence:source:delete",
      "presence:source:edit",
      "presence:source:view",
      "presence:userPresence:edit",
      "presence:userPrimarySource:edit",
      "presence:userPrimarySource:view"
    ]
  },
  "process-automation": {
    "name": "Process Automation",
    "operation_count": 13,
    "oauth_scopes": [
      "process-automation",
      "process-automation:readonly"
    ],
    "permissions": [
      "processautomation:trigger:add",
      "processautomation:trigger:delete",
      "processautomation:trigger:edit",
      "processautomation:trigger:test",
      "processautomation:trigger:view"
    ]
  },
  "quality": {
    "name": "Quality",
    "operation_count": 76,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "quality",
      "quality:readonly",
      "search:readonly"
    ],
    "permissions": [
      "analytics:evaluationAggregate:view",
      "analytics:surveyAggregate:view",
      "audits:interactionDetails:view",
      "quality:calibration:add",
      "quality:calibration:delete",
      "quality:calibration:edit",
      "quality:calibration:view",
      "quality:evaluation:add",
      "quality:evaluation:assign",
      "quality:evaluation:delete",
      "quality:evaluation:edit",
      "quality:evaluation:editAgentSignoff",
      "quality:evaluation:editScore",
      "quality:evaluation:release",
      "quality:evaluation:searchAny",
      "quality:evaluation:view",
      "quality:evaluationForm:add",
      "quality:evaluationForm:aiScoringEdit",
      "quality:evaluationForm:delete",
      "quality:evaluationForm:edit",
      "quality:evaluationForm:search",
      "quality:evaluationForm:view",
      "quality:scoringRule:add",
      "quality:scoringRule:delete",
      "quality:scoringRule:edit",
      "quality:scoringRule:view",
      "quality:survey:add",
      "quality:survey:view",
      "quality:surveyForm:add",
      "quality:surveyForm:delete",
      "quality:surveyForm:disable",
      "quality:surveyForm:edit",
      "quality:surveyForm:search",
      "quality:surveyForm:view"
    ]
  },
  "recording": {
    "name": "Recording",
    "operation_count": 59,
    "oauth_scopes": [
      "conversations",
      "quality",
      "quality:readonly",
      "recordings",
      "recordings:readonly"
    ],
    "permissions": [
      "recording:annotation:add",
      "recording:annotation:delete",
      "recording:annotation:edit",
      "recording:annotation:view",
      "recording:crossPlatformRetentionPolicy:add",
      "recording:crossPlatformRetentionPolicy:delete",
      "recording:crossPlatformRetentionPolicy:edit",
      "recording:crossPlatformRetentionPolicy:view",
      "recording:deletionProtection:apply",
      "recording:deletionProtection:revoke",
      "recording:encryptionKey:edit",
      "recording:encryptionKey:view",
      "recording:job:add",
      "recording:job:delete",
      "recording:job:edit",
      "recording:job:view",
      "recording:orphan:delete",
      "recording:orphan:edit",
      "recording:orphan:view",
      "recording:recording:editRetention",
      "recording:recording:restore",
      "recording:recording:view",
      "recording:recordingSegment:view",
      "recording:retentionPolicy:add",
      "recording:retentionPolicy:delete",
      "recording:retentionPolicy:edit",
      "recording:retentionPolicy:view",
      "recording:screenRecording:editRetention",
      "recording:screenRecording:restore",
      "recording:screenRecording:view",
      "recording:settings:editConferenceRecording",
      "recording:settings:editHierarchyAccessControl",
      "recording:settings:editRegionalStorage",
      "recording:settings:editScreenRecordings",
      "recording:settings:editUrlExpiration",
      "recording:snippetRecording:editRetention",
      "recording:snippetRecording:restore",
      "recording:snippetRecording:view",
      "recording:snippetRecordingSettings:edit",
      "recording:snippetRecordingSettings:view",
      "recording:uploadReport:add",
      "recording:uploadReport:view"
    ]
  },
  "response-management": {
    "name": "Response Management",
    "operation_count": 25,
    "oauth_scopes": [
      "response-management",
      "response-management:readonly"
    ],
    "permissions": [
      "responseAssets:asset:add",
      "responseAssets:asset:delete",
      "responseAssets:asset:edit",
      "responseAssets:asset:view",
      "responses:library:add",
      "responses:library:delete",
      "responses:library:edit",
      "responses:library:search",
      "responses:library:view",
      "responses:response:add",
      "responses:response:delete",
      "responses:response:edit",
      "responses:response:search",
      "responses:response:view"
    ]
  },
  "routing": {
    "name": "Routing",
    "operation_count": 174,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "assistants",
      "assistants:readonly",
      "routing",
      "routing:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "analytics:queueObservation:view",
      "assistants:queue:view",
      "email:settings:add",
      "email:settings:delete",
      "email:settings:edit",
      "email:settings:view",
      "queue:identityResolution:edit",
      "queue:identityResolution:view",
      "routing:assessment:add",
      "routing:assessment:delete",
      "routing:assessment:view",
      "routing:comparisonPeriod:view",
      "routing:conversation:edit",
      "routing:directRoutingBackup:delete",
      "routing:directRoutingBackup:edit",
      "routing:directRoutingBackup:selfDelete",
      "routing:directRoutingBackup:selfEdit",
      "routing:directRoutingBackup:selfView",
      "routing:directRoutingBackup:view",
      "routing:email:manage",
      "routing:email:view",
      "routing:identityResolutionEmail:edit",
      "routing:identityResolutionEmail:view",
      "routing:keyPerformanceIndicator:add",
      "routing:keyPerformanceIndicator:delete",
      "routing:keyPerformanceIndicator:edit",
      "routing:keyPerformanceIndicator:view",
      "routing:language:assign",
      "routing:message:manage",
      "routing:predictor:add",
      "routing:predictor:delete",
      "routing:predictor:edit",
      "routing:predictor:view",
      "routing:predictorModel:view",
      "routing:predictorModelFeature:view",
      "routing:queue:add",
      "routing:queue:delete",
      "routing:queue:edit",
      "routing:queue:join",
      "routing:queue:readonly",
      "routing:queue:search",
      "routing:queue:view",
      "routing:queueMember:manage",
      "routing:settings:edit",
      "routing:skill:assign",
      "routing:skill:create",
      "routing:skill:delete",
      "routing:skill:manage",
      "routing:skill:update",
      "routing:skill:view",
      "routing:skillExpressions:add",
      "routing:skillExpressions:delete",
      "routing:skillExpressions:view",
      "routing:skillGroup:add",
      "routing:skillGroup:delete",
      "routing:skillGroup:edit",
      "routing:skillGroup:view",
      "routing:transcriptionSettings:edit",
      "routing:transcriptionSettings:view",
      "routing:utilization:manage",
      "routing:utilization:view",
      "routing:wrapupCode:add",
      "routing:wrapupCode:delete",
      "routing:wrapupCode:edit",
      "routing:wrapupCode:search",
      "routing:wrapupCode:view",
      "sms:identityResolution:edit",
      "sms:identityResolution:view",
      "sms:phoneNumber:add",
      "sms:phoneNumber:byoImport",
      "sms:phoneNumber:delete",
      "sms:phoneNumber:edit",
      "sms:phoneNumber:view"
    ]
  },
  "scim": {
    "name": "SCIM",
    "operation_count": 30,
    "oauth_scopes": [
      "scim",
      "scim:readonly"
    ],
    "permissions": [
      "authorization:grant:add",
      "authorization:grant:delete",
      "directory:group:edit",
      "directory:user:add",
      "directory:user:delete",
      "directory:user:edit",
      "directory:user:setPassword",
      "routing:language:assign",
      "routing:skill:assign",
      "telephony:extension:assign"
    ]
  },
  "screen-monitoring": {
    "name": "Screen Monitoring",
    "operation_count": 11,
    "oauth_scopes": [
      "screen-monitoring",
      "screen-monitoring:readonly"
    ],
    "permissions": [
      "realtimeMonitor:screen:monitorAgent",
      "realtimeMonitor:screen:monitorConversation",
      "realtimeMonitor:screenSession:view",
      "realtimeMonitor:settings:edit",
      "realtimeMonitor:settings:view"
    ]
  },
  "scripts": {
    "name": "Scripts",
    "operation_count": 15,
    "oauth_scopes": [
      "scripts",
      "scripts:readonly"
    ],
    "permissions": [
      "scripter:publishedScript:add",
      "scripter:publishedScript:search",
      "scripter:publishedScript:view",
      "scripter:script:search",
      "scripter:script:view"
    ]
  },
  "search": {
    "name": "Search",
    "operation_count": 23,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "conversations",
      "conversations:readonly",
      "groups",
      "groups:readonly",
      "locations",
      "locations:readonly",
      "search:readonly",
      "speech-and-text-analytics",
      "speech-and-text-analytics:readonly",
      "telephony",
      "telephony:readonly",
      "users",
      "users:readonly",
      "voicemail",
      "voicemail:readonly"
    ],
    "permissions": [
      "analytics:conversationDetail:view",
      "analytics:transcriptcontent:search",
      "conversation:customAttributes:view",
      "conversation:participant:attributesview",
      "directory:user:view",
      "groups:team:assign",
      "groups:team:view",
      "recording:recording:view",
      "recording:recordingSegment:view",
      "routing:skill:view",
      "speechAndTextAnalytics:data:view",
      "telephony:plugin:all",
      "telephony:sites:view"
    ]
  },
  "settings": {
    "name": "Settings",
    "operation_count": 14,
    "oauth_scopes": [
      "architect",
      "architect:readonly",
      "conversations",
      "conversations:readonly",
      "external-contacts",
      "external-contacts:readonly",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "agentUI:agents:delete",
      "agentUI:agents:edit",
      "agentUI:agents:view",
      "conversation:emailThreadingSettings:edit",
      "conversation:emailThreadingSettings:view",
      "conversation:settings:edit",
      "conversation:settings:view",
      "externalContacts:settings:delete",
      "externalContacts:settings:edit",
      "externalContacts:settings:view",
      "settings:executiondata:edit",
      "settings:executiondata:view"
    ]
  },
  "social-media": {
    "name": "Social Media",
    "operation_count": 49,
    "oauth_scopes": [
      "social-media",
      "social-media:readonly"
    ],
    "permissions": [
      "socialmedia:escalationRules:add",
      "socialmedia:escalationRules:delete",
      "socialmedia:escalationRules:edit",
      "socialmedia:escalationRules:view",
      "socialmedia:facebookDataIngestionRule:add",
      "socialmedia:facebookDataIngestionRule:delete",
      "socialmedia:facebookDataIngestionRule:edit",
      "socialmedia:facebookDataIngestionRule:view",
      "socialmedia:instagramDataIngestionRule:add",
      "socialmedia:instagramDataIngestionRule:delete",
      "socialmedia:instagramDataIngestionRule:edit",
      "socialmedia:instagramDataIngestionRule:view",
      "socialmedia:message:escalate",
      "socialmedia:message:receive",
      "socialmedia:openDataIngestionRule:add",
      "socialmedia:openDataIngestionRule:delete",
      "socialmedia:openDataIngestionRule:edit",
      "socialmedia:openDataIngestionRule:view",
      "socialmedia:postAggregate:view",
      "socialmedia:postDetail:view",
      "socialmedia:reaction:receive",
      "socialmedia:topic:add",
      "socialmedia:topic:delete",
      "socialmedia:topic:edit",
      "socialmedia:topic:view",
      "socialmedia:twitterDataIngestionRule:add",
      "socialmedia:twitterDataIngestionRule:delete",
      "socialmedia:twitterDataIngestionRule:edit",
      "socialmedia:twitterDataIngestionRule:view"
    ]
  },
  "speech-text-analytics": {
    "name": "Speech & Text Analytics",
    "operation_count": 70,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "speech-and-text-analytics",
      "speech-and-text-analytics:readonly"
    ],
    "permissions": [
      "analytics:conversationDetail:view",
      "analytics:transcriptcontent:search",
      "recording:recording:view",
      "recording:recordingSegment:view",
      "speechAndTextAnalytics:aiOutline:view",
      "speechAndTextAnalytics:aiSummary:view",
      "speechAndTextAnalytics:category:add",
      "speechAndTextAnalytics:category:delete",
      "speechAndTextAnalytics:category:edit",
      "speechAndTextAnalytics:category:view",
      "speechAndTextAnalytics:data:view",
      "speechAndTextAnalytics:dictionaryterm:add",
      "speechAndTextAnalytics:dictionaryterm:delete",
      "speechAndTextAnalytics:dictionaryterm:edit",
      "speechAndTextAnalytics:dictionaryterm:view",
      "speechAndTextAnalytics:feedback:add",
      "speechAndTextAnalytics:feedback:delete",
      "speechAndTextAnalytics:feedback:view",
      "speechAndTextAnalytics:insightsSettings:edit",
      "speechAndTextAnalytics:insightsSettings:view",
      "speechAndTextAnalytics:processingSettings:edit",
      "speechAndTextAnalytics:processingSettings:view",
      "speechAndTextAnalytics:program:add",
      "speechAndTextAnalytics:program:delete",
      "speechAndTextAnalytics:program:edit",
      "speechAndTextAnalytics:program:publish",
      "speechAndTextAnalytics:program:view",
      "speechAndTextAnalytics:reprocessInteractions:add",
      "speechAndTextAnalytics:reprocessInteractions:delete",
      "speechAndTextAnalytics:reprocessInteractions:view",
      "speechAndTextAnalytics:sentimentData:view",
      "speechAndTextAnalytics:settings:edit",
      "speechAndTextAnalytics:settings:view",
      "speechAndTextAnalytics:topic:add",
      "speechAndTextAnalytics:topic:addAIPhrases",
      "speechAndTextAnalytics:topic:delete",
      "speechAndTextAnalytics:topic:edit",
      "speechAndTextAnalytics:topic:publish",
      "speechAndTextAnalytics:topic:testPhrase",
      "speechAndTextAnalytics:topic:view",
      "speechAndTextAnalytics:translation:view"
    ]
  },
  "stations": {
    "name": "Stations",
    "operation_count": 3,
    "oauth_scopes": [
      "stations",
      "stations:readonly"
    ],
    "permissions": [
      "telephony:station:disassociate"
    ]
  },
  "suggest": {
    "name": "Suggest",
    "operation_count": 4,
    "oauth_scopes": [
      "search:readonly"
    ],
    "permissions": [
      "directory:user:view",
      "routing:skill:view"
    ]
  },
  "task-management": {
    "name": "Task Management",
    "operation_count": 76,
    "oauth_scopes": [
      "workitems",
      "workitems:readonly"
    ],
    "permissions": [
      "workitems:bulkAddJob:add",
      "workitems:bulkAddJob:delete",
      "workitems:bulkAddJob:edit",
      "workitems:bulkAddJob:view",
      "workitems:bulkAddJobResults:view",
      "workitems:bulkJob:view",
      "workitems:bulkTerminateJob:add",
      "workitems:bulkTerminateJob:delete",
      "workitems:bulkTerminateJob:edit",
      "workitems:bulkTerminateJob:view",
      "workitems:bulkTerminateJobResults:view",
      "workitems:flowRuleDateBased:add",
      "workitems:flowRuleDateBased:delete",
      "workitems:flowRuleDateBased:edit",
      "workitems:flowRuleDateBased:view",
      "workitems:flowRuleOnAttributeChange:add",
      "workitems:flowRuleOnAttributeChange:delete",
      "workitems:flowRuleOnAttributeChange:edit",
      "workitems:flowRuleOnAttributeChange:view",
      "workitems:flowRuleOnCreate:add",
      "workitems:flowRuleOnCreate:delete",
      "workitems:flowRuleOnCreate:edit",
      "workitems:flowRuleOnCreate:view",
      "workitems:queryJob:add",
      "workitems:queryJob:view",
      "workitems:queryJobResults:view",
      "workitems:status:add",
      "workitems:status:delete",
      "workitems:status:edit",
      "workitems:status:view",
      "workitems:workbin:add",
      "workitems:workbin:delete",
      "workitems:workbin:edit",
      "workitems:workbin:view",
      "workitems:workitem:accept",
      "workitems:workitem:add",
      "workitems:workitem:assign",
      "workitems:workitem:cancelRouting",
      "workitems:workitem:delete",
      "workitems:workitem:disconnect",
      "workitems:workitem:edit",
      "workitems:workitem:pull",
      "workitems:workitem:terminate",
      "workitems:workitem:view",
      "workitems:workitemSchema:add",
      "workitems:workitemSchema:delete",
      "workitems:workitemSchema:edit",
      "workitems:workitemSchema:view",
      "workitems:worktype:add",
      "workitems:worktype:delete",
      "workitems:worktype:edit",
      "workitems:worktype:view",
      "workitems:wrapup:edit",
      "workitems:wrapup:view",
      "workitems:wrapupSelf:edit"
    ]
  },
  "teams": {
    "name": "Teams",
    "operation_count": 10,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "groups",
      "groups:readonly"
    ],
    "permissions": [
      "analytics:teamObservation:view",
      "groups:team:add",
      "groups:team:assign",
      "groups:team:delete",
      "groups:team:edit",
      "groups:team:view"
    ]
  },
  "telephony": {
    "name": "Telephony",
    "operation_count": 32,
    "oauth_scopes": [
      "telephony",
      "telephony:readonly"
    ],
    "permissions": [
      "telephony:callMetrics:view",
      "telephony:callerIdGroup:add",
      "telephony:callerIdGroup:delete",
      "telephony:callerIdGroup:edit",
      "telephony:callerIdGroup:view",
      "telephony:numberRouting:edit",
      "telephony:numberRouting:view",
      "telephony:organizationLink:add",
      "telephony:organizationLink:delete",
      "telephony:organizationLink:edit",
      "telephony:organizationLink:view",
      "telephony:otherAgentGreeting:edit",
      "telephony:otherAgentGreeting:view",
      "telephony:pcap:add",
      "telephony:pcap:view",
      "telephony:plugin:all",
      "telephony:prefix:add",
      "telephony:prefix:view",
      "telephony:selfAgentGreeting:edit",
      "telephony:selfAgentGreeting:view",
      "telephony:selfCallerIdGroup:view",
      "telephony:settings:edit",
      "telephony:settings:view"
    ]
  },
  "telephony-providers-edge": {
    "name": "Telephony Providers Edge",
    "operation_count": 129,
    "oauth_scopes": [
      "telephony",
      "telephony:readonly"
    ],
    "permissions": [
      "internal:edge:view",
      "recording:retentionPolicy:view",
      "telephony:alertablePresences:delete",
      "telephony:alertablePresences:edit",
      "telephony:alertablePresences:view",
      "telephony:extensionPool:add",
      "telephony:extensionPool:delete",
      "telephony:extensionPool:edit",
      "telephony:extensionPool:search",
      "telephony:extensionPool:view",
      "telephony:plugin:all",
      "telephony:sites:view"
    ]
  },
  "textbots": {
    "name": "Textbots",
    "operation_count": 4,
    "oauth_scopes": [
      "integrations",
      "integrations:readonly",
      "textbots"
    ],
    "permissions": [
      "integrations:integration:view",
      "textbots:botFlowSession:execute",
      "textbots:session:execute"
    ]
  },
  "tokens": {
    "name": "Tokens",
    "operation_count": 6,
    "oauth_scopes": [
      "authorization",
      "authorization:readonly",
      "organization",
      "organization:readonly",
      "user-basic-info"
    ],
    "permissions": [
      "directory:organization:admin",
      "oauth:token:delete"
    ]
  },
  "uploads": {
    "name": "Uploads",
    "operation_count": 11,
    "oauth_scopes": [
      "ai-studio",
      "gamification",
      "knowledge",
      "knowledge:readonly",
      "upload"
    ],
    "permissions": [
      "aiStudio:guide:upload",
      "gamification:contestPrizeImage:upload",
      "integrations:actionFunction:edit",
      "knowledge:document:upload",
      "knowledge:uploadSourceUrlJob:add",
      "knowledge:uploadSourceUrlJob:view",
      "languageUnderstanding:miner:upload",
      "learning:coverart:upload",
      "recording:recording:upload",
      "uploads:publicasset:upload",
      "wfm:historicalData:upload"
    ]
  },
  "usage": {
    "name": "Usage",
    "operation_count": 11,
    "oauth_scopes": [
      "oauth",
      "oauth:readonly"
    ],
    "permissions": [
      "oauth:client:view",
      "usage:client:view",
      "usage:organization:view",
      "usage:simpleSearch:view"
    ]
  },
  "user-recordings": {
    "name": "User Recordings",
    "operation_count": 6,
    "oauth_scopes": [
      "user-recordings",
      "user-recordings:readonly"
    ],
    "permissions": [
      "They are enforced by the backend"
    ]
  },
  "users": {
    "name": "Users",
    "operation_count": 130,
    "oauth_scopes": [
      "analytics",
      "analytics:readonly",
      "authorization",
      "authorization:readonly",
      "coaching",
      "coaching:readonly",
      "geolocation",
      "geolocation:readonly",
      "groups",
      "groups:readonly",
      "learning",
      "learning:readonly",
      "organization",
      "organization:readonly",
      "routing",
      "routing:readonly",
      "user-basic-info",
      "users",
      "users:readonly"
    ],
    "permissions": [
      "admin",
      "analytics:userAggregate:view",
      "analytics:userDetail:view",
      "analytics:userObservation:view",
      "authorization:grant:add",
      "authorization:grant:delete",
      "authorization:grant:view",
      "authorization:orgTrustor:view",
      "chat:chat:access",
      "coaching:appointment:view",
      "conversation:callForwarding:edit",
      "conversation:callForwarding:view",
      "directory:organization:admin",
      "directory:user:add",
      "directory:user:delete",
      "directory:user:edit",
      "directory:user:hardDelete",
      "directory:user:setPassword",
      "directory:user:view",
      "directory:userProfile:edit",
      "directory:userProfile:view",
      "directory:userStateChange:view",
      "groups:team:assign",
      "learning:assignment:view",
      "mfa:verifier:delete",
      "mfa:verifier:edit",
      "mfa:verifier:view",
      "routing:directRoutingBackup:delete",
      "routing:directRoutingBackup:edit",
      "routing:directRoutingBackup:selfDelete",
      "routing:directRoutingBackup:selfEdit",
      "routing:directRoutingBackup:selfView",
      "routing:directRoutingBackup:view",
      "routing:language:assign",
      "routing:queue:join",
      "routing:queue:view",
      "routing:queueMember:manage",
      "routing:skill:assign",
      "routing:skillGroup:view",
      "routing:utilization:manage",
      "routing:utilization:view",
      "telephony:otherStationAssociation:edit",
      "telephony:otherStationAssociation:view",
      "telephony:phone:assign",
      "telephony:plugin:all",
      "telephony:selfStationAssociation:edit",
      "telephony:selfStationAssociation:view",
      "telephony:station:disassociate",
      "telephony:station:disassociateSelf",
      "user:chats:view",
      "users:customAttributesSchema:add",
      "users:customAttributesSchema:delete",
      "users:customAttributesSchema:edit",
      "users:customAttributesSchema:view"
    ]
  },
  "users-rules": {
    "name": "Users Rules",
    "operation_count": 9,
    "oauth_scopes": [
      "users-rules",
      "users-rules:readonly"
    ],
    "permissions": [
      "users:ruleDependents:view",
      "users:ruleUsers:view",
      "users:rules:add",
      "users:rules:delete",
      "users:rules:edit",
      "users:rules:view"
    ]
  },
  "utilities": {
    "name": "Utilities",
    "operation_count": 4,
    "oauth_scopes": [
      "user-basic-info"
    ],
    "permissions": []
  },
  "virtual-agents": {
    "name": "Virtual Agents",
    "operation_count": 11,
    "oauth_scopes": [
      "agentic-virtualagents",
      "agentic-virtualagents:readonly"
    ],
    "permissions": [
      "agentic:virtualAgent:add",
      "agentic:virtualAgent:edit",
      "agentic:virtualAgent:view",
      "agentic:virtualAgentJob:add",
      "agentic:virtualAgentJob:view",
      "agentic:virtualAgentVersion:add",
      "agentic:virtualAgentVersion:edit",
      "agentic:virtualAgentVersion:view",
      "agentic:virtualAgentVersionJob:add",
      "agentic:virtualAgentVersionJob:view"
    ]
  },
  "voicemail": {
    "name": "Voicemail",
    "operation_count": 27,
    "oauth_scopes": [
      "voicemail",
      "voicemail:readonly"
    ],
    "permissions": [
      "telephony:plugin:all",
      "voicemail:acdvoicemail:view",
      "voicemail:groupPolicy:edit",
      "voicemail:groupPolicy:view",
      "voicemail:mailbox:viewOther",
      "voicemail:userPolicy:viewOther",
      "voicemail:voicemail:viewOther"
    ]
  },
  "web-deployments": {
    "name": "Web Deployments",
    "operation_count": 21,
    "oauth_scopes": [
      "webdeployments",
      "webdeployments:readonly"
    ],
    "permissions": [
      "webDeployments:configuration:add",
      "webDeployments:configuration:delete",
      "webDeployments:configuration:edit",
      "webDeployments:configuration:view",
      "webDeployments:deployment:add",
      "webDeployments:deployment:delete",
      "webDeployments:deployment:edit",
      "webDeployments:deployment:view",
      "webDeployments:identityResolution:edit",
      "webDeployments:identityResolution:view"
    ]
  },
  "webmessaging": {
    "name": "WebMessaging",
    "operation_count": 4,
    "oauth_scopes": [],
    "permissions": []
  },
  "workforce-management": {
    "name": "Workforce Management",
    "operation_count": 397,
    "oauth_scopes": [
      "coaching",
      "learning",
      "workforce-management",
      "workforce-management:readonly"
    ],
    "permissions": [
      "analytics:userObservation:view",
      "coaching:appointment:add",
      "coaching:appointment:edit",
      "learning:assignment:add",
      "learning:assignment:reschedule",
      "routing:queue:view",
      "wfm:activityCode:add",
      "wfm:activityCode:delete",
      "wfm:activityCode:edit",
      "wfm:activityCode:view",
      "wfm:activityCodes:edit",
      "wfm:activityPlan:add",
      "wfm:activityPlan:edit",
      "wfm:activityPlan:view",
      "wfm:activityPlanDeletionJob:add",
      "wfm:activityPlanDeletionJob:view",
      "wfm:activityPlanOccurrenceDeletionJob:add",
      "wfm:activityPlanOccurrenceDeletionJob:view",
      "wfm:activityPlanOccurrenceSessionDeletionJob:add",
      "wfm:activityPlanOccurrenceSessionDeletionJob:view",
      "wfm:activityPlanOccurrenceSessionUserDeletionJob:add",
      "wfm:activityPlanOccurrenceSessionUserDeletionJob:view",
      "wfm:activityPlanRunJob:add",
      "wfm:activityPlanRunJob:view",
      "wfm:adherenceAdjustments:add",
      "wfm:adherenceAdjustments:delete",
      "wfm:adherenceAdjustments:edit",
      "wfm:adherenceAdjustments:view",
      "wfm:adherenceAdjustmentsReasonCodes:add",
      "wfm:adherenceAdjustmentsReasonCodes:delete",
      "wfm:adherenceAdjustmentsReasonCodes:edit",
      "wfm:adherenceAdjustmentsReasonCodes:view",
      "wfm:adherenceAdjustmentsSettings:edit",
      "wfm:adherenceAdjustmentsSettings:view",
      "wfm:adherenceExplanation:add",
      "wfm:adherenceExplanation:edit",
      "wfm:adherenceExplanation:view",
      "wfm:agent:edit",
      "wfm:agent:view",
      "wfm:agentAdherenceAdjustments:add",
      "wfm:agentAdherenceAdjustments:delete",
      "wfm:agentAdherenceAdjustments:edit",
      "wfm:agentAdherenceAdjustments:view",
      "wfm:agentAdherenceExplanation:submit",
      "wfm:agentAlternativeShift:submit",
      "wfm:agentHistoricalAdherence:view",
      "wfm:agentHistoricalAdherenceConformance:view",
      "wfm:agentManagementUnitSchedule:view",
      "wfm:agentOpportunitiesEnrollments:add",
      "wfm:agentOpportunitiesEnrollmentsStatuses:edit",
      "wfm:agentOpportunitiesQuery:view",
      "wfm:agentPossibleWorkShifts:view",
      "wfm:agentSchedule:sync",
      "wfm:agentSchedule:view",
      "wfm:agentScheduleBid:submit",
      "wfm:agentSchedulingPreferences:edit",
      "wfm:agentSchedulingPreferencesQuery:view",
      "wfm:agentSchedulingPreferencesSettings:view",
      "wfm:agentSelfScheduleActivityMove:view",
      "wfm:agentSelfScheduleJob:add",
      "wfm:agentSelfScheduleOffers:view",
      "wfm:agentSelfScheduleQuery:view",
      "wfm:agentSelfScheduleSettings:view",
      "wfm:agentShiftTradeRequest:participate",
      "wfm:agentTimeOffRequest:submit",
      "wfm:agentUnavailableTimes:submit",
      "wfm:agentWorkPlanBid:submit",
      "wfm:alternativeShift:edit",
      "wfm:alternativeShift:view",
      "wfm:businessUnit:add",
      "wfm:businessUnit:delete",
      "wfm:businessUnit:edit",
      "wfm:businessUnit:search",
      "wfm:businessUnit:view",
      "wfm:capacityPlan:add",
      "wfm:capacityPlan:delete",
      "wfm:capacityPlan:edit",
      "wfm:capacityPlan:view",
      "wfm:capacityPlanForecast:upload",
      "wfm:capacityPlanForecastInputs:view",
      "wfm:decisionMetrics:edit",
      "wfm:decisionMetrics:view",
      "wfm:historicalAdherence:view",
      "wfm:historicalData:upload",
      "wfm:integration:view",
      "wfm:intraday:view",
      "wfm:longTermStaffing:edit",
      "wfm:longTermStaffing:view",
      "wfm:mainForecastExportForecast:add",
      "wfm:mainForecastExportForecast:view",
      "wfm:mainForecastExportHistorical:add",
      "wfm:mainForecastExportHistorical:view",
      "wfm:mainForecastExportSnapshot:add",
      "wfm:mainForecastExportSnapshot:view",
      "wfm:managementUnit:add",
      "wfm:managementUnit:delete",
      "wfm:managementUnit:edit",
      "wfm:managementUnit:search",
      "wfm:managementUnit:view",
      "wfm:minimumStaffingSettings:edit",
      "wfm:minimumStaffingSettings:view",
      "wfm:opportunities:add",
      "wfm:opportunities:delete",
      "wfm:opportunities:publish",
      "wfm:opportunitiesEnrollmentsQuery:view",
      "wfm:opportunitiesEnrollmentsStatuses:edit",
      "wfm:opportunitiesExternalActivitiesQuery:view",
      "wfm:opportunitiesQuery:view",
      "wfm:opportunitiesStatuses:edit",
      "wfm:opportunity:edit",
      "wfm:opportunity:view",
      "wfm:planningGroup:add",
      "wfm:planningGroup:delete",
      "wfm:planningGroup:edit",
      "wfm:planningGroup:view",
      "wfm:publishedSchedule:view",
      "wfm:realtimeAdherence:view",
      "wfm:schedule:add",
      "wfm:schedule:delete",
      "wfm:schedule:edit",
      "wfm:schedule:generate",
      "wfm:schedule:view",
      "wfm:scheduleBid:add",
      "wfm:scheduleBid:delete",
      "wfm:scheduleBid:edit",
      "wfm:scheduleBid:view",
      "wfm:scheduleBidGroup:add",
      "wfm:scheduleBidGroup:delete",
      "wfm:scheduleBidGroup:edit",
      "wfm:scheduleBidGroup:view",
      "wfm:schedulerSettings:edit",
      "wfm:schedulerSettings:view",
      "wfm:schedulingPreferencesQuery:view",
      "wfm:schedulingPreferencesSchedulesQuery:view",
      "wfm:schedulingPreferencesSettings:edit",
      "wfm:schedulingPreferencesSettings:view",
      "wfm:schedulingPreferencesSettingsQuery:view",
      "wfm:schedulingrequest:view",
      "wfm:selfScheduleSettings:edit",
      "wfm:selfScheduleSettings:view",
      "wfm:serviceGoalTemplate:add",
      "wfm:serviceGoalTemplate:delete",
      "wfm:serviceGoalTemplate:edit",
      "wfm:serviceGoalTemplate:view",
      "wfm:shiftTradeRequest:edit",
      "wfm:shiftTradeRequest:view",
      "wfm:shortTermForecast:add",
      "wfm:shortTermForecast:delete",
      "wfm:shortTermForecast:edit",
      "wfm:shortTermForecast:view",
      "wfm:shrinkage:view",
      "wfm:staffingGroup:add",
      "wfm:staffingGroup:delete",
      "wfm:staffingGroup:edit",
      "wfm:staffingGroup:view",
      "wfm:staffingRequirement:view",
      "wfm:timeOffLimit:add",
      "wfm:timeOffLimit:convertGranularity",
      "wfm:timeOffLimit:delete",
      "wfm:timeOffLimit:edit",
      "wfm:timeOffLimit:view",
      "wfm:timeOffPlan:add",
      "wfm:timeOffPlan:delete",
      "wfm:timeOffPlan:edit",
      "wfm:timeOffPlan:view",
      "wfm:timeOffRequest:add",
      "wfm:timeOffRequest:edit",
      "wfm:timeOffRequest:view",
      "wfm:unavailableTimes:edit",
      "wfm:unavailableTimes:view",
      "wfm:workPlan:add",
      "wfm:workPlan:delete",
      "wfm:workPlan:edit",
      "wfm:workPlan:view",
      "wfm:workPlanBid:add",
      "wfm:workPlanBid:delete",
      "wfm:workPlanBid:edit",
      "wfm:workPlanBid:view",
      "wfm:workPlanBidGroup:add",
      "wfm:workPlanBidGroup:delete",
      "wfm:workPlanBidGroup:edit",
      "wfm:workPlanBidGroup:view",
      "wfm:workPlanRotation:add",
      "wfm:workPlanRotation:delete",
      "wfm:workPlanRotation:edit",
      "wfm:workPlanRotation:view"
    ]
  }
}


def get_required_scopes_for_domains(
    domains: Iterable[str],
    *,
    readonly_only: bool = False,
) -> list[str]:
    """Return deduplicated, sorted OAuth scopes required by the given domain slugs."""
    scopes: set[str] = set()
    for slug in domains:
        info = DOMAIN_ACCESS_MANIFEST[slug]
        for scope in info["oauth_scopes"]:
            if readonly_only and not scope.endswith(":readonly"):
                continue
            scopes.add(scope)
    return sorted(scopes)


def get_required_permissions_for_domains(domains: Iterable[str]) -> list[str]:
    """Return deduplicated, sorted Genesys RBAC permissions for the given domain slugs."""
    perms: set[str] = set()
    for slug in domains:
        perms.update(DOMAIN_ACCESS_MANIFEST[slug]["permissions"])
    return sorted(perms)


__all__ = [
    "DOMAIN_ACCESS_MANIFEST",
    "DomainAccessInfo",
    "GenesysDomainSlug",
    "get_required_permissions_for_domains",
    "get_required_scopes_for_domains",
]
