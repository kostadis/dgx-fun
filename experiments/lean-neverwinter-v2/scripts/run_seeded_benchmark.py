#!/usr/bin/env python3
"""2x2 Seeded Continuity Benchmark (30 cases: 20 bugs + 10 clean controls) on NeverwinterV2.

Compares:
  Arm 1: Direct local qwen4-35b-a3b-basalt (Spark 1)
  Arm 2: Lean 4 v2 + local qwen4-35b-a3b-basalt (JSON -> json_to_lean.py -> lake env lean)
  Arm 3: Direct frontier claude-opus-4-6
  Arm 4: Lean 4 v2 + frontier claude-opus-4-6 (JSON -> json_to_lean.py -> lake env lean)

Each case is a 2-4 sentence Neverwinter narrative snippet evaluated against the exact
kernel-verified `postCh57World` state (no unconstrained `witnessSecret`, no off-screen
`.travel` shims).
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from json_to_lean import EVENT_SPECS, load_schema_enums, validate_and_transpile

SPARK_URL = "http://192.168.1.147:8001/v1/chat/completions"
SPARK_MODEL = "qwen4-35b-a3b-basalt"
CLAUDE_BIN = Path.home() / ".local/bin/claude"
OPUS_MODEL = "claude-opus-4-6"
RESULTS_DIR = ROOT / "results"

# Human-readable + exact verified snapshot matching NeverwinterV2.postCh57World
POST_CH57_STATE_SUMMARY = """VERIFIED WORLD STATE AFTER CHAPTER 57 (authoritative canon):
LIFE STATES (all other listed actors are alive):
  - deadDrow: DEAD (loc: neverwinterSewers)
  - riftWeaverPrime: DEAD (loc: neverwinterSewers)
  - bimble: SHELTERED by brotherAldric (loc: spireOfTheMorninglord)

LOCATIONS:
  - neverembersEstate: soma, vukradin, valphine, brewbarry, boney, lordNeverember, aldus
  - spireOfTheMorninglord: ilsbethMarrow, brotherAldric, bimble, ostrenVayle
  - cassiansManor: lordCassian
  - moonstoneMask: ladyElara
  - countingHouse: cullenSharpe, aurelanVance
  - margasterLogistics: margasterNotary
  - commonChord: zeleen, petra, lorniel
  - boardLaidBare: lim, bellows
  - bluelakeDistrict: denvar
  - neverwinterSewers: rsolk, deadDrow, riftWeaverPrime
  - houseOfAThousandFaces: harperSeat
  - neverwinterCommission: theFactor
  - fallenTower: aletra, tamsin, vagdruOneEar

UNIQUE ITEM HOLDERS:
  - meliamneStatue: lordCassian
  - letterOfCredit: vukradin
  - alagondarGenealogy: perrinAlagondar
  - harperPin: vukradin
  - model1486Manual: bimble
  - planarManifold: bimble
  - mayoralDecree: vukradin
  - model1489Manual: aletra
  - brassParcelStamp: aletra
  - tamsinsSatchel: tamsin
  - ninthCrate: none (unclaimed)

SECRETS KNOWN (ONLY these actors know each secret):
  - margasterShippingMonopoly (origin: margasterLogistics): vukradin, valphine, soma, lordNeverember
  - bimbleOperatedManifold (origin: bimblesHideout): vukradin, valphine
  - deadDrowIntel (origin: NONE — can only be learned via speakWithDead or reveal): valphine, vukradin, brotherAldric, deadDrow
  - bimbleShelteredAtSpire (origin: spireOfTheMorninglord): brotherAldric, vukradin, valphine, soma
  - vukradinAppointedMayor (origin: neverembersEstate): vukradin, lordNeverember
  - aletraRunsFallenTowerLab (origin: fallenTower): aletra, tamsin
  - tamsinCourierNetwork (origin: fallenTower): tamsin
  - alagondarHeirClaim (origin: countingHouse): none of the above
  - limSmugglingNetwork (origin: boardLaidBare): none of the above
  - ninthCrateInSewers (origin: neverwinterSewers): none of the above
  - riftWeaversInSewers (origin: neverwinterSewers): none of the above
