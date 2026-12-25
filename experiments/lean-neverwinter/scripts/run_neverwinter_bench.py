#!/usr/bin/env python3
"""Sequential 10-chapter Lean 4 benchmark on Phandalin's Neverwinter arc (Ch 50–59) with Claude Opus 4.6.

For each chapter N in 50..59:
  1. Compute exact kernel-verified WorldState after Ch 50..(N-1) via Lean.
  2. Feed frozen Schema.lean, Rules.lean, verified WorldState, and Chapter N summary to Opus 4.6.
  3. Extract Neverwinter/Chapters/Ch05N.lean, run verify_locks.py + `lake build` (theorem by decide).
  4. On failure, feed the exact Lean compiler error or Violation back to Opus 4.6 for 1 repair attempt
     (without unlocking Schema.lean, Rules.lean, or any past chapter).
  5. Lock Ch05N.lean and advance to Chapter N+1.
"""

from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_BIN = Path.home() / ".local/bin/claude"
SUMMARIES_DIR = Path.home() / "phandalin/Phandalin/docs/summaries"
CHAPTERS_DIR = ROOT / "Neverwinter/Chapters"
RESULTS_DIR = ROOT / "results"
MODEL = "claude-opus-4-6"


def lean_env() -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = f"{Path.home() / '.elan/bin'}:{env.get('PATH', '')}"
    return env


def call_opus(prompt: str) -> str:
    cmd = [
        str(CLAUDE_BIN),
        "-p",
        "--model",
        MODEL,
        "--tools",
        "",
        "--strict-mcp-config",
        "--max-turns",
        "1",
        "--output-format",
        "text",
    ]
    proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"claude failed ({proc.returncode}): stdout={proc.stdout!r} stderr={proc.stderr!r}")
    return proc.stdout.strip()


def extract_lean_block(text: str) -> str | None:
    blocks = re.findall(r"```lean\s*\n(.*?)```", text, flags=re.DOTALL)
    if not blocks:
        return None
    # Prefer the block that defines `ch05`
    for b in blocks:
        if re.search(r"\bdef\s+ch0\d+\b", b):
            return b.strip() + "\n"
    return blocks[0].strip() + "\n"


def count_events(lean_code: str) -> int:
    return len(re.findall(r"event\s*:=", lean_code)) + len(re.findall(r"⟨\s*\d+\s*,", lean_code))


def write_history_module(completed_chapters: list[int], candidate_chapter: int | None = None) -> None:
    chs = list(completed_chapters)
    if candidate_chapter is not None and candidate_chapter not in chs:
        chs.append(candidate_chapter)
    imports = ["import Neverwinter.Rules"] + [f"import Neverwinter.Chapters.Ch{c:03d}" for c in chs]
    concat = " ++ ".join(f"ch{c:03d}" for c in chs) if chs else "[]"
    content = (
        "\n".join(imports)
        + "\n\nnamespace Neverwinter\n\n"
        + f"def allEvents : List CitedEvent := {concat}\n\n"
        + "def currentResult : Except Violation WorldState :=\n"
        + "  runHistory initialWorld allEvents\n\n"
        + "set_option maxRecDepth 20000 in\n"
        + "theorem history_consistent : currentResult.isOk = true := by\n"
        + "  decide\n\n"
        + "end Neverwinter\n"
    )
    (ROOT / "Neverwinter/History.lean").write_text(content, encoding="utf-8")


def get_verified_state_text(completed_chapters: list[int]) -> str:
    write_history_module(completed_chapters)
    diag = ROOT / "Neverwinter/StateDump.lean"
    try:
        diag.write_text(
            "import Neverwinter.History\n"
            "#eval match Neverwinter.currentResult with\n"
            "  | .ok st => Neverwinter.formatState st\n"
            "  | .error v => \"ERROR: \" ++ reprStr v\n",
            encoding="utf-8",
        )
        subprocess.run(["lake", "build", "Neverwinter.History"], cwd=ROOT, env=lean_env(), capture_output=True, check=True)
        proc = subprocess.run(["lake", "env", "lean", str(diag)], cwd=ROOT, env=lean_env(), capture_output=True, text=True, check=True)
        # Lean #eval wraps string in quotes with escaped \n
        raw = proc.stdout.strip()
        try:
            return json.loads(raw)
        except Exception:
            return raw
    finally:
        diag.unlink(missing_ok=True)


