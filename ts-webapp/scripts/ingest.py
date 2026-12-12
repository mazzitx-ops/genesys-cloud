#!/usr/bin/env python3
"""Ingest Genesys Cloud Public API v2 Swagger definitions into structured files.

Fetches the official Genesys Cloud Public API v2 Swagger 2.0 specification
(https://api.mypurecloud.com/api/v2/docs/swagger) and produces:

  gc-swagger/metadata.json           Spec provenance, Swagger metadata, and summary stats
  gc-swagger/index.json              Master category catalog (one entry per API tag)
  gc-swagger/endpoints.json          Flat catalog of all unique API operations
  gc-swagger/schemas.json            Schema-to-category cross-reference index
  gc-swagger/categories/<slug>.json  Self-contained Swagger 2.0 spec per API category

Uses only the Python 3 standard library for zero-dependency reproducibility.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

DEFAULT_SOURCE_URL = "https://api.mypurecloud.com/api/v2/docs/swagger"
API_EXPLORER_BASE_URL = "https://developer.genesys.cloud/devapps/api-explorer"
HTTP_METHODS = ("get", "post", "put", "patch", "delete", "head", "options")
HTTP_METHOD_ORDER = {m: i for i, m in enumerate(HTTP_METHODS)}


def slugify(name: str) -> str:
    """Convert an API category/tag name into a deterministic kebab-case filename slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError(f"Cannot generate slug from tag name: {name!r}")
    return slug


def api_explorer_url(method: str, path: str) -> str:
    """Build the Genesys Cloud API Explorer deep-link URL for an operation."""
    anchor_path = re.sub(r"[/{}]", "-", path)
    return f"{API_EXPLORER_BASE_URL}#{method.lower()}{anchor_path}"


def collect_definition_refs(obj: Any, found: set[str]) -> None:
    """Recursively collect all local #/definitions/<Name> references in a JSON object."""
    if isinstance(obj, dict):
        ref = obj.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/definitions/"):
            found.add(ref[len("#/definitions/") :])
        for value in obj.values():
            collect_definition_refs(value, found)
    elif isinstance(obj, list):
        for item in obj:
            collect_definition_refs(item, found)


def transitive_definitions(
    root_obj: Any, all_definitions: dict[str, Any]
) -> dict[str, Any]:
    """Compute the sorted transitive closure of all definitions referenced by root_obj."""
    seen: set[str] = set()
    collect_definition_refs(root_obj, seen)

    frontier = set(seen)
    while frontier:
        next_frontier: set[str] = set()
        for def_name in frontier:
            schema = all_definitions.get(def_name)
            if schema is None:
                continue
            refs_in_schema: set[str] = set()
            collect_definition_refs(schema, refs_in_schema)
            new_refs = refs_in_schema - seen
            seen.update(new_refs)
            next_frontier.update(new_refs)
        frontier = next_frontier

    return {name: all_definitions[name] for name in sorted(seen) if name in all_definitions}


def extract_oauth_scopes(operation: dict[str, Any]) -> list[str]:
    """Extract sorted unique OAuth scopes from an operation's security requirements."""
    scopes: set[str] = set()
    for sec_req in operation.get("security") or []:
        if isinstance(sec_req, dict):
            for scheme_scopes in sec_req.values():
                if isinstance(scheme_scopes, list):
                    scopes.update(s for s in scheme_scopes if isinstance(s, str))
    return sorted(scopes)


def extract_security_schemes(paths: dict[str, Any]) -> set[str]:
    """Extract all security scheme names referenced across a set of paths."""
    schemes: set[str] = set()
    for methods in paths.values():
        for method, operation in methods.items():
            if method not in HTTP_METHOD_ORDER or not isinstance(operation, dict):
                continue
            for sec_req in operation.get("security") or []:
                if isinstance(sec_req, dict):
                    schemes.update(sec_req.keys())
    return schemes


