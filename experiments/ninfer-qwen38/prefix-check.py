"""Check cold/reused exact archive input after enabling prefix retention."""
import json
from pathlib import Path
import time
import urllib.request

root = Path.home() / "ninfer-trial" / "evidence"
prompt = (root / "validation-32k.prompt.txt").read_text()
expected = json.loads((root / "validation-32k.json").read_text())["long_expected"]
results = []
for label in ("cold", "reused"):
    body = dict(model="qwen3.8-flash-next-ninfer", messages=[{"role": "user", "content": prompt}],
                max_tokens=1024, temperature=0, chat_template_kwargs={"enable_thinking": False})
    req = urllib.request.Request("http://127.0.0.1:8001/v1/chat/completions",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    start = time.monotonic()
    with urllib.request.urlopen(req, timeout=1800) as response:
        result = json.load(response)
    text = result["choices"][0]["message"]["content"]
    row = dict(label=label, seconds=time.monotonic()-start, response=result,
               passed=all(value in text for value in expected.values()))
    results.append(row)
    print(label, row["seconds"], result.get("timings"), row["passed"], flush=True)
passed = all(row["passed"] for row in results) and results[1]["response"]["timings"]["cache_n"] > 0
(root / "prefix-check.json").write_text(json.dumps(dict(results=results, passed=passed), indent=2) + "\n")
assert passed
