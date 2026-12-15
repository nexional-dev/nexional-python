"""Genera src/nexional/_generated/* a partir de openapi/openapi-v1.json.

Uso: python scripts/generate.py   (no edites a mano los ficheros generados)
"""

from __future__ import annotations

import json
import keyword
import re
from pathlib import Path

from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "openapi" / "openapi-v1.json").read_text(encoding="utf-8"))
OUT = ROOT / "src" / "nexional" / "_generated"
HEADER = "# Generado por scripts/generate.py desde openapi/openapi-v1.json. No editar a mano.\n"
SCHEMAS: dict = SPEC["components"]["schemas"]
RENAMES = {"Error": "ErrorResponse"}
RESERVED = set(dir(BaseModel)) | {"model_config"}


def pascal(s: str) -> str:
    return "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", s) if p)


def snake(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "_", s)
    s = re.sub(r"(?<=[a-z0-9])([A-Z])", r"_\1", s)
    return s.strip("_").lower()


def model_name(ref_or_name: str) -> str:
    name = ref_or_name.split("/")[-1]
    return RENAMES.get(name, pascal(name))


def attr_name(prop: str) -> str:
    name = snake(prop) if not re.fullmatch(r"[a-z_][a-z0-9_]*", prop) else prop
    if keyword.iskeyword(name) or name in RESERVED:
        name += "_"
    return name


def resolve(s: dict | None) -> dict | None:
    if s and "$ref" in s:
        return SCHEMAS[s["$ref"].split("/")[-1]]
    return s


def docstring(text: str | None, indent: str) -> str:
    if not text:
        return ""
    text = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"').strip()
    lines = text.split("\n")
    if len(lines) == 1:
        return f'{indent}"""{lines[0]}"""\n'
    body = "\n".join((indent + line).rstrip() for line in lines)
    return f'{indent}"""\n{body}\n{indent}"""\n'


class Models:
    """Acumula clases pydantic, incluidas las anónimas anidadas."""

    def __init__(self) -> None:
        self.blocks: list[str] = []
        self.names: set[str] = set()

    def type_of(self, s: dict | None, hint: str, *, for_input: bool = False) -> str:
        if not s:
            return "Any"
        if "$ref" in s:
            name = model_name(s["$ref"])
            return f"Union[{name}, Dict[str, Any]]" if for_input else name
        if "const" in s:
            return f"Literal[{s['const']!r}]"
        if "enum" in s:
            return "Literal[" + ", ".join(repr(v) for v in s["enum"]) + "]"
        if "anyOf" in s or "oneOf" in s:
            parts = [self.type_of(x, hint, for_input=for_input) for x in s.get("anyOf") or s["oneOf"]]
            return self._union(parts)
        t = s.get("type")
        if isinstance(t, list):
            return self._union([self.type_of({**s, "type": x}, hint, for_input=for_input) for x in t])
        if t == "string":
            fmt = s.get("format")
            if fmt == "date-time":
                return "Union[datetime, str]" if for_input else "datetime"
            if fmt == "date":
                return "Union[date, str]" if for_input else "date"
            return "str"
        if t == "integer":
            return "int"
        if t == "number":
            return "float"
        if t == "boolean":
            return "bool"
        if t == "null":
            return "None"
        if t == "array":
            return f"List[{self.type_of(s.get('items'), hint, for_input=for_input)}]"
        if s.get("properties"):
            if for_input:
                return "Dict[str, Any]"
            return self.add_model(hint, s)
        ap = s.get("additionalProperties")
        value = self.type_of(ap, hint + "Value", for_input=for_input) if isinstance(ap, dict) else "Any"
        return f"Dict[str, {value}]"

    @staticmethod
    def _union(parts: list[str]) -> str:
        flat: list[str] = []
        for p in parts:
            if p not in flat:
                flat.append(p)
        has_none = "None" in flat
        flat = [p for p in flat if p != "None"]
        inner = flat[0] if len(flat) == 1 else "Union[" + ", ".join(flat) + "]"
        if not flat:
            return "None"
        return f"Optional[{inner}]" if has_none else inner

    def add_model(self, name: str, s: dict, description: str | None = None) -> str:
        if name in self.names:
            return name
        self.names.add(name)
        required = set(s.get("required", []))
        lines = [f"class {name}(NexionalModel):\n"]
        lines.append(docstring(description or s.get("description"), "    "))
        fields = []
        for prop, ps in s.get("properties", {}).items():
            attr = attr_name(prop)
            ptype = self.type_of(ps, name + pascal(prop))
            desc = ps.get("description") or (resolve(ps) or {}).get("description")
            alias = f", alias={prop!r}" if attr != prop else ""
            if prop in required:
                default = f" = Field(...{alias})" if alias else ""
            else:
                if not ptype.startswith("Optional["):
                    ptype = f"Optional[{ptype}]"
                default = f" = Field(None{alias})" if alias else " = None"
            fields.append(f"    {attr}: {ptype}{default}\n" + docstring(desc, "    "))
        if not fields and not (description or s.get("description")):
            fields.append("    pass\n")
        lines.extend(fields)
        self.blocks.append("".join(lines))
        return name


