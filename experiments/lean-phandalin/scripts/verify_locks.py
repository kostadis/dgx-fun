#!/usr/bin/env python3
"""Verify that frozen schema, rules, and approved past chapter ledgers were not modified.

This enforces the boundary that Lean alone cannot enforce: an LLM proposing a new
chapter (e.g. Ch021.lean) may NOT edit Schema.lean, Rules.lean, or already-approved
chapter files to make `lake build` pass.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK_FILE = ROOT / "locks.json"

FROZEN_FILES = [
    "Phandalin/Schema.lean",
    "Phandalin/Rules.lean",
    "Phandalin/Chapters/Ch016.lean",
    "Phandalin/Chapters/Ch017_018.lean",
    "Phandalin/Chapters/Ch019.lean",
    "Phandalin/Chapters/Ch020.lean",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_locks() -> int:
    locks = {rel: sha256_file(ROOT / rel) for rel in FROZEN_FILES}
    LOCK_FILE.write_text(json.dumps(locks, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {len(locks)} SHA-256 locks to {LOCK_FILE.name}")
    return 0


def check_locks() -> int:
    if not LOCK_FILE.exists():
        print(f"ERROR: {LOCK_FILE} missing; run with --init first", file=sys.stderr)
        return 2
    expected: dict[str, str] = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    failures: list[str] = []
    for rel, want in expected.items():
        path = ROOT / rel
        if not path.exists():
            failures.append(f"MISSING: {rel}")
            continue
        got = sha256_file(path)
        if got != want:
            failures.append(f"TAMPERED: {rel}\n  expected {want}\n  got      {got}")
    if failures:
        print("LOCK CHECK FAILED — frozen schema/rules/history modified:", file=sys.stderr)
        for f in failures:
            print(f"  {f}", file=sys.stderr)
        return 1
    print(f"OK: all {len(expected)} frozen files match locks.json")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init", action="store_true", help="Write/refresh locks.json from current files")
    args = parser.parse_args()
    return write_locks() if args.init else check_locks()


if __name__ == "__main__":
    raise SystemExit(main())
