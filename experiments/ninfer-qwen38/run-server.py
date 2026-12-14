"""Trial launcher: stop only the ninfer container if host memory falls below 8 GiB."""
import json
import signal
import subprocess
import time
from pathlib import Path

ROOT = Path.home() / "ninfer-trial"
EVIDENCE = ROOT / "evidence"
EVIDENCE.mkdir(exist_ok=True)
CONTAINER = "ninfer-qwen38"
stop_requested = False


def stop(signum, frame):
    global stop_requested
    stop_requested = True


for sig in (signal.SIGTERM, signal.SIGINT):
    signal.signal(sig, stop)

command = ["docker", "exec", CONTAINER,
           "/trial/ninfer/build/dgx-spark-cuda134/apps/ninfer-serve",
           "--config", "/trial/trial.toml"]
(EVIDENCE / "exit.json").unlink(missing_ok=True)
with (EVIDENCE / "server.log").open("w") as output, \
        (EVIDENCE / "memory.jsonl").open("w", buffering=1) as memory:
    process = subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT)
    (EVIDENCE / "launch.json").write_text(json.dumps(dict(
        command=command, docker_exec_pid=process.pid, started=time.time(),
        floor_gib=8), indent=2) + "\n")
    reason = "server_exit"
    try:
        while process.poll() is None:
            fields = dict(line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines())
            available = int(fields["MemAvailable"].split()[0]) * 1024
            memory.write(json.dumps(dict(time=time.time(), available_bytes=available)) + "\n")
            if stop_requested or available < 8 * 1024 ** 3:
                reason = "signal" if stop_requested else "memory_floor"
                subprocess.run(["docker", "stop", "--time", "5", CONTAINER], timeout=20, check=True)
                break
            time.sleep(1)
    finally:
        if process.poll() is None:
            subprocess.run(["docker", "stop", "--time", "5", CONTAINER], timeout=20, check=True)
        code = process.wait(timeout=45)
        (EVIDENCE / "exit.json").write_text(json.dumps(dict(
            finished=time.time(), returncode=code, reason=reason), indent=2) + "\n")