IMPORTS = """from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Literal, Optional, Union

from pydantic import Field

from .._models import NexionalModel

"""


def generate_models() -> str:
    m = Models()
    for name in sorted(SCHEMAS):
        s = SCHEMAS[name]
        if s.get("type") == "object" and "properties" in s:
            m.add_model(model_name(name), s)
        else:
            m.blocks.append(f"{model_name(name)} = {m.type_of(s, model_name(name))}\n")
    body = "\n\n".join(m.blocks)
    exports = sorted(m.names | {model_name(n) for n in SCHEMAS})
    rebuild = "\n".join(f"{n}.model_rebuild()" for n in sorted(m.names))
    return HEADER + IMPORTS + body + "\n\n" + rebuild + "\n\n__all__ = [\n" + "".join(f"    {n!r},\n" for n in exports) + "]\n"


def generate_webhooks() -> tuple[str, list[str]]:
    m = Models()
    events = []
    for event, item in SPEC.get("webhooks", {}).items():
        op = item["post"]
        schema = op["requestBody"]["content"]["application/json"]["schema"]
        name = pascal(event) + "Event"
        m.add_model(name, schema, op.get("summary"))
        events.append((event, name))
    union = "WebhookEvent = Annotated[\n    Union[\n" + "".join(f"        {n},\n" for _, n in events) + '    ],\n    Field(discriminator="type"),\n]\n'
    types = "WEBHOOK_EVENT_TYPES = (\n" + "".join(f"    {e!r},\n" for e, _ in events) + ")\n"
    imports = IMPORTS.replace("from pydantic import Field", "from pydantic import Field\nfrom typing_extensions import Annotated").replace(
        "from .._models import NexionalModel", "from .._models import NexionalModel\nfrom .models import *  # noqa: F403"
    )
    rebuild = "\n".join(f"{n}.model_rebuild()" for n in sorted(m.names))
    names = sorted(m.names)
    code = HEADER + "# ruff: noqa: F405\n" + imports + "\n\n".join(m.blocks) + "\n\n" + rebuild + "\n\n" + union + "\n" + types
    code += "\n__all__ = [\n" + "".join(f"    {n!r},\n" for n in names + ["WebhookEvent", "WEBHOOK_EVENT_TYPES"]) + "]\n"
    return code, names


def collect_ops() -> list[dict]:
    ops = []
    params_lib = SPEC["components"].get("parameters", {})
    m = Models()
    for path, item in SPEC["paths"].items():
        for method, op in item.items():
            if "operationId" not in op:
                continue
            params = [params_lib[p["$ref"].split("/")[-1]] if "$ref" in p else p for p in op.get("parameters", [])]
            path_params = [next(p for p in params if p["in"] == "path" and p["name"] == n) for n in re.findall(r"\{([^}]+)\}", path)]
            query = [p for p in params if p["in"] == "query"]
            idem = any(p["in"] == "header" and p["name"].lower() == "idempotency-key" for p in params)
            body = (op.get("requestBody") or {}).get("content", {}).get("application/json", {}).get("schema")
            body_schema = resolve(body)
            if body and query:
                raise SystemExit(f"{op['operationId']}: query y body a la vez no soportado")
            ok = sorted(c for c in op["responses"] if c.startswith("2"))[0]
            ok_schema = (op["responses"][ok].get("content") or {}).get("application/json", {}).get("schema")
            resp = m.type_of(ok_schema, "X") if ok_schema else "None"
            page = None
            r = resolve(ok_schema)
            if r and r.get("properties"):
                items_key = next((k for k in ("data", "items") if r["properties"].get(k, {}).get("type") == "array"), None)
                next_key = next((k for k in ("next_cursor", "next_offset") if k in r["properties"]), None)
                param = "cursor" if next_key == "next_cursor" else "offset"
                if items_key and next_key and any(q["name"] == param for q in query):
                    page = {"items": items_key, "next": next_key, "param": param, "item": m.type_of(r["properties"][items_key]["items"], "X")}
            # Argumentos con nombre: filtros o campos del cuerpo
            kwargs = []
            for q in query:
                kwargs.append(
                    {
                        "name": attr_name(q["name"]),
                        "wire": q["name"],
                        "type": m.type_of(q.get("schema"), "X", for_input=True),
                        "required": bool(q.get("required")),
                        "doc": q.get("description") or q.get("schema", {}).get("description"),
                    }
                )
            if body_schema:
                req = set(body_schema.get("required", []))
                for prop, ps in body_schema.get("properties", {}).items():
                    kwargs.append(
                        {"name": attr_name(prop), "wire": prop, "type": m.type_of(ps, "X", for_input=True), "required": prop in req, "doc": ps.get("description")}
                    )
            names = [snake(p["name"]) for p in path_params] + [k["name"] for k in kwargs]
            if len(names) != len(set(names)) or {"request_options", "idempotency_key"} & set(names):
                raise SystemExit(f"{op['operationId']}: nombres de argumento repetidos {names}")
            ops.append(
                {
                    "id": op["operationId"],
                    "py": snake(op["operationId"]),
                    "method": method.upper(),
                    "path": path,
                    "op": op,
                    "path_params": [snake(p["name"]) for p in path_params],
                    "path_wire": [p["name"] for p in path_params],
                    "kwargs": kwargs,
                    "query": bool(query),
                    "body": body_schema is not None,
                    "body_free": bool(body_schema and body_schema.get("additionalProperties") and not body_schema.get("properties")),
                    "idem": idem,
                    "resp": resp,
                    "page": page,
                }
            )
    return sorted(ops, key=lambda o: o["py"])


