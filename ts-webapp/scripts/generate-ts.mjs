#!/usr/bin/env node
/**
 * Generate a strictly-typed TypeScript client library for ALL 87 Genesys Cloud
 * Public API v2 domains from the ingested Swagger 2.0 definitions in `../gc-swagger/`.
 *
 * Outputs:
 *   src/generated/schemas.ts         All 5,130+ referenced Swagger schema interfaces
 *   src/generated/domains/<slug>.ts  One typed API class per category (87 domains)
 *   src/generated/domains/index.ts   Barrel exporting all 87 domain classes & param types
 *   src/generated/client.ts          Unified lazy-instantiated GenesysCloudClient
 *   src/generated/access.ts          OAuth scope & permission helpers per domain
 *   src/generated/index.ts           Top-level generated barrel
 */

import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "..");
const API_DIR = path.resolve(REPO_ROOT, "..", "gc-swagger");
const OUT_DIR = path.join(REPO_ROOT, "src", "generated");
const DOMAINS_OUT_DIR = path.join(OUT_DIR, "domains");

const HTTP_METHODS = ["get", "post", "put", "patch", "delete", "head", "options"];
const IDENTIFIER_RE = /^[A-Za-z_$][A-Za-z0-9_$]*$/;

function toPascalCase(slug) {
  return slug
    .split("-")
    .filter(Boolean)
    .map((part) => part[0].toUpperCase() + part.slice(1))
    .join("");
}

function toCamelCase(slug) {
  const pascal = toPascalCase(slug);
  return pascal[0].toLowerCase() + pascal.slice(1);
}

function formatPropKey(name) {
  return IDENTIFIER_RE.test(name) ? name : JSON.stringify(name);
}