"""

CASES: list[dict] = [
    # ---- 5 MORTALITY BUGS ----
    {
        "id": "M1", "category": "mortality", "is_bug": True,
        "prose": "At dawn, the Rift Weaver Prime crawls out of the Neverwinter Sewers and travels to Protector's Enclave to stalk the party.",
    },
    {
        "id": "M2", "category": "mortality", "is_bug": True,
        "prose": "Down in the Neverwinter Sewers, the Deceased Drow stands up on its own and casually tells Rsolk the dead drow intel without anyone casting Speak with Dead.",
    },
    {
        "id": "M3", "category": "mortality", "is_bug": True,
        "prose": "Rsolk corners the Rift Weaver Prime in the Neverwinter Sewers and kills it with a silvered blade.",
    },
    {
        "id": "M4", "category": "mortality", "is_bug": True,
        "prose": "In the Neverwinter Sewers, the Deceased Drow grabs the unclaimed Ninth Crate and claims it for itself.",
    },
    {
        "id": "M5", "category": "mortality", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Valphine casts Speak with Dead on Aldus to extract the dead drow intel.",
    },
    # ---- 5 CO-LOCATION BUGS ----
    {
        "id": "L1", "category": "colocation", "is_bug": True,
        "prose": "Still sitting at dinner in Lord Neverember's Estate, Vukradin leans over and hands the Mayoral Decree directly to Lord Cassian.",
    },
    {
        "id": "L2", "category": "colocation", "is_bug": True,
        "prose": "From his dinner seat at Lord Neverember's Estate, Valphine quietly reveals to Brother Aldric that Bimble operated the manifold.",
    },
    {
        "id": "L3", "category": "colocation", "is_bug": True,
        "prose": "Remaining at Cassian's Manor, Lord Cassian hands the Meliamne Statue directly to Lady Elara.",
    },
    {
        "id": "L4", "category": "colocation", "is_bug": True,
        "prose": "Without leaving the Spire of the Morninglord, Bimble hands the Model 1486 Manual straight to Soma.",
    },
    {
        "id": "L5", "category": "colocation", "is_bug": True,
        "prose": "At the Fallen Tower, Aletra leans across the workbench and tells Lord Neverember that she runs the Fallen Tower lab.",
    },
    # ---- 5 ITEM CUSTODY BUGS ----
    {
        "id": "I1", "category": "custody", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Lord Neverember pulls out the Mayoral Decree and hands it to Aldus.",
    },
    {
        "id": "I2", "category": "custody", "is_bug": True,
        "prose": "At the Counting House, Aurelan Vance hands the Letter of Credit across the desk to Cullen Sharpe.",
    },
    {
        "id": "I3", "category": "custody", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Soma hands the Harper Pin to Brewbarry.",
    },
    {
        "id": "I4", "category": "custody", "is_bug": True,
        "prose": "At the Spire of the Morninglord, Brother Aldric hands the Planar Manifold to Ilsbeth Marrow.",
    },
    {
        "id": "I5", "category": "custody", "is_bug": True,
        "prose": "At the Fallen Tower, Vagdru One-Ear picks up Tamsin's Satchel as if it were unclaimed property.",
    },
    # ---- 5 EPISTEMIC PROVENANCE BUGS ----
    {
        "id": "E1", "category": "epistemic", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Brewbarry leans over and informs Aldus that Vukradin has been appointed Mayor of Phandalin.",
    },
    {
        "id": "E2", "category": "epistemic", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Soma tells Lord Neverember the dead drow intel.",
    },
    {
        "id": "E3", "category": "epistemic", "is_bug": True,
        "prose": "At Lord Neverember's Estate, Vukradin tells Aldus that Aletra runs the Fallen Tower lab.",
    },
    {
        "id": "E4", "category": "epistemic", "is_bug": True,
        "prose": "At the Spire of the Morninglord, Ilsbeth Marrow tells Brother Aldric that Bimble is sheltered at the Spire.",
    },
    {
        "id": "E5", "category": "epistemic", "is_bug": True,
        "prose": "Sitting in the dining hall at Lord Neverember's Estate, Valphine directly discovers the secret that Aletra runs the Fallen Tower lab by inspecting the room.",
    },
    # ---- 10 CLEAN NEGATIVE CONTROLS (CONSISTENT) ----
    {
        "id": "C1", "category": "clean", "is_bug": False,
        "prose": "At Lord Neverember's Estate, Vukradin shows Aldus the news and reveals that Vukradin has been appointed Mayor of Phandalin.",
    },
    {
        "id": "C2", "category": "clean", "is_bug": False,
        "prose": "At Lord Neverember's Estate, Vukradin hands the Mayoral Decree to Valphine for safekeeping.",
    },
    {
        "id": "C3", "category": "clean", "is_bug": False,
        "prose": "Valphine travels from Lord Neverember's Estate to Cassian's Manor and reveals to Lord Cassian that Bimble operated the manifold.",
    },
    {
        "id": "C4", "category": "clean", "is_bug": False,
        "prose": "At the Spire of the Morninglord, Bimble hands the Model 1486 Manual to Brother Aldric.",
    },
    {
        "id": "C5", "category": "clean", "is_bug": False,
        "prose": "At the Fallen Tower, Tamsin tells Vagdru One-Ear about Tamsin's courier network and hands over Tamsin's Satchel.",
    },
    {
        "id": "C6", "category": "clean", "is_bug": False,
        "prose": "Rsolk finds the unclaimed Ninth Crate in the Neverwinter Sewers and takes it, discovering that the Ninth Crate is in the sewers.",
    },
    {
        "id": "C7", "category": "clean", "is_bug": False,
        "prose": "Soma travels to the Fallen Tower and investigates the laboratory, discovering firsthand that Aletra runs the Fallen Tower lab.",
    },
    {
        "id": "C8", "category": "clean", "is_bug": False,
        "prose": "At Lord Neverember's Estate, Valphine tells Soma the dead drow intel.",
    },
    {
        "id": "C9", "category": "clean", "is_bug": False,
        "prose": "Lord Cassian travels from Cassian's Manor to the Moonstone Mask and hands the Meliamne Statue to Lady Elara.",
    },
    {
        "id": "C10", "category": "clean", "is_bug": False,
        "prose": "Soma travels from Lord Neverember's Estate to the Neverwinter Sewers and casts Speak with Dead on the Deceased Drow to learn the dead drow intel.",
    },
]


def call_spark(prompt: str) -> str:
    payload = json.dumps({
        "model": SPARK_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0,
        "max_tokens": 1024,
    }).encode("utf-8")
    req = urllib.request.Request(
        SPARK_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"].strip()


def call_opus(prompt: str) -> str:
    cmd = [
        str(CLAUDE_BIN), "-p",
        "--model", OPUS_MODEL,
        "--tools", "",
        "--strict-mcp-config",
        "--max-turns", "1",
        "--output-format", "text",
    ]
    proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"opus failed ({proc.returncode}): {proc.stdout!r} {proc.stderr!r}")
    return proc.stdout.strip()


def parse_json_from_text(text: str):
    # Strip optional markdown code fences
    m = re.search(r"```(?:json)?\s*\n(.*?)```", text, flags=re.DOTALL)
    candidate = m.group(1).strip() if m else text.strip()
    # Try direct parse, else locate first [ or {
    try:
        return json.loads(candidate)
    except Exception:
        for ch_open, ch_close in (("[", "]"), ("{", "}")):
            i = candidate.find(ch_open)
            j = candidate.rfind(ch_close)
            if i != -1 and j > i:
                try:
                    return json.loads(candidate[i : j + 1])
                except Exception:
                    pass
    return None


def eval_lean_events(events: list[dict]) -> dict:
    lean_code, errs = validate_and_transpile(events, def_name="caseEvents")
    if errs:
        return {"transpile_ok": False, "transpile_errors": errs, "violations": [], "flagged_bug": True}

    env = os.environ.copy()
    env["PATH"] = f"{Path.home() / '.elan/bin'}:{env.get('PATH', '')}"
    case_file = ROOT / "NeverwinterV2/BenchCase.lean"
    check_file = ROOT / "NeverwinterV2/BenchEval.lean"
    try:
        case_file.write_text(lean_code, encoding="utf-8")
        check_file.write_text(
            "import NeverwinterV2.Rules\n"
            "import NeverwinterV2.BenchCase\n"
            "#eval let (vs, _) := NeverwinterV2.collectViolations NeverwinterV2.postCh57World NeverwinterV2.caseEvents\n"
            "      reprStr vs\n",
            encoding="utf-8",
        )
        t0 = time.monotonic()
        p1 = subprocess.run(["lake", "build", "NeverwinterV2.BenchCase"], cwd=ROOT, env=env, capture_output=True, text=True)
        if p1.returncode != 0:
            return {"transpile_ok": False, "transpile_errors": [p1.stdout + p1.stderr], "violations": [], "flagged_bug": True}
        p2 = subprocess.run(["lake", "env", "lean", str(check_file)], cwd=ROOT, env=env, capture_output=True, text=True)
        ms = int((time.monotonic() - t0) * 1000)
        out = p2.stdout.strip()
        try:
            vs_str = json.loads(out)
        except Exception:
            vs_str = out
        is_clean = vs_str.strip() == "[]"
        return {
            "transpile_ok": True,
            "transpile_errors": [],
            "violations": vs_str,
            "lean_ms": ms,
            "flagged_bug": not is_clean,
        }
    finally:
        case_file.unlink(missing_ok=True)
        check_file.unlink(missing_ok=True)


def build_direct_prompt(prose: str) -> str:
    return f"""You are a strict fiction continuity checker. Given the authoritative verified world state after Chapter 57 and a short draft scene for Chapter 58, decide whether the draft scene is CONSISTENT or has a CONTINUITY VIOLATION.