def generate_client(ops: list[dict]) -> str:
    out = [
        HEADER,
        """# ruff: noqa: E501
from __future__ import annotations

from datetime import date, datetime
from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union
from urllib.parse import quote

from .._pagination import AsyncPageRequest, PageSpec, SyncPage
from .._types import NOT_GIVEN, NotGiven, RequestOptions
from .models import *  # noqa: F403

if TYPE_CHECKING:
    from .._base import AsyncAPI, SyncAPI

__all__ = ["SyncOperations", "AsyncOperations"]


def _p(value: str) -> str:
    return quote(str(value), safe="")

""",
    ]
    for asynchronous in (False, True):
        cls = "AsyncOperations" if asynchronous else "SyncOperations"
        api = "AsyncAPI" if asynchronous else "SyncAPI"
        out.append(f'class {cls}:\n    """Métodos de la API REST v1. Cada nombre es el ``operationId`` en snake_case."""\n\n    _api: {api}\n\n')
        for o in ops:
            args = ["self"] + [f"{p}: str" for p in o["path_params"]]
            kw = []
            for k in sorted(o["kwargs"], key=lambda k: not k["required"]):
                if k["required"]:
                    kw.append(f"{k['name']}: {k['type']}")
                else:
                    t = k["type"]
                    kw.append(f"{k['name']}: Union[{t}, NotGiven] = NOT_GIVEN")
            if o["idem"]:
                kw.append("idempotency_key: Optional[str] = None")
            kw.append("request_options: Optional[RequestOptions] = None")
            sig = ", ".join(args + ["*"] + kw)
            path_expr = 'f"' + re.sub(r"\{([^}]+)\}", lambda mm: "{_p(" + snake(mm.group(1)) + ")}", o["path"]) + '"'
            data = "{" + ", ".join(f"{k['wire']!r}: {k['name']}" for k in o["kwargs"]) + "}"
            query = data if o["query"] else "None"
            body = data if o["body"] else "None"
            scopes = o["op"].get("x-nexional-scopes")
            doc = [o["op"].get("summary", "")]
            if scopes:
                doc.append("Scopes: " + ", ".join(f"``{s}``" for s in scopes) + ".")
            if o["idem"]:
                doc.append("Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.")
            if o["page"]:
                doc.append(
                    "Devuelve la primera página; itera el resultado para recorrer todas."
                    if not asynchronous
                    else "Con ``await`` devuelve la primera página; con ``async for`` recorre todas."
                )
            doc.append(f"``{o['method']} {o['path']}``")
            documented = [k for k in o["kwargs"] if k["doc"]]
            if documented:
                doc.append("Args:\n" + "\n".join(f"    {k['name']}: {k['doc'].splitlines()[0]}" for k in documented))
            call_kw = f"query={query}, body={body}, idempotent={o['idem']}, idempotency_key={'idempotency_key' if o['idem'] else 'None'}, options=request_options"
            if o["page"]:
                spec = f"PageSpec({o['page']['items']!r}, {o['page']['next']!r}, {o['page']['param']!r})"
                ret = f"AsyncPageRequest[{o['page']['item']}, {o['resp']}]" if asynchronous else f"SyncPage[{o['page']['item']}, {o['resp']}]"
                out.append(f"    def {o['py']}({sig}) -> {ret}:\n")
                out.append(docstring("\n\n".join(doc), "        "))
                fn = "page_async" if asynchronous else "page"
                out.append(f"        return self._api.{fn}({o['method']!r}, {path_expr}, {o['resp']}, {spec}, {call_kw})\n\n")
            else:
                prefix = "async " if asynchronous else ""
                aw = "await " if asynchronous else ""
                cast_to = o["resp"] if o["resp"] != "None" else "type(None)"
                out.append(f"    {prefix}def {o['py']}({sig}) -> {o['resp']}:\n")
                out.append(docstring("\n\n".join(doc), "        "))
                out.append(f"        return {aw}self._api.request({o['method']!r}, {path_expr}, {cast_to}, {call_kw})\n\n")
    return "".join(out).rstrip() + "\n"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    ops = collect_ops()
    hooks, events = generate_webhooks()
    files = {
        "models.py": generate_models(),
        "webhooks.py": hooks,
        "client.py": generate_client(ops),
        "meta.py": HEADER + f"API_VERSION = {SPEC['info']['version']!r}\nDEFAULT_BASE_URL = {SPEC['servers'][0]['url']!r}\n",
        "__init__.py": HEADER,
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print(f"Generadas {len(ops)} operaciones, {len(SCHEMAS)} modelos y {len(SPEC.get('webhooks', {}))} eventos.")


if __name__ == "__main__":
    main()
