#!/usr/bin/env python3
"""Generate a typed Python (sync + async) client library for ALL 87 Genesys Cloud
Public API v2 domains from the ingested Swagger 2.0 definitions in `gc-swagger/`.

Outputs (in `py-service/src/genesys_cloud/generated/`):
  schemas.py          All 5,130+ referenced Swagger schema TypedDicts
  domains/<slug>.py   One module per category with sync + async API classes (87 domains)
  domains/__init__.py Barrel exporting all 87 sync & async API classes
  client.py           Unified GenesysCloudClient (sync) & AsyncGenesysCloudClient (async)
  access.py           OAuth scope & permission manifest helpers
  __init__.py         Top-level generated barrel
"""

from __future__ import annotations

import json
import keyword
from pathlib import Path
import re
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
API_DIR = SCRIPT_DIR.parent
REPO_ROOT = API_DIR.parent
OUT_DIR = REPO_ROOT / "py-service" / "src" / "genesys_cloud" / "generated"
DOMAINS_OUT_DIR = OUT_DIR / "domains"

HTTP_METHODS = ("get", "post", "put", "patch", "delete", "head", "options")


def to_pascal_case(slug: str) -> str:
    return "".join(part[:1].upper() + part[1:] for part in slug.split("-") if part)


def to_snake_case(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    s2 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1)
    snake = re.sub(r"[^a-zA-Z0-9]+", "_", s2).strip("_").lower()
    if keyword.iskeyword(snake):
        snake = f"{snake}_"
    return snake