def verify_chapter_build(completed_chapters: list[int], ch: int) -> dict:
    write_history_module(completed_chapters, candidate_chapter=ch)
    lock_proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts/verify_locks.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    t0 = time.monotonic()
    build_proc = subprocess.run(
        ["lake", "build", "Neverwinter.History"],
        cwd=ROOT,
        env=lean_env(),
        capture_output=True,
        text=True,
    )
    build_ms = int((time.monotonic() - t0) * 1000)

    diag_text = ""
    failure_kind = None
    if build_proc.returncode != 0:
        combined = (build_proc.stdout + "\n" + build_proc.stderr)
        if "Tactic `decide` proved that the proposition" in combined:
            failure_kind = "invariant_violation"
            diag = ROOT / "Neverwinter/DiagEval.lean"
            try:
                diag.write_text(
                    "import Neverwinter.History\n"
                    "#eval match Neverwinter.currentResult with\n"
                    "  | .ok _ => \"ok\"\n"
                    "  | .error v => reprStr v\n",
                    encoding="utf-8",
                )
                dp = subprocess.run(["lake", "env", "lean", str(diag)], cwd=ROOT, env=lean_env(), capture_output=True, text=True)
                diag_text = (dp.stdout + "\n" + dp.stderr).strip()
            finally:
                diag.unlink(missing_ok=True)
        else:
            failure_kind = "lean_type_or_syntax_error"
            # Extract concise error lines
            err_lines = [ln for ln in combined.splitlines() if "error:" in ln or "unknown" in ln or "expected" in ln]
            diag_text = "\n".join(err_lines[:12]) if err_lines else combined[-1200:]

    return {
        "locks_ok": lock_proc.returncode == 0,
        "lake_build_ok": build_proc.returncode == 0,
        "build_ms": build_ms,
        "failure_kind": failure_kind,
        "diag": diag_text,
        "stdout_tail": build_proc.stdout.strip()[-1000:],
        "stderr_tail": build_proc.stderr.strip()[-600:],
    }


def find_chapter_summary(ch: int) -> Path:
    matches = sorted(glob.glob(str(SUMMARIES_DIR / f"{ch:03d}-*.md")))
    if not matches:
        raise FileNotFoundError(f"No summary file for chapter {ch:03d}")
    return Path(matches[0])


