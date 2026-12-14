"""Summarize saved trial evidence without conflating wall and native decode rates."""
import json
from pathlib import Path

root = Path(__file__).parent / "evidence"
baseline = json.loads((root / "vllm-baseline.json").read_text())
summary = {"baseline_sanity_passed": baseline["sanity_passed"], "benchmarks": []}
for filename in ("ninfer-first.json", "ninfer-repeat.json"):
    path = root / filename
    if not path.exists():
        continue
    run = json.loads(path.read_text())
    for old, new in zip(baseline["benchmarks"], run["benchmarks"], strict=True):
        assert old["name"] == new["name"]
        old_rate = old["usage"]["completion_tokens"] / old["seconds"]
        new_rate = new["usage"]["completion_tokens"] / new["seconds"]
        summary["benchmarks"].append(dict(
            run=run["label"], prompt=new["name"],
            baseline_wall_tok_s=old_rate, ninfer_wall_tok_s=new_rate,
            ratio=new_rate / old_rate, first_output_s=new["first_token_seconds"],
            native_timings=new.get("timings")))
summary["validation"] = {}
for path in sorted(root.glob("validation*.json")):
    run = json.loads(path.read_text())
    summary["validation"][path.name] = dict(
        passed=run.get("passed"), checks=[dict(
            name=row["name"], passed=row["passed"], seconds=row["seconds"],
            usage=row.get("response", {}).get("usage") if isinstance(row.get("response"), dict) else None,
            timings=row.get("response", {}).get("timings") if isinstance(row.get("response"), dict) else None
        ) for row in run["checks"]])
summary["memory"] = {}
for name in ("memory.jsonl", "measurement/memory.jsonl"):
    memory = root / name
    if memory.exists():
        rows = [json.loads(line) for line in memory.read_text().splitlines()]
        summary["memory"][name] = dict(minimum_available_gib=min(
            r["available_bytes"] for r in rows) / 1024**3)
for name in ("parallel-code", "prefix-check"):
    path = root / (name + ".json")
    if path.exists():
        run = json.loads(path.read_text())
        summary[name] = {k: v for k, v in run.items() if k not in ("rows", "results")}
        if name == "prefix-check":
            summary[name]["results"] = [dict(label=r["label"], seconds=r["seconds"],
                passed=r["passed"], timings=r["response"]["timings"]) for r in run["results"]]
(root / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