def escape_docstring(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"').replace("\r\n", "\n").strip()


def api_explorer_url(method: str, api_path: str) -> str:
    anchor = re.sub(r"[/{}]", "-", api_path)
    return f"https://developer.genesys.cloud/devapps/api-explorer#{method.lower()}{anchor}"


def schema_to_py_type(schema: Any, ref_prefix: str = "", *, typing_alias: str = "_t") -> str:
    if not isinstance(schema, dict):
        return f"{typing_alias}.Any"

    ref = schema.get("$ref")
    if isinstance(ref, str) and ref.startswith("#/definitions/"):
        ref_name = ref[len("#/definitions/") :]
        return f"{ref_prefix}{ref_name}" if ref_prefix else ref_name

    enum_vals = schema.get("enum")
    if isinstance(enum_vals, list) and enum_vals:
        literals: list[str] = []
        seen: set[str] = set()
        for val in enum_vals:
            if isinstance(val, (str, int, bool)):
                lit = repr(val)
                if lit not in seen:
                    seen.add(lit)
                    literals.append(lit)
        if literals:
            return f"{typing_alias}.Literal[{', '.join(literals)}]"

    stype = schema.get("type")
    if stype == "string":
        return "str"
    if stype == "integer":
        return "int"
    if stype == "number":
        return "float"
    if stype == "boolean":
        return "bool"

    if stype == "array":
        item_type = schema_to_py_type(schema.get("items"), ref_prefix, typing_alias=typing_alias)
        return f"list[{item_type}]"

    if stype == "object" or "properties" in schema or "additionalProperties" in schema:
        add_props = schema.get("additionalProperties")
        if isinstance(add_props, dict):
            val_type = schema_to_py_type(add_props, ref_prefix, typing_alias=typing_alias)
            return f"dict[str, {val_type}]"
        return f"dict[str, {typing_alias}.Any]"

    return f"{typing_alias}.Any"


def get_success_return_type(operation: dict[str, Any], ref_prefix: str = "_schemas.") -> str:
    responses = operation.get("responses") or {}
    success_codes = sorted(c for c in responses.keys() if re.fullmatch(r"2\d\d", c))
    if not success_codes:
        return "_t.Any"

    types: list[str] = []
    for code in success_codes:
        resp = responses[code]
        if code == "204":
            types.append("None")
            continue
        if isinstance(resp, dict) and resp.get("schema"):
            types.append(schema_to_py_type(resp["schema"], ref_prefix))
        else:
            produces = operation.get("produces") or []
            if "text/plain" in produces or "text/calendar" in produces:
                types.append("str")
            else:
                types.append("None")

    unique = list(dict.fromkeys(types))
    return " | ".join(unique)


def generate_schemas_file(all_definitions: dict[str, Any]) -> str:
    lines = [
        '"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.',
        "",
        "Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "import typing as _t",
        "",
    ]

    for name in sorted(all_definitions.keys()):
        schema = all_definitions[name]
        props: dict[str, Any] = schema.get("properties") or {}
        prop_names = sorted(props.keys())

        if not prop_names:
            lines.append(f"class {name}(_t.TypedDict, total=False):")
            desc = schema.get("description")
            if desc:
                lines.append(f'    """{escape_docstring(desc)}"""')
            lines.append("    pass")
            lines.append("")
            continue

        needs_functional = any(
            keyword.iskeyword(p) or not p.isidentifier() for p in prop_names
        )

        if needs_functional:
            lines.append(f"{name} = _t.TypedDict(")
            lines.append(f"    {name!r},")
            lines.append("    {")
            for prop_name in prop_names:
                py_type = schema_to_py_type(props[prop_name], "", typing_alias="_t")
                # Stringify annotations in functional TypedDict so forward refs never raise NameError at import.
                lines.append(f"        {prop_name!r}: {py_type!r},")
            lines.append("    },")
            lines.append("    total=False,")
            lines.append(")")
            lines.append("")
        else:
            lines.append(f"class {name}(_t.TypedDict, total=False):")
            desc = schema.get("description")
            if desc:
                lines.append(f'    """{escape_docstring(desc)}"""')
            for prop_name in prop_names:
                py_type = schema_to_py_type(props[prop_name], "", typing_alias="_t")
                lines.append(f"    {prop_name}: {py_type}")
            lines.append("")

    return "\n".join(lines) + "\n"


def _build_operation_method(
    *,
    op: dict[str, Any],
    method: str,
    api_path: str,
    is_async: bool,
) -> list[str]:
    method_name = to_snake_case(op["operationId"])
    params = op.get("parameters") or []
    path_params = [p for p in params if p.get("in") == "path"]
    query_params = [p for p in params if p.get("in") == "query"]
    header_params = [p for p in params if p.get("in") == "header"]
    body_param = next((p for p in params if p.get("in") == "body"), None)

    sig_parts: list[str] = ["self"]
    kw_parts: list[str] = []

    for p in path_params:
        arg_name = to_snake_case(p["name"])
        arg_type = schema_to_py_type(p, "_schemas.")
        kw_parts.append(f"{arg_name}: {arg_type}")

    if body_param is not None:
        body_type = schema_to_py_type(body_param.get("schema"), "_schemas.")
        if body_param.get("required"):
            kw_parts.append(f"body: {body_type} | _t.Mapping[str, _t.Any]")
        else:
            kw_parts.append(f"body: {body_type} | _t.Mapping[str, _t.Any] | None = None")

    if query_params:
        kw_parts.append("query: _t.Mapping[str, _t.Any] | None = None")

    kw_parts.append("headers: _t.Mapping[str, str | None] | None = None")
    kw_parts.append("timeout: float | None = None")

    if kw_parts:
        sig_parts.append("*")
        sig_parts.extend(kw_parts)

    return_type = get_success_return_type(op)
    def_kw = "async def" if is_async else "def"
    await_kw = "await " if is_async else ""

    lines: list[str] = [
        f"    {def_kw} {method_name}(",
        *[f"        {part}," for part in sig_parts],
        f"    ) -> {return_type}:",
    ]

    # Build docstring
    doc_lines: list[str] = []
    summary = op.get("summary") or ""
    if summary:
        doc_lines.append(escape_docstring(summary))
    doc_lines.append(f"{method.upper()} {api_path}")

    scopes = sorted(
        {
            s
            for sec in (op.get("security") or [])
            if isinstance(sec, dict)
            for vals in sec.values()
            if isinstance(vals, list)
            for s in vals
            if isinstance(s, str)
        }
    )
    if scopes:
        doc_lines.append(f"OAuth Scopes: {', '.join(scopes)}")

    perms = op.get("x-inin-requires-permissions")
    if isinstance(perms, dict) and perms.get("permissions"):
        perm_list = sorted(set(perms["permissions"]))
        doc_lines.append(f"Permissions ({perms.get('type', 'ANY')}): {', '.join(perm_list)}")

    if query_params:
        qnames = ", ".join(p["name"] for p in query_params)
        doc_lines.append(f"Query params: {qnames}")
    if header_params:
        hnames = ", ".join(p["name"] for p in header_params)
        doc_lines.append(f"Header params: {hnames}")
    if op.get("deprecated"):
        doc_lines.append("DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.")
    doc_lines.append(f"Docs: {api_explorer_url(method, api_path)}")

    if len(doc_lines) == 1:
        lines.append(f'        """{doc_lines[0]}"""')
    else:
        lines.append(f'        """{doc_lines[0]}')
        lines.append("")
        for dl in doc_lines[1:]:
            lines.append(f"        {dl}")
        lines.append('        """')

    call_args = [
        f"method={method.upper()!r},",
        f"path={api_path!r},",
    ]
    if path_params:
        entries = ", ".join(f"{p['name']!r}: {to_snake_case(p['name'])}" for p in path_params)
        call_args.append(f"path_params={{{entries}}},")
    if query_params:
        call_args.append("query=query,")
        multi = [q["name"] for q in query_params if q.get("collectionFormat") == "multi"]
        if multi:
            cf = ", ".join(f"{name!r}: 'multi'" for name in multi)
            call_args.append(f"query_collection_formats={{{cf}}},")
    if body_param is not None:
        call_args.append("body=body,")

    consumes = op.get("consumes") or []
    if consumes and consumes[0] != "application/json":
        call_args.append(f"content_type={consumes[0]!r},")
    produces = op.get("produces") or []
    if produces and produces[0] != "application/json":
        call_args.append(f"accept={produces[0]!r},")

    call_args.append("headers=headers,")
    call_args.append("timeout=timeout,")

    lines.append(f"        return {await_kw}self._http.request(")
    for arg in call_args:
        lines.append(f"            {arg}")
    lines.append("        )")
    lines.append("")
    return lines


def generate_domain_file(category_meta: dict[str, Any], spec: dict[str, Any]) -> tuple[str, str, str, str]:
    slug = category_meta["slug"]
    module_name = slug.replace("-", "_")
    base_class = f"{to_pascal_case(slug)}Api"
    async_class = f"Async{base_class}"

    lines = [
        f'"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.',
        "",
        f"Domain: {category_meta['name']} ({slug}) — {category_meta['operationCount']} operations.",
        "Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "import typing as _t",
        "",
        "from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient",
        "from .. import schemas as _schemas",
        "",
    ]

    operations: list[tuple[str, str, dict[str, Any]]] = []
    for api_path in sorted((spec.get("paths") or {}).keys()):
        path_item = spec["paths"][api_path]
        for method in HTTP_METHODS:
            op = path_item.get(method)
            if op:
                operations.append((api_path, method, op))

    # Sync domain class
    lines.append(f"class {base_class}:")
    lines.append(f'    """Synchronous {category_meta["name"]} API ({len(operations)} operations)."""')
    lines.append("")
    lines.append("    def __init__(self, http: GenesysHttpClient) -> None:")
    lines.append("        self._http = http")
    lines.append("")
    for api_path, method, op in operations:
        lines.extend(_build_operation_method(op=op, method=method, api_path=api_path, is_async=False))

    # Async domain class
    lines.append(f"class {async_class}:")
    lines.append(f'    """Asynchronous {category_meta["name"]} API ({len(operations)} operations)."""')
    lines.append("")
    lines.append("    def __init__(self, http: AsyncGenesysHttpClient) -> None:")
    lines.append("        self._http = http")
    lines.append("")
    for api_path, method, op in operations:
        lines.extend(_build_operation_method(op=op, method=method, api_path=api_path, is_async=True))

    lines.append(f"__all__ = [{base_class!r}, {async_class!r}]")
    lines.append("")

    return module_name, base_class, async_class, "\n".join(lines)


def generate_domains_init(domains: list[dict[str, Any]]) -> str:
    lines = [
        '"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY."""',
        "",
    ]
    all_names: list[str] = []
    for d in domains:
        lines.append(f"from .{d['module_name']} import {d['async_class']}, {d['sync_class']}")
        all_names.extend([d["sync_class"], d["async_class"]])
    lines.append("")
    lines.append("__all__ = [")
    for name in sorted(all_names):
        lines.append(f"    {name!r},")
    lines.append("]")
    lines.append("")
    return "\n".join(lines)


def generate_unified_client(domains: list[dict[str, Any]]) -> str:
    lines = [
        '"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.',
        "",
        "Unified lazy-instantiated sync & async clients covering all 87 Genesys Cloud API v2 domains.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from ..core.auth import (",
        "    AsyncClientCredentialsTokenProvider,",
        "    AsyncTokenProvider,",
        "    ClientCredentialsTokenProvider,",
        "    TokenProvider,",
        ")",
        "from ..core.client import AsyncGenesysHttpClient, GenesysHttpClient",
    ]
    for d in domains:
        lines.append(f"from .domains.{d['module_name']} import {d['async_class']}, {d['sync_class']}")
    lines.append("")
    lines.append("")

    # Sync client
    lines.extend(
        [
            "class GenesysCloudClient:",
            '    """Synchronous Genesys Cloud API v2 client with lazy properties for all 87 domains."""',
            "",
            "    def __init__(",
            "        self,",
            "        http: GenesysHttpClient | None = None,",
            "        *,",
            "        region: str | None = None,",
            "        token_provider: TokenProvider | None = None,",
            "        timeout: float = 30.0,",
            "        max_retries: int = 3,",
            "    ) -> None:",
            "        if http is not None:",
            "            self.http = http",
            "        else:",
            "            if not region or token_provider is None:",
            '                raise ValueError("Provide either `http` or both `region` and `token_provider`.")',
            "            self.http = GenesysHttpClient(",
            "                region=region,",
            "                token_provider=token_provider,",
            "                timeout=timeout,",
            "                max_retries=max_retries,",
            "            )",
        ]
    )
    for d in domains:
        lines.append(f"        self._{d['prop_name']}: {d['sync_class']} | None = None")
    lines.extend(
        [
            "",
            "    @classmethod",
            "    def from_client_credentials(",
            "        cls,",
            "        *,",
            "        region: str,",
            "        client_id: str,",
            "        client_secret: str,",
            "        timeout: float = 30.0,",
            "        max_retries: int = 3,",
            "    ) -> GenesysCloudClient:",
            "        provider = ClientCredentialsTokenProvider(",
            "            region=region, client_id=client_id, client_secret=client_secret",
            "        )",
            "        return cls(",
            "            region=region,",
            "            token_provider=provider,",
            "            timeout=timeout,",
            "            max_retries=max_retries,",
            "        )",
            "",
            "    def close(self) -> None:",
            "        self.http.close()",
            "",
            "    def __enter__(self) -> GenesysCloudClient:",
            "        return self",
            "",
            "    def __exit__(self, *args: object) -> None:",
            "        self.close()",
            "",
        ]
    )
    for d in domains:
        lines.extend(
            [
                "    @property",
                f"    def {d['prop_name']}(self) -> {d['sync_class']}:",
                f'        """{d["name"]} API ({d["operation_count"]} operations)."""',
                f"        if self._{d['prop_name']} is None:",
                f"            self._{d['prop_name']} = {d['sync_class']}(self.http)",
                f"        return self._{d['prop_name']}",
                "",
            ]
        )

    # Async client
    lines.extend(
        [
            "",
            "class AsyncGenesysCloudClient:",
            '    """Asynchronous Genesys Cloud API v2 client with lazy properties for all 87 domains."""',
            "",
            "    def __init__(",
            "        self,",
            "        http: AsyncGenesysHttpClient | None = None,",
            "        *,",
            "        region: str | None = None,",
            "        token_provider: AsyncTokenProvider | None = None,",
            "        timeout: float = 30.0,",
            "        max_retries: int = 3,",
            "    ) -> None:",
            "        if http is not None:",
            "            self.http = http",
            "        else:",
            "            if not region or token_provider is None:",
            '                raise ValueError("Provide either `http` or both `region` and `token_provider`.")',
            "            self.http = AsyncGenesysHttpClient(",
            "                region=region,",
            "                token_provider=token_provider,",
            "                timeout=timeout,",
            "                max_retries=max_retries,",
            "            )",
        ]
    )
    for d in domains:
        lines.append(f"        self._{d['prop_name']}: {d['async_class']} | None = None")
    lines.extend(
        [
            "",
            "    @classmethod",
            "    def from_client_credentials(",
            "        cls,",
            "        *,",
            "        region: str,",
            "        client_id: str,",
            "        client_secret: str,",
            "        timeout: float = 30.0,",
            "        max_retries: int = 3,",
            "    ) -> AsyncGenesysCloudClient:",
            "        provider = AsyncClientCredentialsTokenProvider(",
            "            region=region, client_id=client_id, client_secret=client_secret",
            "        )",
            "        return cls(",
            "            region=region,",
            "            token_provider=provider,",
            "            timeout=timeout,",
            "            max_retries=max_retries,",
            "        )",
            "",
            "    async def aclose(self) -> None:",
            "        await self.http.aclose()",
            "",
            "    async def __aenter__(self) -> AsyncGenesysCloudClient:",
            "        return self",
            "",
            "    async def __aexit__(self, *args: object) -> None:",
            "        await self.aclose()",
            "",
        ]
    )
    for d in domains:
        lines.extend(
            [
                "    @property",
                f"    def {d['prop_name']}(self) -> {d['async_class']}:",
                f'        """{d["name"]} API ({d["operation_count"]} operations)."""',
                f"        if self._{d['prop_name']} is None:",
                f"            self._{d['prop_name']} = {d['async_class']}(self.http)",
                f"        return self._{d['prop_name']}",
                "",
            ]
        )

    lines.append('__all__ = ["AsyncGenesysCloudClient", "GenesysCloudClient"]')
    lines.append("")
    return "\n".join(lines)


def generate_access_manifest(categories: list[dict[str, Any]]) -> str:
    manifest: dict[str, dict[str, Any]] = {}
    for c in categories:
        manifest[c["slug"]] = {
            "name": c["name"],
            "operation_count": c["operationCount"],
            "oauth_scopes": c["oauthScopes"],
            "permissions": c["permissions"],
        }

    slugs_literal = ", ".join(repr(c["slug"]) for c in categories)
    manifest_json = json.dumps(manifest, indent=2)

    return "\n".join(
        [
            '"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.',
            "",
            "OAuth scope and permission manifest for all 87 Genesys Cloud API domains.",
            '"""',
            "",
            "from __future__ import annotations",
            "",
            "from collections.abc import Iterable",
            "from typing import Literal, TypedDict",
            "",
            f"GenesysDomainSlug = Literal[{slugs_literal}]",
            "",
            "",
            "class DomainAccessInfo(TypedDict):",
            "    name: str",
            "    operation_count: int",
            "    oauth_scopes: list[str]",
            "    permissions: list[str]",
            "",
            "",
            f"DOMAIN_ACCESS_MANIFEST: dict[str, DomainAccessInfo] = {manifest_json}",
            "",
            "",
            "def get_required_scopes_for_domains(",
            "    domains: Iterable[str],",
            "    *,",
            "    readonly_only: bool = False,",
            ") -> list[str]:",
            '    """Return deduplicated, sorted OAuth scopes required by the given domain slugs."""',
            "    scopes: set[str] = set()",
            "    for slug in domains:",
            "        info = DOMAIN_ACCESS_MANIFEST[slug]",
            '        for scope in info["oauth_scopes"]:',
            '            if readonly_only and not scope.endswith(":readonly"):',
            "                continue",
            "            scopes.add(scope)",
            "    return sorted(scopes)",
            "",
            "",
            "def get_required_permissions_for_domains(domains: Iterable[str]) -> list[str]:",
            '    """Return deduplicated, sorted Genesys RBAC permissions for the given domain slugs."""',
            "    perms: set[str] = set()",
            "    for slug in domains:",
            '        perms.update(DOMAIN_ACCESS_MANIFEST[slug]["permissions"])',
            "    return sorted(perms)",
            "",
            "",
            "__all__ = [",
            '    "DOMAIN_ACCESS_MANIFEST",',
            '    "DomainAccessInfo",',
            '    "GenesysDomainSlug",',
            '    "get_required_permissions_for_domains",',
            '    "get_required_scopes_for_domains",',
            "]",
            "",
        ]
    )


def main() -> int:
    index_data = json.loads((API_DIR / "index.json").read_text(encoding="utf-8"))
    categories = index_data["categories"]

    DOMAINS_OUT_DIR.mkdir(parents=True, exist_ok=True)

    expected_files = {f"{c['slug'].replace('-', '_')}.py" for c in categories}
    expected_files.add("__init__.py")
    for existing in DOMAINS_OUT_DIR.glob("*.py"):
        if existing.name not in expected_files:
            existing.unlink()

    all_definitions: dict[str, Any] = {}
    generated_domains: list[dict[str, Any]] = []
    total_methods = 0

    for cat in categories:
        spec = json.loads((API_DIR / cat["file"]).read_text(encoding="utf-8"))
        for def_name, def_schema in (spec.get("definitions") or {}).items():
            if def_name not in all_definitions:
                all_definitions[def_name] = def_schema

        module_name, sync_class, async_class, content = generate_domain_file(cat, spec)
        (DOMAINS_OUT_DIR / f"{module_name}.py").write_text(content, encoding="utf-8")
        total_methods += cat["operationCount"]
        generated_domains.append(
            {
                "slug": cat["slug"],
                "name": cat["name"],
                "module_name": module_name,
                "prop_name": module_name,
                "sync_class": sync_class,
                "async_class": async_class,
                "operation_count": cat["operationCount"],
            }
        )

    (OUT_DIR / "schemas.py").write_text(generate_schemas_file(all_definitions), encoding="utf-8")
    (DOMAINS_OUT_DIR / "__init__.py").write_text(
        generate_domains_init(generated_domains), encoding="utf-8"
    )
    (OUT_DIR / "client.py").write_text(
        generate_unified_client(generated_domains), encoding="utf-8"
    )
    (OUT_DIR / "access.py").write_text(generate_access_manifest(categories), encoding="utf-8")
    (OUT_DIR / "__init__.py").write_text(
        "\n".join(
            [
                '"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY."""',
                "",
                "from . import schemas",
                "from .access import (",
                "    DOMAIN_ACCESS_MANIFEST,",
                "    DomainAccessInfo,",
                "    GenesysDomainSlug,",
                "    get_required_permissions_for_domains,",
                "    get_required_scopes_for_domains,",
                ")",
                "from .client import AsyncGenesysCloudClient, GenesysCloudClient",
                "from .domains import *",
                "",
            ]
        ),
        encoding="utf-8",
    )

    rel_out = OUT_DIR.relative_to(REPO_ROOT)
    print(
        f"Generated {len(generated_domains)} Python API domains "
        f"({total_methods:,} sync + {total_methods:,} async methods) "
        f"and {len(all_definitions):,} schema TypedDicts into {rel_out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