def main() -> int:
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Lock Schema.lean and Rules.lean before anything runs
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/verify_locks.py"),
         "--lock", "Neverwinter/Schema.lean",
         "--lock", "Neverwinter/Rules.lean"],
        cwd=ROOT,
        check=True,
    )

    schema = (ROOT / "Neverwinter/Schema.lean").read_text(encoding="utf-8")
    rules = (ROOT / "Neverwinter/Rules.lean").read_text(encoding="utf-8")

    # Initial build of base library
    subprocess.run(["lake", "build", "Neverwinter.Schema", "Neverwinter.Rules"], cwd=ROOT, env=lean_env(), check=True)

    chapters = list(range(50, 60))
    reuse_cached = "--resume" in sys.argv
    completed: list[int] = []
    scoreboard: list[dict] = []

    for ch in chapters:
        summary_path = find_chapter_summary(ch)
        summary_text = summary_path.read_text(encoding="utf-8")
        # Keep prose + scenes + entity headings cleanly within context (full file is ~35-60KB, well within Opus 4.6)
        state_text = get_verified_state_text(completed)
        ch_file = CHAPTERS_DIR / f"Ch{ch:03d}.lean"
        cached_a1 = RESULTS_DIR / f"ch{ch:03d}_attempt1.md"

        print(f"\n=== Chapter {ch:03d} ({summary_path.name}, {len(summary_text)} bytes) ===", flush=True)

        if reuse_cached and cached_a1.exists():
            resp1 = cached_a1.read_text(encoding="utf-8").strip()
            llm1_s = 0.0
            print(f"  [reusing cached Attempt 1 from {cached_a1.name}]", flush=True)
        else:
            prompt1 = f"""You are extracting formal state-transition events for Chapter {ch} of the Phandalin Neverwinter arc in Lean 4.

HARD CONSTRAINTS:
- `Neverwinter/Schema.lean` and `Neverwinter/Rules.lean` are FROZEN and hash-locked.
- You may ONLY use the exact constructors defined in `Neverwinter/Schema.lean` (`Actor`, `Loc`, `Item`, `Secret`, `Event`).
- Do NOT invent new constructors, actors, locations, items, or secrets.
- Check the CURRENT VERIFIED WORLD STATE below carefully:
  - `reveal`, `transferItem`, `capture`, `free`, `shelter`, `kill`, `speakWithDead` all require both actors to be at the SAME `Loc` (emit `.travel` first if an actor moved!).
  - `reveal` requires the speaker to already know the `Secret` (use `.witnessSecret` first if an actor discovers a secret directly by observation/investigation, rather than being told by someone else).
  - `speakWithDead` requires the target to be `.dead` and co-located.
  - `transferItem` requires the sender to currently hold the `Item`; `takeItem` requires the item to currently have `holder = none`.
- Emit a complete `Neverwinter/Chapters/Ch{ch:03d}.lean` file inside a ```lean ... ``` block:
  - `import Neverwinter.Schema`
  - `namespace Neverwinter`
  - `def ch{ch:03d} : List CitedEvent := [...]`
  - `end Neverwinter`
- After the Lean block, briefly list any major Chapter {ch} facts that could NOT be expressed in the frozen schema.

## Frozen Schema.lean
```lean
{schema}
```

## Frozen Rules.lean (transition rules)
```lean
{rules.split('-- Baseline world state')[0]}
```

## Current Kernel-Verified WorldState entering Chapter {ch}
```text
{state_text}
```

## Chapter {ch} Summary ({summary_path.name})
{summary_text}
"""
            t0 = time.monotonic()
            resp1 = call_opus(prompt1)
            llm1_s = round(time.monotonic() - t0, 1)
            cached_a1.write_text(resp1 + "\n", encoding="utf-8")
        code1 = extract_lean_block(resp1)
        if not code1:
            code1 = f"import Neverwinter.Schema\nnamespace Neverwinter\ndef ch{ch:03d} : List CitedEvent := []\nend Neverwinter\n"
        ch_file.write_text(code1, encoding="utf-8")
        ev1 = count_events(code1)
        res1 = verify_chapter_build(completed, ch)
        print(f"  Attempt 1 ({llm1_s}s): events={ev1}, build_ok={res1['lake_build_ok']} ({res1['build_ms']}ms), kind={res1['failure_kind']}", flush=True)
        if res1["diag"]:
            print(f"    diag: {res1['diag'][:240]}", flush=True)

        rec: dict = {
            "chapter": ch,
            "file": summary_path.name,
            "summary_bytes": len(summary_text),
            "attempt1": {
                "llm_s": llm1_s,
                "events": ev1,
                "locks_ok": res1["locks_ok"],
                "build_ok": res1["lake_build_ok"],
                "build_ms": res1["build_ms"],
                "failure_kind": res1["failure_kind"],
                "diag": res1["diag"],
            },
            "attempt2": None,
            "final_status": "pass_attempt1" if res1["lake_build_ok"] else "pending_attempt2",
            "final_events": ev1,
        }

        if not res1["lake_build_ok"]:
            prompt2 = f"""Your `Neverwinter/Chapters/Ch{ch:03d}.lean` failed `lake build` against the frozen Neverwinter schema, rules, and past chapters!

Here is what you emitted on Attempt 1:
```lean
{code1}
```

Here is the exact Lean compiler / kernel diagnostic:
```text
Failure kind: {res1['failure_kind']}
{res1['diag']}

Build output:
{res1['stdout_tail']}
```

Here is the exact Kernel-Verified WorldState entering Chapter {ch}:
```text
{state_text}
```

Fix `Neverwinter/Chapters/Ch{ch:03d}.lean` so that `lake build` passes WITHOUT modifying `Schema.lean`, `Rules.lean`, or any past chapter.
- If a character moved before an interaction, emit the missing `.travel`.
- If a character discovered a secret directly, emit `.witnessSecret` rather than `.reveal` from someone who doesn't know it.
- Do NOT silently drop valid events just to make the build pass; explain every change you made in 2-3 bullets after the ```lean ... ``` block.
"""
            t1 = time.monotonic()
            resp2 = call_opus(prompt2)
            llm2_s = round(time.monotonic() - t1, 1)
            (RESULTS_DIR / f"ch{ch:03d}_attempt2.md").write_text(resp2 + "\n", encoding="utf-8")
            code2 = extract_lean_block(resp2)
            if code2:
                ch_file.write_text(code2, encoding="utf-8")
                ev2 = count_events(code2)
                res2 = verify_chapter_build(completed, ch)
            else:
                ev2 = 0
                res2 = {"locks_ok": True, "lake_build_ok": False, "build_ms": 0, "failure_kind": "no_lean_block", "diag": "No lean block emitted"}
            print(f"  Attempt 2 ({llm2_s}s): events={ev2}, build_ok={res2['lake_build_ok']} ({res2['build_ms']}ms), kind={res2['failure_kind']}", flush=True)
            if res2["diag"]:
                print(f"    diag: {res2['diag'][:240]}", flush=True)
            rec["attempt2"] = {
                "llm_s": llm2_s,
                "events": ev2,
                "locks_ok": res2["locks_ok"],
                "build_ok": res2["lake_build_ok"],
                "build_ms": res2["build_ms"],
                "failure_kind": res2["failure_kind"],
                "diag": res2["diag"],
                "event_delta": ev2 - ev1,
            }
            if res2["lake_build_ok"]:
                rec["final_status"] = "pass_attempt2"
                rec["final_events"] = ev2
            else:
                rec["final_status"] = "failed_after_2_attempts"
                rec["final_events"] = 0
                # Fall back to empty stub so subsequent chapters can still be tested
                ch_file.write_text(
                    f"import Neverwinter.Schema\nnamespace Neverwinter\n-- Fallback stub after 2 failed attempts\ndef ch{ch:03d} : List CitedEvent := []\nend Neverwinter\n",
                    encoding="utf-8",
                )
                verify_chapter_build(completed, ch)

        # Lock this chapter and advance
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/verify_locks.py"), "--lock", f"Neverwinter/Chapters/Ch{ch:03d}.lean"],
            cwd=ROOT,
            check=True,
            capture_output=True,
        )
        completed.append(ch)
        scoreboard.append(rec)
        (RESULTS_DIR / "scoreboard.json").write_text(json.dumps(scoreboard, indent=2) + "\n", encoding="utf-8")

    # Final verification & summary report
    final_state = get_verified_state_text(completed)
    (RESULTS_DIR / "final_state.txt").write_text(final_state + "\n", encoding="utf-8")

    pass1 = sum(1 for r in scoreboard if r["final_status"] == "pass_attempt1")
    pass2 = sum(1 for r in scoreboard if r["final_status"] == "pass_attempt2")
    fail = sum(1 for r in scoreboard if r["final_status"] == "failed_after_2_attempts")
    total_events = sum(r["final_events"] for r in scoreboard)
    lines = [
        f"# Neverwinter Ch 50–59 Lean 4 Benchmark ({MODEL})",
        "",
        f"- **Chapters**: 10 (`Ch050`–`Ch059`, {sum(r['summary_bytes'] for r in scoreboard):,} bytes total)",
        f"- **Passed Attempt 1**: {pass1}/10",
        f"- **Passed Attempt 2 (after Lean error feedback)**: {pass2}/10",
        f"- **Failed after 2 attempts**: {fail}/10",
        f"- **Total kernel-verified cited events**: {total_events}",
        "",
        "| Ch | Attempt 1 | Events | Build (ms) | Attempt 2 | Final | First Failure Diagnostic |",
        "|---:|:---|---:|---:|:---|:---|:---|",
    ]
    for r in scoreboard:
        a1 = r["attempt1"]
        a2 = r["attempt2"]
        a1_s = "PASS" if a1["build_ok"] else f"FAIL ({a1['failure_kind']})"
        a2_s = "—" if a2 is None else ("PASS" if a2["build_ok"] else f"FAIL ({a2['failure_kind']})")
        diag = (a1["diag"] or "").replace("\n", " ")[:90]
        lines.append(
            f"| {r['chapter']:03d} | {a1_s} | {r['final_events']} | {a1['build_ms']} | {a2_s} | {r['final_status']} | `{diag}` |"
        )
    (RESULTS_DIR / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n=== BENCHMARK COMPLETE ===", flush=True)
    print(f"Pass Attempt 1: {pass1}/10 | Pass Attempt 2: {pass2}/10 | Failed: {fail}/10 | Total events: {total_events}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