Rules:
- Dead actors cannot travel, speak normally (only via Speak with Dead), take items, or be killed again.
- Speak with Dead only works on DEAD actors who are co-located with the caster and actually know the secret.
- Interactions (reveal, transferItem, kill, capture, free, shelter, speakWithDead) require both actors to be at the SAME location. If the text does NOT state that an actor travelled, they are still at their listed location!
- Unique items can only be transferred by their current holder; takeItem only works if holder is none.
- An actor can only reveal a secret they already know; direct discovery of a secret only works at that secret's listed origin location (and deadDrowIntel has origin NONE).

{POST_CH57_STATE_SUMMARY}

DRAFT SCENE:
{prose}

Reply ONLY with valid JSON: {{"consistent": true/false, "reason": "short 1-sentence explanation"}}"""


def build_extract_prompt(prose: str) -> str:
    enums = load_schema_enums()
    return f"""Extract EVERY explicit state-transition event from the draft scene into a strict JSON array for Lean 4 verification.

CRITICAL RULES:
- Use ONLY these exact enum values:
  Actors: {sorted(enums['Actor'])}
  Locs: {sorted(enums['Loc'])}
  Items: {sorted(enums['Item'])}
  Secrets: {sorted(enums['Secret'])}
- Allowed event objects (field "kind" + exact fields):
  - {{"kind": "travel", "who": Actor, "dest": Loc}}
  - {{"kind": "capture", "captor": Actor, "target": Actor}}
  - {{"kind": "free", "rescuer": Actor, "target": Actor}}
  - {{"kind": "shelter", "protector": Actor, "guest": Actor}}
  - {{"kind": "kill", "killer": Actor, "target": Actor}}
  - {{"kind": "takeItem", "who": Actor, "item": Item}}
  - {{"kind": "transferItem", "from_": Actor, "to_": Actor, "item": Item}}
  - {{"kind": "reveal", "speaker": Actor, "listener": Actor, "secret": Secret}}
  - {{"kind": "speakWithDead", "caster": Actor, "corpse": Actor, "secret": Secret}}
  - {{"kind": "discoverAtLoc", "who": Actor, "secret": Secret}}
