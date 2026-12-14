"""Download the pinned public artifact and verify every weight part against HF LFS SHA256."""
import hashlib
import json
import time
from pathlib import Path

from huggingface_hub import HfApi, snapshot_download

REPO = "neroued/Qwen3.8-Flash-Next-NInfer"
REVISION = "d3bafd5a92ead0080f3406702a3cfd4d94d5c1bf"
ROOT = Path("/trial")
model_dir = ROOT / "models"
info = HfApi().model_info(REPO, revision=REVISION, files_metadata=True)
parts = [s for s in info.siblings if s.rfilename == "qwen3_8_flash_next.ninfer"
         or s.rfilename.startswith("qwen3_8_flash_next.ninfer.part-")]
assert len(parts) == 4, parts
started = time.time()
snapshot_download(REPO, revision=REVISION, local_dir=model_dir, max_workers=2,
                  allow_patterns=[s.rfilename for s in parts] +
                  ["README.md", "SHA256SUMS", "artifact-manifest.json"])
results = []
for part in parts:
    path = model_dir / part.rfilename
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(16 * 1024 * 1024), b""):
            digest.update(chunk)
    expected = part.lfs["sha256"]
    row = dict(name=part.rfilename, bytes=path.stat().st_size,
               sha256=digest.hexdigest(), expected_sha256=expected)
    row["passed"] = row["bytes"] == part.size and row["sha256"] == expected
    results.append(row)
    print(json.dumps(row), flush=True)
report = dict(repo=REPO, revision=REVISION, started=started, finished=time.time(),
              parts=results, passed=all(r["passed"] for r in results))
(ROOT / "evidence" / "download.json").write_text(json.dumps(report, indent=2) + "\n")
assert report["passed"], "artifact verification failed"
