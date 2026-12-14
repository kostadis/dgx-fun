"""One bounded eight-request throughput wave; wall time includes prefill and queueing."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import time
import urllib.request

root = Path.home() / "ninfer-trial" / "evidence"
baseline = json.loads((root / "vllm-baseline.json").read_text())
prompt = next(row["prompt"] for row in baseline["benchmarks"] if row["name"] == "code")


def run(index):
    body = dict(model="qwen3.8-flash-next-ninfer", temperature=0, seed=604 + index,
                messages=[{"role": "user", "content": prompt + f"\nRequest identifier: {index}."}],
                max_tokens=384, chat_template_kwargs={"enable_thinking": False})
    req = urllib.request.Request("http://127.0.0.1:8001/v1/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    start = time.monotonic()
    with urllib.request.urlopen(req, timeout=1800) as response:
        result = json.load(response)
    return dict(index=index, seconds=time.monotonic() - start, response=result)


start = time.monotonic()
with ThreadPoolExecutor(max_workers=8) as pool:
    rows = list(pool.map(run, range(8)))
elapsed = time.monotonic() - start
tokens = sum(row["response"]["usage"]["completion_tokens"] for row in rows)
report = dict(rows=rows, seconds=elapsed, completion_tokens=tokens,
              aggregate_wall_tok_s=tokens / elapsed,
              passed=all(row["response"]["usage"]["completion_tokens"] == 384 for row in rows))
(root / "parallel-code.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k != "rows"}), flush=True)
assert report["passed"]
