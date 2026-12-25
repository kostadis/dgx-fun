#!/usr/bin/env python3
"""Verify SHA-256 locks for frozen Schema.lean, Rules.lean, and approved chapter ledgers."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK_FILE = ROOT / "locks.json"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_locks() -> dict[str, str]:
    if not LOCK_FILE.exists():
        return {}
    return json.loads(LOCK_FILE.read_text(encoding="utf-8"))


def save_locks(locks: dict[str, str]) -> None:
    LOCK_FILE.write_text(json.dumps(locks, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def lock_file(rel: str) -> int:
    locks = load_locks()
    path = ROOT / rel
    if not path.exists():
        print(f"ERROR: cannot lock missing file {rel}", file=sys.stderr)
        return 2
    locks[rel] = sha256_file(path)
    save_locks(locks)
    print(f"Locked {rel} ({locks[rel][:12]}...)")
    return 0


def check_locks() -> int:
    locks = load_locks()
    if not locks:
        print("ERROR: locks.json is empty or missing", file=sys.stderr)
        return 2
    failures: list[str] = []
    for rel, want in locks.items():
        path = ROOT / rel
        if not path.exists():
            failures.append(f"MISSING: {rel}")
            continue
        got = sha256_file(path)
        if got != want:
            failures.append(f"TAMPERED: {rel}\n  expected {want}\n  got      {got}")
    if failures:
        print("LOCK CHECK FAILED:", file=sys.stderr)
        for f in failures:
            print(f"  {f}", file=sys.stderr)
        return 1
    print(f"OK: all {len(locks)} frozen files match locks.json")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lock", action="append", default=[], help="Add/update SHA-256 lock for relative path")
    args = parser.parse_args()
    if args.lock:
        for rel in args.lock:
            rc = lock_file(rel)
            if rc != 0:
                return rc
        return 0
    return check_locks()


if __name__ == "__main__":
    raise SystemExit(main())