function escapeJsDoc(text) {
  if (!text) return "";
  return String(text).replace(/\*\//g, "*\\/").replace(/\r\n/g, "\n").trim();
}

function formatJsDoc(lines, indent = "") {
  const cleaned = lines
    .flatMap((line) => escapeJsDoc(line).split("\n"))
    .map((line) => line.trimEnd());
  // Trim leading/trailing blank lines.
  while (cleaned.length > 0 && cleaned[0] === "") cleaned.shift();
  while (cleaned.length > 0 && cleaned[cleaned.length - 1] === "") cleaned.pop();
  if (cleaned.length === 0) return "";
  if (cleaned.length === 1) {
    return `${indent}/** ${cleaned[0]} */\n`;
  }
  return (
    `${indent}/**\n` +
    cleaned.map((line) => (line ? `${indent} * ${line}` : `${indent} *`)).join("\n") +
    `\n${indent} */\n`
  );
}

function formatEnumLiteral(value) {
  if (typeof value === "string" || typeof value === "number" || typeof value === "boolean") {
    return JSON.stringify(value);
  }
  if (value === null) return "null";
  return "unknown";
}

/**
 * Convert a Swagger 2.0 schema/parameter node into a TypeScript type expression.
 *
 * Uses `{ [key: string]: T }` instead of `Record<string, T>` to avoid collisions
 * with Genesys Cloud's own `Record` schema definition inside `schemas.ts`.
 */
function schemaToTsType(schema, refPrefix = "", depth = 0) {
  if (!schema || typeof schema !== "object") {
    return "unknown";
  }

  if (typeof schema.$ref === "string") {
    const refName = schema.$ref.replace(/^#\/definitions\//, "");
    return refPrefix ? `${refPrefix}.${refName}` : refName;
  }

  if (Array.isArray(schema.enum) && schema.enum.length > 0) {
    const unique = [...new Set(schema.enum.map(formatEnumLiteral))];
    return unique.join(" | ");
  }

  const type = schema.type;
  if (type === "string") return "string";
  if (type === "integer" || type === "number") return "number";
  if (type === "boolean") return "boolean";

  if (type === "array") {
    const itemType = schemaToTsType(schema.items, refPrefix, depth + 1);
    const wrapped = itemType.includes(" | ") ? `(${itemType})` : itemType;
    return `${wrapped}[]`;
  }

  if (type === "object" || schema.properties || schema.additionalProperties) {
    const parts = [];
    if (schema.properties && typeof schema.properties === "object") {
      const required = new Set(Array.isArray(schema.required) ? schema.required : []);
      const propLines = Object.keys(schema.properties)
        .sort()
        .map((propName) => {
          const propSchema = schema.properties[propName];
          const opt = required.has(propName) ? "" : "?";
          const propTs = schemaToTsType(propSchema, refPrefix, depth + 1);
          return `${formatPropKey(propName)}${opt}: ${propTs}`;
        });
      if (propLines.length > 0) {
        parts.push(`{ ${propLines.join("; ")} }`);
      }
    }

    if (schema.additionalProperties === true) {
      parts.push("{ [key: string]: unknown }");
    } else if (schema.additionalProperties && typeof schema.additionalProperties === "object") {
      const valType = schemaToTsType(schema.additionalProperties, refPrefix, depth + 1);
      parts.push(`{ [key: string]: ${valType} }`);
    }

    if (parts.length > 0) {
      return parts.join(" & ");
    }
    return "{ [key: string]: unknown }";
  }

  return "unknown";
}

function getSuccessResponseType(operation, refPrefix) {
  const responses = operation.responses || {};
  const successCodes = Object.keys(responses)
    .filter((code) => /^2\d\d$/.test(code))
    .sort();

  if (successCodes.length === 0) {
    return "unknown";
  }

  const types = [];
  for (const code of successCodes) {
    const resp = responses[code];
    if (code === "204") {
      types.push("void");
      continue;
    }
    if (resp && resp.schema) {
      types.push(schemaToTsType(resp.schema, refPrefix));
    } else {
      const produces = operation.produces || [];
      if (produces.includes("text/plain") || produces.includes("text/calendar")) {
        types.push("string");
      } else {
        types.push("void");
      }
    }
  }

  const unique = [...new Set(types)];
  return unique.length === 1 ? unique[0] : unique.join(" | ");
}

function apiExplorerUrl(method, apiPath) {
  const anchor = apiPath.replace(/[/{}]/g, "-");
  return `https://developer.genesys.cloud/devapps/api-explorer#${method.toLowerCase()}${anchor}`;
}

function generateSchemasFile(allDefinitions) {
  const lines = [
    "/* eslint-disable */",
    "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
    "// Generated from gc-swagger/categories/*.json via `npm run generate`.",
    "",
  ];

  const defNames = Object.keys(allDefinitions).sort();
  for (const name of defNames) {
    const schema = allDefinitions[name];
    if (schema.description) {
      lines.push(formatJsDoc([schema.description]).trimEnd());
    }
    const required = new Set(Array.isArray(schema.required) ? schema.required : []);
    const props = schema.properties || {};
    const propNames = Object.keys(props).sort();

    if (propNames.length === 0) {
      lines.push(`export interface ${name} {`);
      lines.push("  [key: string]: unknown;");
      lines.push("}");
      lines.push("");
      continue;
    }

    lines.push(`export interface ${name} {`);
    for (const propName of propNames) {
      const propSchema = props[propName];
      const docLines = [];
      if (propSchema.description) {
        docLines.push(propSchema.description);
      }
      if (propSchema.readOnly) {
        docLines.push("@readonly");
      }
      if (docLines.length > 0) {
        lines.push(formatJsDoc(docLines, "  ").trimEnd());
      }
      const opt = required.has(propName) ? "" : "?";
      const tsType = schemaToTsType(propSchema, "");
      lines.push(`  ${formatPropKey(propName)}${opt}: ${tsType};`);
    }
    lines.push("}");
    lines.push("");
  }

  return lines.join("\n");
}

function generateDomainFile(categoryMeta, spec) {
  const className = `${toPascalCase(categoryMeta.slug)}Api`;
  const lines = [
    "/* eslint-disable */",
    "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
    `// Domain: ${categoryMeta.name} (${categoryMeta.slug})`,
    "// Generated from gc-swagger/categories/*.json via `npm run generate`.",
    "",
    'import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";',
    'import type * as Schemas from "../schemas.js";',
    "",
  ];

  const paramInterfaces = [];
  const methodBlocks = [];

  const pathKeys = Object.keys(spec.paths || {}).sort();
  for (const apiPath of pathKeys) {
    const pathItem = spec.paths[apiPath];
    for (const method of HTTP_METHODS) {
      const op = pathItem[method];
      if (!op) continue;

      const opId = op.operationId;
      const params = Array.isArray(op.parameters) ? op.parameters : [];
      const pathParams = params.filter((p) => p.in === "path");
      const queryParams = params.filter((p) => p.in === "query");
      const headerParams = params.filter((p) => p.in === "header");
      const bodyParam = params.find((p) => p.in === "body");

      const hasAnyParams =
        pathParams.length > 0 ||
        queryParams.length > 0 ||
        headerParams.length > 0 ||
        Boolean(bodyParam);

      const hasRequiredQuery = queryParams.some((p) => p.required);
      const hasRequiredHeaders = headerParams.some((p) => p.required);
      const hasRequiredBody = Boolean(bodyParam && bodyParam.required);
      const hasAnyRequired =
        pathParams.length > 0 || hasRequiredQuery || hasRequiredHeaders || hasRequiredBody;

      const paramTypeName = `${toPascalCase(categoryMeta.slug)}_${opId}Params`;

      if (hasAnyParams) {
        const pLines = [`export interface ${paramTypeName} {`];

        for (const p of pathParams) {
          if (p.description) {
            pLines.push(formatJsDoc([p.description], "  ").trimEnd());
          }
          pLines.push(`  ${formatPropKey(p.name)}: ${schemaToTsType(p, "Schemas")};`);
        }

        if (bodyParam) {
          if (bodyParam.description) {
            pLines.push(formatJsDoc([bodyParam.description], "  ").trimEnd());
          }
          const opt = bodyParam.required ? "" : "?";
          pLines.push(`  body${opt}: ${schemaToTsType(bodyParam.schema, "Schemas")};`);
        }

        if (queryParams.length > 0) {
          const opt = hasRequiredQuery ? "" : "?";
          pLines.push(`  query${opt}: {`);
          for (const q of queryParams) {
            if (q.description) {
              pLines.push(formatJsDoc([q.description], "    ").trimEnd());
            }
            const qOpt = q.required ? "" : "?";
            pLines.push(`    ${formatPropKey(q.name)}${qOpt}: ${schemaToTsType(q, "Schemas")};`);
          }
          pLines.push("  };");
        }

        if (headerParams.length > 0) {
          const opt = hasRequiredHeaders ? "" : "?";
          pLines.push(`  headers${opt}: {`);
          for (const h of headerParams) {
            if (h.description) {
              pLines.push(formatJsDoc([h.description], "    ").trimEnd());
            }
            const hOpt = h.required ? "" : "?";
            pLines.push(`    ${formatPropKey(h.name)}${hOpt}: ${schemaToTsType(h, "Schemas")};`);
          }
          pLines.push("  };");
        }

        pLines.push("}");
        pLines.push("");
        paramInterfaces.push(pLines.join("\n"));
      }

      const returnType = getSuccessResponseType(op, "Schemas");

      // Build concise JSDoc with HTTP verb, path, OAuth scopes, permissions, and API Explorer URL.
      const docLines = [];
      if (op.summary) docLines.push(op.summary);
      if (op.description && op.description !== op.summary) {
        docLines.push("");
        docLines.push(op.description);
      }
      docLines.push("");
      docLines.push(`\`${method.toUpperCase()} ${apiPath}\``);

      const scopes = [
        ...new Set(
          (op.security || []).flatMap((sec) =>
            Object.values(sec).flatMap((v) => (Array.isArray(v) ? v : [])),
          ),
        ),
      ].sort();
      if (scopes.length > 0) {
        docLines.push(`OAuth Scopes: ${scopes.join(", ")}`);
      }

      const perms = op["x-inin-requires-permissions"];
      if (perms && Array.isArray(perms.permissions) && perms.permissions.length > 0) {
        docLines.push(
          `Permissions (${perms.type || "ANY"}): ${[...new Set(perms.permissions)].sort().join(", ")}`,
        );
      }

      if (op.deprecated) {
        docLines.push("@deprecated");
      }
      docLines.push(`@see ${apiExplorerUrl(method, apiPath)}`);

      const sigParams = [];
      if (hasAnyParams) {
        sigParams.push(
          hasAnyRequired
            ? `params: ${paramTypeName}`
            : `params: ${paramTypeName} = {}`,
        );
      }
      sigParams.push("options?: RequestOptions");

      const reqLines = [
        `method: ${JSON.stringify(method.toUpperCase())},`,
        `path: ${JSON.stringify(apiPath)},`,
      ];

      if (pathParams.length > 0) {
        const entries = pathParams.map((p) => {
          const propAccess = IDENTIFIER_RE.test(p.name)
            ? `params.${p.name}`
            : `params[${JSON.stringify(p.name)}]`;
          return `${formatPropKey(p.name)}: ${propAccess}`;
        });
        reqLines.push(`pathParams: { ${entries.join(", ")} },`);
      }

      if (queryParams.length > 0) {
        reqLines.push("query: params.query as Record<string, QueryParamValue> | undefined,");
        const multiParams = queryParams.filter((q) => q.collectionFormat === "multi");
        if (multiParams.length > 0) {
          const cfEntries = multiParams.map((q) => `${formatPropKey(q.name)}: "multi"`);
          reqLines.push(
            `queryCollectionFormats: { ${cfEntries.join(", ")} } as Record<string, CollectionFormat>,`,
          );
        }
      }

      if (bodyParam) {
        reqLines.push("body: params.body,");
      }

      const consumes = Array.isArray(op.consumes) ? op.consumes : [];
      if (consumes.length > 0 && consumes[0] !== "application/json") {
        reqLines.push(`contentType: ${JSON.stringify(consumes[0])},`);
      }

      const produces = Array.isArray(op.produces) ? op.produces : [];
      if (produces.length > 0 && produces[0] !== "application/json") {
        reqLines.push(`accept: ${JSON.stringify(produces[0])},`);
      }

      if (headerParams.length > 0) {
        reqLines.push(
          "headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },",
        );
      }

      const mLines = [
        formatJsDoc(docLines, "  ").trimEnd(),
        `  async ${opId}(${sigParams.join(", ")}): Promise<${returnType}> {`,
        `    return this.http.request<${returnType}>({`,
        "      ...options,",
        ...reqLines.map((l) => `      ${l}`),
        "    });",
        "  }",
        "",
      ];
      methodBlocks.push(mLines.join("\n"));
    }
  }

  lines.push(...paramInterfaces);

  const classDocLines = [
    `${categoryMeta.name} API (${categoryMeta.operationCount} operations).`,
  ];
  if (categoryMeta.description) {
    classDocLines.push(categoryMeta.description);
  }
  if (categoryMeta.externalDocs?.url) {
    classDocLines.push(`@see ${categoryMeta.externalDocs.url}`);
  }
  lines.push(formatJsDoc(classDocLines).trimEnd());
  lines.push(`export class ${className} {`);
  lines.push("  constructor(private readonly http: GenesysHttpClient) {}");
  lines.push("");
  lines.push(...methodBlocks);
  lines.push("}");
  lines.push("");

  return { className, content: lines.join("\n") };
}

function generateDomainsBarrel(domains) {
  const lines = [
    "/* eslint-disable */",
    "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
    "",
  ];
  for (const d of domains) {
    lines.push(`export * from "./${d.slug}.js";`);
  }
  lines.push("");
  return lines.join("\n");
}

function generateUnifiedClient(domains) {
  const lines = [
    "/* eslint-disable */",
    "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
    "// Unified lazy-instantiated client covering all 87 Genesys Cloud Public API v2 domains.",
    "",
    'import { GenesysHttpClient, type GenesysHttpClientOptions } from "../core/client.js";',
  ];

  for (const d of domains) {
    lines.push(`import { ${d.className} } from "./domains/${d.slug}.js";`);
  }

  lines.push("");
  lines.push("/**");
  lines.push(" * Unified Genesys Cloud Platform API v2 client with lazy getters for all 87 API domains.");
  lines.push(" *");
  lines.push(" * Individual domain classes are only instantiated on first property access.");
  lines.push(" */");
  lines.push("export class GenesysCloudClient {");
  lines.push("  readonly http: GenesysHttpClient;");
  lines.push("");
  for (const d of domains) {
    lines.push(`  private _${d.propName}?: ${d.className};`);
  }
  lines.push("");
  lines.push("  constructor(optionsOrHttp: GenesysHttpClientOptions | GenesysHttpClient) {");
  lines.push(
    "    this.http = optionsOrHttp instanceof GenesysHttpClient ? optionsOrHttp : new GenesysHttpClient(optionsOrHttp);",
  );
  lines.push("  }");
  lines.push("");

  for (const d of domains) {
    lines.push(`  /** ${escapeJsDoc(d.name)} API (${d.operationCount} operations) */`);
    lines.push(`  get ${d.propName}(): ${d.className} {`);
    lines.push(`    return (this._${d.propName} ??= new ${d.className}(this.http));`);
    lines.push("  }");
    lines.push("");
  }

  lines.push("}");
  lines.push("");
  return lines.join("\n");
}

function generateAccessManifest(categories) {
  const slugs = categories.map((c) => JSON.stringify(c.slug)).join(" | ");
  const manifestObj = {};
  for (const c of categories) {
    manifestObj[c.slug] = {
      name: c.name,
      operationCount: c.operationCount,
      oauthScopes: c.oauthScopes,
      permissions: c.permissions,
    };
  }

  return [
    "/* eslint-disable */",
    "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
    "// OAuth scope and permission manifest for all 87 Genesys Cloud API domains.",
    "",
    `export type GenesysDomainSlug = ${slugs};`,
    "",
    "export interface DomainAccessInfo {",
    "  readonly name: string;",
    "  readonly operationCount: number;",
    "  readonly oauthScopes: readonly string[];",
    "  readonly permissions: readonly string[];",
    "}",
    "",
    `export const DOMAIN_ACCESS_MANIFEST: Readonly<Record<GenesysDomainSlug, DomainAccessInfo>> = ${JSON.stringify(
      manifestObj,
      null,
      2,
    )};`,
    "",
    "/**",
    " * Return the deduplicated, sorted list of OAuth scopes required by a set of API domains.",
    " * Useful when configuring `scopes` in `buildAuthorizationUrl()` for your web app.",
    " */",
    "export function getRequiredScopesForDomains(",
    "  domains: readonly GenesysDomainSlug[],",
    "  options: { readonlyOnly?: boolean } = {},",
    "): string[] {",
    "  const scopes = new Set<string>();",
    "  for (const slug of domains) {",
    "    for (const scope of DOMAIN_ACCESS_MANIFEST[slug].oauthScopes) {",
    '      if (options.readonlyOnly && !scope.endsWith(":readonly")) continue;',
    "      scopes.add(scope);",
    "    }",
    "  }",
    "  return [...scopes].sort();",
    "}",
    "",
    "/**",
    " * Return the deduplicated, sorted list of Genesys RBAC permissions referenced by a set of domains.",
    " */",
    "export function getRequiredPermissionsForDomains(domains: readonly GenesysDomainSlug[]): string[] {",
    "  const perms = new Set<string>();",
    "  for (const slug of domains) {",
    "    for (const perm of DOMAIN_ACCESS_MANIFEST[slug].permissions) {",
    "      perms.add(perm);",
    "    }",
    "  }",
    "  return [...perms].sort();",
    "}",
    "",
  ].join("\n");
}

function main() {
  const indexPath = path.join(API_DIR, "index.json");
  const indexData = JSON.parse(readFileSync(indexPath, "utf8"));
  const categories = indexData.categories;

  mkdirSync(DOMAINS_OUT_DIR, { recursive: true });

  // Clean stale generated domain files.
  const expectedDomainFiles = new Set(categories.map((c) => `${c.slug}.ts`));
  expectedDomainFiles.add("index.ts");
  for (const file of readdirSync(DOMAINS_OUT_DIR)) {
    if (file.endsWith(".ts") && !expectedDomainFiles.has(file)) {
      rmSync(path.join(DOMAINS_OUT_DIR, file));
    }
  }

  const allDefinitions = {};
  const generatedDomains = [];
  let totalMethods = 0;

  for (const cat of categories) {
    const spec = JSON.parse(readFileSync(path.join(API_DIR, cat.file), "utf8"));
    for (const [defName, defSchema] of Object.entries(spec.definitions || {})) {
      if (!(defName in allDefinitions)) {
        allDefinitions[defName] = defSchema;
      }
    }

    const { className, content } = generateDomainFile(cat, spec);
    writeFileSync(path.join(DOMAINS_OUT_DIR, `${cat.slug}.ts`), content, "utf8");
    totalMethods += cat.operationCount;
    generatedDomains.push({
      slug: cat.slug,
      name: cat.name,
      propName: toCamelCase(cat.slug),
      className,
      operationCount: cat.operationCount,
    });
  }

  writeFileSync(path.join(OUT_DIR, "schemas.ts"), generateSchemasFile(allDefinitions), "utf8");
  writeFileSync(path.join(DOMAINS_OUT_DIR, "index.ts"), generateDomainsBarrel(generatedDomains), "utf8");
  writeFileSync(path.join(OUT_DIR, "client.ts"), generateUnifiedClient(generatedDomains), "utf8");
  writeFileSync(path.join(OUT_DIR, "access.ts"), generateAccessManifest(categories), "utf8");
  writeFileSync(
    path.join(OUT_DIR, "index.ts"),
    [
      "/* eslint-disable */",
      "// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.",
      "",
      'export { GenesysCloudClient } from "./client.js";',
      'export * from "./access.js";',
      'export * from "./domains/index.js";',
      'export type * as Schemas from "./schemas.js";',
      "",
    ].join("\n"),
    "utf8",
  );

  console.log(
    `Generated ${generatedDomains.length} API domains (${totalMethods.toLocaleString()} methods) ` +
      `and ${Object.keys(allDefinitions).length.toLocaleString()} schema interfaces into ${path.relative(REPO_ROOT, OUT_DIR)}`,
  );
}

main();
