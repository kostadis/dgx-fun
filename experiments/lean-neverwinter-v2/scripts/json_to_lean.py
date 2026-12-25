#!/usr/bin/env python3
"""Deterministic JSON-to-Lean transpiler for NeverwinterV2 chapter/case event ledgers.

Eliminates raw Lean syntax errors (like Ch058's missing comma) by having the LLM emit
strict closed-enum JSON, validating every constructor against Schema.lean, and emitting
guaranteed-syntactically-valid Lean 4 modules.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "NeverwinterV2/Schema.lean"


def parse_inductive_constructors(schema_text: str, type_name: str) -> set[str]:
    m = re.search(rf"inductive\s+{type_name}\b(.*?)\bderiving\b", schema_text, flags=re.DOTALL)
    if not m:
        raise ValueError(f"Could not find inductive {type_name} in {SCHEMA_PATH}")
    body = re.sub(r"--[^\n]*", "", m.group(1))
    ctors: set[str] = set()
    for part in body.split("|"):
        tok = part.strip().split()
        if tok:
            ctors.add(tok[0])
    return ctors


def load_schema_enums() -> dict[str, set[str]]:
    text = SCHEMA_PATH.read_text(encoding="utf-8")
    return {
        "Actor": parse_inductive_constructors(text, "Actor"),
        "Loc": parse_inductive_constructors(text, "Loc"),
        "Item": parse_inductive_constructors(text, "Item"),
        "Secret": parse_inductive_constructors(text, "Secret"),
    }


EVENT_SPECS: dict[str, list[tuple[str, str]]] = {
    "travel": [("who", "Actor"), ("dest", "Loc")],
    "capture": [("captor", "Actor"), ("target", "Actor")],
    "free": [("rescuer", "Actor"), ("target", "Actor")],
    "shelter": [("protector", "Actor"), ("guest", "Actor")],
    "kill": [("killer", "Actor"), ("target", "Actor")],
    "takeItem": [("who", "Actor"), ("item", "Item")],
    "transferItem": [("from_", "Actor"), ("to_", "Actor"), ("item", "Item")],
    "reveal": [("speaker", "Actor"), ("listener", "Actor"), ("secret", "Secret")],
    "speakWithDead": [("caster", "Actor"), ("corpse", "Actor"), ("secret", "Secret")],
    "discoverAtLoc": [("who", "Actor"), ("secret", "Secret")],
}


def validate_and_transpile(events: list[dict], def_name: str = "caseEvents") -> tuple[str | None, list[str]]:
    enums = load_schema_enums()
    errors: list[str] = []
    lean_items: list[str] = []

    if not isinstance(events, list):
        return None, ["Root JSON value must be a list of event objects"]

    for idx, ev in enumerate(events, start=1):
        if not isinstance(ev, dict):
            errors.append(f"Event #{idx}: expected object, got {type(ev).__name__}")
            continue
        kind = ev.get("kind")
        if kind not in EVENT_SPECS:
            errors.append(f"Event #{idx}: unknown event kind {kind!r}")
            continue
        chapter = ev.get("chapter", 58)
        scene = str(ev.get("scene", f"case.{idx:02d}")).replace("\\", "\\\\").replace('"', '\\"')
        args_lean: list[str] = []
        ok = True
        for field, enum_name in EVENT_SPECS[kind]:
            # Allow 'from' as alias for 'from_' and 'to' as alias for 'to_' in JSON
            val = ev.get(field)
            if val is None and field.endswith("_"):
                val = ev.get(field[:-1])
            if not isinstance(val, str) or val not in enums[enum_name]:
                errors.append(f"Event #{idx} ({kind}): invalid {field}={val!r} for {enum_name}")
                ok = False
            else:
                args_lean.append(f".{val}")
        if ok:
            lean_items.append(
                f'  {{ chapter := {int(chapter)}, scene := "{scene}", event := .{kind} {" ".join(args_lean)} }}'
            )

    if errors:
        return None, errors

    body = "[\n" + ",\n".join(lean_items) + "\n]" if lean_items else "[]"
    lean_code = (
        "import NeverwinterV2.Schema\n\n"
        "namespace NeverwinterV2\n\n"
        f"def {def_name} : List CitedEvent := {body}\n\n"
        "end NeverwinterV2\n"
    )
    return lean_code, []


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: json_to_lean.py <input.json> [def_name]", file=sys.stderr)
        return 2
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    def_name = sys.argv[2] if len(sys.argv) > 2 else "caseEvents"
    code, errs = validate_and_transpile(data, def_name=def_name)
    if errs:
        for e in errs:
            print(f"SCHEMA ERROR: {e}", file=sys.stderr)
        return 1
    print(code)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