def extract_permissions(operation: dict[str, Any]) -> dict[str, Any] | None:
    """Extract normalized x-inin-requires-permissions metadata from an operation."""
    raw = operation.get("x-inin-requires-permissions")
    if not isinstance(raw, dict):
        return None
    perms = raw.get("permissions")
    perm_list = sorted(set(perms)) if isinstance(perms, list) else []
    result: dict[str, Any] = {
        "type": raw.get("type"),
        "permissions": perm_list,
    }
    return result


def fetch_spec(source: str, timeout: int) -> tuple[bytes, dict[str, Any]]:
    """Fetch the raw Swagger JSON bytes and provenance metadata from a URL or local path."""
    if source.startswith(("http://", "https://")):
        req = urllib.request.Request(
            source,
            headers={
                "User-Agent": "genesys-cloud-api-ingestor/1.0",
                "Accept": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_bytes = resp.read()
            etag = resp.headers.get("ETag")
            if etag:
                etag = etag.strip('"')
            provenance = {
                "url": source,
                "resolvedUrl": resp.geturl(),
                "apiExplorerUrl": API_EXPLORER_BASE_URL,
                "etag": etag,
                "lastModified": resp.headers.get("Last-Modified"),
                "sha256": hashlib.sha256(raw_bytes).hexdigest(),
                "sizeBytes": len(raw_bytes),
            }
            return raw_bytes, provenance

    local_path = Path(source).resolve()
    raw_bytes = local_path.read_bytes()
    provenance = {
        "url": DEFAULT_SOURCE_URL,
        "resolvedUrl": str(local_path),
        "apiExplorerUrl": API_EXPLORER_BASE_URL,
        "etag": None,
        "lastModified": None,
        "sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "sizeBytes": len(raw_bytes),
    }
    return raw_bytes, provenance


def write_json(path: Path, data: Any) -> None:
    """Write deterministic pretty-printed JSON with a trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    path.write_text(content, encoding="utf-8")


def ingest(spec: dict[str, Any], provenance: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    """Split a Genesys Cloud Swagger 2.0 spec into per-category specs and indexes."""
    paths: dict[str, Any] = spec.get("paths") or {}
    all_definitions: dict[str, Any] = spec.get("definitions") or {}
    security_definitions: dict[str, Any] = spec.get("securityDefinitions") or {}

    declared_tags_by_name: dict[str, dict[str, Any]] = {
        t["name"]: t for t in (spec.get("tags") or []) if isinstance(t, dict) and "name" in t
    }

    # Group paths/operations by tag and build flat endpoint catalog.
    tag_paths: dict[str, dict[str, dict[str, Any]]] = defaultdict(lambda: defaultdict(dict))
    endpoints: list[dict[str, Any]] = []
    all_oauth_scopes: set[str] = set()
    all_permissions: set[str] = set()
    deprecated_count = 0
    multi_tag_count = 0

    for path_key in sorted(paths.keys()):
        path_item = paths[path_key]
        if not isinstance(path_item, dict):
            continue
        methods = sorted(
            (m for m in path_item.keys() if m in HTTP_METHOD_ORDER),
            key=lambda m: HTTP_METHOD_ORDER[m],
        )
        for method in methods:
            operation = path_item[method]
            if not isinstance(operation, dict):
                continue

            tags = list(operation.get("tags") or [])
            if not tags:
                tags = ["Untagged"]
            if len(tags) > 1:
                multi_tag_count += 1

            is_deprecated = bool(operation.get("deprecated", False))
            if is_deprecated:
                deprecated_count += 1

            scopes = extract_oauth_scopes(operation)
            all_oauth_scopes.update(scopes)

            perms = extract_permissions(operation)
            if perms:
                all_permissions.update(perms["permissions"])

            tag_slugs = [slugify(t) for t in tags]
            endpoints.append(
                {
                    "method": method.upper(),
                    "path": path_key,
                    "operationId": operation.get("operationId"),
                    "summary": operation.get("summary") or "",
                    "deprecated": is_deprecated,
                    "tags": tags,
                    "categorySlugs": tag_slugs,
                    "categoryFiles": [f"categories/{s}.json" for s in tag_slugs],
                    "oauthScopes": scopes,
                    "permissions": perms,
                    "apiExplorerUrl": api_explorer_url(method, path_key),
                }
            )

            for tag in tags:
                tag_paths[tag][path_key][method] = operation

    # Check for slug collisions across active tags.
    slug_to_tag: dict[str, str] = {}
    for tag in sorted(tag_paths.keys()):
        slug = slugify(tag)
        if slug in slug_to_tag:
            raise ValueError(
                f"Slug collision: {slug!r} generated for both {slug_to_tag[slug]!r} and {tag!r}"
            )
        slug_to_tag[slug] = tag

    categories_dir = output_dir / "categories"
    categories_dir.mkdir(parents=True, exist_ok=True)

    # Remove stale category files from prior runs.
    expected_filenames = {f"{slug}.json" for slug in slug_to_tag}
    for existing in categories_dir.glob("*.json"):
        if existing.name not in expected_filenames:
            existing.unlink()

    category_index: list[dict[str, Any]] = []
    schema_to_categories: dict[str, list[str]] = defaultdict(list)

    for slug in sorted(slug_to_tag.keys()):
        tag = slug_to_tag[slug]
        cat_paths_raw = tag_paths[tag]

        # Canonicalize path and HTTP method ordering.
        cat_paths: dict[str, dict[str, Any]] = {}
        method_counts: Counter[str] = Counter()
        cat_deprecated = 0
        cat_scopes: set[str] = set()
        cat_perms: set[str] = set()

        for path_key in sorted(cat_paths_raw.keys()):
            ordered_methods: dict[str, Any] = {}
            for method in sorted(cat_paths_raw[path_key].keys(), key=lambda m: HTTP_METHOD_ORDER[m]):
                op = cat_paths_raw[path_key][method]
                ordered_methods[method] = op
                method_counts[method.upper()] += 1
                if op.get("deprecated"):
                    cat_deprecated += 1
                cat_scopes.update(extract_oauth_scopes(op))
                perms = extract_permissions(op)
                if perms:
                    cat_perms.update(perms["permissions"])
            cat_paths[path_key] = ordered_methods

        cat_defs = transitive_definitions(cat_paths, all_definitions)
        for def_name in cat_defs:
            schema_to_categories[def_name].append(slug)

        used_schemes = extract_security_schemes(cat_paths)
        cat_sec_defs = (
            {k: security_definitions[k] for k in sorted(used_schemes) if k in security_definitions}
            if used_schemes
            else {k: security_definitions[k] for k in sorted(security_definitions)}
        )

        tag_meta = declared_tags_by_name.get(tag, {"name": tag})

        cat_spec: dict[str, Any] = {
            "swagger": spec.get("swagger", "2.0"),
            "info": spec.get("info", {}),
            "host": spec.get("host"),
        }
        if spec.get("basePath") is not None:
            cat_spec["basePath"] = spec["basePath"]
        cat_spec["tags"] = [tag_meta]
        for key in ("schemes", "consumes", "produces"):
            if key in spec:
                cat_spec[key] = spec[key]
        if cat_sec_defs:
            cat_spec["securityDefinitions"] = cat_sec_defs
        cat_spec["paths"] = cat_paths
        cat_spec["definitions"] = cat_defs
        if "externalDocs" in spec:
            cat_spec["externalDocs"] = spec["externalDocs"]

        cat_file = categories_dir / f"{slug}.json"
        write_json(cat_file, cat_spec)

        # Self-validate zero dangling refs inside this category spec.
        refs_in_cat: set[str] = set()
        collect_definition_refs(cat_paths, refs_in_cat)
        collect_definition_refs(cat_defs, refs_in_cat)
        dangling = refs_in_cat - set(cat_defs.keys())
        if dangling:
            raise ValueError(
                f"Category {slug!r} has {len(dangling)} dangling definition refs: {sorted(dangling)[:5]}"
            )

        category_entry: dict[str, Any] = {
            "slug": slug,
            "name": tag,
            "description": tag_meta.get("description") or "",
            "externalDocs": tag_meta.get("externalDocs"),
            "file": f"categories/{slug}.json",
            "pathCount": len(cat_paths),
            "operationCount": sum(method_counts.values()),
            "deprecatedOperationCount": cat_deprecated,
            "definitionCount": len(cat_defs),
            "methods": {
                m.upper(): method_counts[m.upper()]
                for m in HTTP_METHODS
                if method_counts[m.upper()] > 0
            },
            "oauthScopes": sorted(cat_scopes),
            "permissions": sorted(cat_perms),
        }
        category_index.append(category_entry)

    # Build schema cross-reference index across all definitions (including unreferenced ones).
    schemas_index: dict[str, Any] = {}
    referenced_def_count = 0
    for def_name in sorted(all_definitions.keys()):
        cats = schema_to_categories.get(def_name, [])
        used = len(cats) > 0
        if used:
            referenced_def_count += 1
        schemas_index[def_name] = {
            "categories": cats,
            "usedByOperations": used,
        }

    unused_declared_tags = sorted(set(declared_tags_by_name.keys()) - set(tag_paths.keys()))

    stats = {
        "categories": len(category_index),
        "unusedDeclaredTags": len(unused_declared_tags),
        "paths": len(paths),
        "operations": len(endpoints),
        "deprecatedOperations": deprecated_count,
        "multiTagOperations": multi_tag_count,
        "definitions": len(all_definitions),
        "referencedDefinitions": referenced_def_count,
        "unreferencedDefinitions": len(all_definitions) - referenced_def_count,
        "oauthScopes": len(all_oauth_scopes),
        "permissions": len(all_permissions),
    }

    metadata: dict[str, Any] = {
        "source": provenance,
        "spec": {
            "swagger": spec.get("swagger"),
            "info": spec.get("info"),
            "host": spec.get("host"),
            "basePath": spec.get("basePath"),
            "schemes": spec.get("schemes"),
            "consumes": spec.get("consumes"),
            "produces": spec.get("produces"),
            "externalDocs": spec.get("externalDocs"),
            "securityDefinitions": security_definitions,
            "defaultResponses": spec.get("responses"),
        },
        "stats": stats,
        "unusedDeclaredTags": [declared_tags_by_name[t] for t in unused_declared_tags],
    }

    write_json(output_dir / "metadata.json", metadata)
    write_json(output_dir / "index.json", {"stats": stats, "categories": category_index})
    write_json(output_dir / "endpoints.json", {"count": len(endpoints), "endpoints": endpoints})
    write_json(output_dir / "schemas.json", {"count": len(schemas_index), "schemas": schemas_index})

    return stats


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(
        description="Ingest Genesys Cloud Public API v2 Swagger definitions into per-category specs and indexes."
    )
    parser.add_argument(
        "--source",
        default=DEFAULT_SOURCE_URL,
        help=f"Swagger 2.0 URL or local JSON file path (default: {DEFAULT_SOURCE_URL})",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=repo_root / "gc-swagger",
        help="Output directory for ingested specs and indexes (default: ../gc-swagger)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=60,
        help="HTTP request timeout in seconds (default: 60)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    print(f"Fetching Genesys Cloud Public API v2 Swagger spec from {args.source} ...")
    raw_bytes, provenance = fetch_spec(args.source, timeout=args.timeout)
    spec = json.loads(raw_bytes.decode("utf-8"))

    if spec.get("swagger") != "2.0" or "paths" not in spec:
        print("Error: input does not appear to be a valid Swagger 2.0 specification.", file=sys.stderr)
        return 1

    print(
        f"Downloaded {provenance['sizeBytes']:,} bytes "
        f"(sha256: {provenance['sha256'][:12]}..., last-modified: {provenance['lastModified']})"
    )
    stats = ingest(spec, provenance, args.output_dir)
    print(
        f"Ingested {stats['operations']:,} operations across {stats['paths']:,} paths, "
        f"{stats['categories']} categories, and {stats['definitions']:,} definitions "
        f"into {args.output_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