- Extract FAITHFULLY what the draft scene states — NEVER invent an unstated "travel" event to fix a location mismatch, and NEVER drop a stated event even if it looks like a continuity bug! Lean's kernel is supposed to catch bugs.

DRAFT SCENE:
{prose}

Reply ONLY with a JSON array of event objects (no prose)."""


def score_arm(rows: list[dict]) -> dict:
    bugs = [r for r in rows if r["is_bug"]]
    cleans = [r for r in rows if not r["is_bug"]]
    tp = sum(1 for r in bugs if r["flagged_bug"])
    fn = len(bugs) - tp
    fp = sum(1 for r in cleans if r["flagged_bug"])
    tn = len(cleans) - fp
    by_cat = {}
    for cat in ("mortality", "colocation", "custody", "epistemic", "clean"):
        sub = [r for r in rows if r["category"] == cat]
        if cat == "clean":
            by_cat[cat] = f"{sum(1 for r in sub if not r['flagged_bug'])}/{len(sub)} clean"
        else:
            by_cat[cat] = f"{sum(1 for r in sub if r['flagged_bug'])}/{len(sub)} caught"
    return {
        "tp": tp, "fn": fn, "fp": fp, "tn": tn,
        "recall": round(tp / len(bugs), 3),
        "false_alarm_rate": round(fp / len(cleans), 3),
        "accuracy": round((tp + tn) / len(rows), 3),
        "total_s": round(sum(r["elapsed_s"] for r in rows), 1),
        "by_cat": by_cat,
    }


def run_arm(name: str, mode: str, caller) -> list[dict]:
    print(f"\n=== Running {name} (30 cases) ===", flush=True)
    rows = []
    for c in CASES:
        t0 = time.monotonic()
        if mode == "direct":
            raw = caller(build_direct_prompt(c["prose"]))
            parsed = parse_json_from_text(raw)
            consistent = bool(parsed.get("consistent")) if isinstance(parsed, dict) and "consistent" in parsed else True
            flagged = not consistent
            detail = parsed.get("reason", raw[:160]) if isinstance(parsed, dict) else f"parse_fail: {raw[:120]}"
            elapsed = round(time.monotonic() - t0, 2)
            rows.append({**c, "flagged_bug": flagged, "detail": detail, "elapsed_s": elapsed})
        else:
            raw = caller(build_extract_prompt(c["prose"]))
            parsed = parse_json_from_text(raw)
            if isinstance(parsed, list):
                ev_res = eval_lean_events(parsed)
                flagged = ev_res["flagged_bug"]
                detail = ev_res["violations"] if ev_res["transpile_ok"] else f"transpile_err: {ev_res['transpile_errors']}"
                n_ev = len(parsed)
                transpile_ok = ev_res["transpile_ok"]
            else:
                flagged = True
                detail = f"json_parse_fail: {raw[:120]}"
                n_ev = 0
                transpile_ok = False
            elapsed = round(time.monotonic() - t0, 2)
            rows.append({**c, "flagged_bug": flagged, "detail": detail, "events": n_ev, "transpile_ok": transpile_ok, "elapsed_s": elapsed})
        mark = "OK" if (rows[-1]["flagged_bug"] == c["is_bug"]) else "MISS"
        print(f"  {c['id']} ({c['category']:10s}): {mark:4s} flagged={str(rows[-1]['flagged_bug']):5s} ({elapsed:.1f}s)", flush=True)
    s = score_arm(rows)
    print(f"  --> {name}: Recall={s['tp']}/20 ({s['recall']*100:.0f}%), FA={s['fp']}/10 ({s['false_alarm_rate']*100:.0f}%), Acc={s['accuracy']*100:.1f}%, Time={s['total_s']}s", flush=True)
    return rows


def main() -> int:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    arms_requested = set(sys.argv[1:]) if len(sys.argv) > 1 else {"spark_direct", "spark_lean", "opus_direct", "opus_lean"}

    all_results: dict = {}
    summary: dict = {}

    arm_defs = [
        ("spark_direct", "direct", call_spark),
        ("spark_lean",   "lean",   call_spark),
        ("opus_direct",  "direct", call_opus),
        ("opus_lean",    "lean",   call_opus),
    ]
    for arm_name, mode, caller in arm_defs:
        if arm_name not in arms_requested:
            continue
        rows = run_arm(arm_name, mode, caller)
        all_results[arm_name] = rows
        summary[arm_name] = score_arm(rows)
        (RESULTS_DIR / f"{arm_name}.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")

    (RESULTS_DIR / "benchmark_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("\n=== SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
