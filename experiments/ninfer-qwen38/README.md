# NInfer Qwen3.8-Flash-Next on one DGX Spark

User-requested runtime trial on Spark 1, the host not running Clef.
Started December 1, 2026 Pacific (December 2 UTC).

**Default service: healthy, boot-enabled and automatically supervised**, promoted
December 2, 2026. Killing the idle model process recovered automatically in
60.19 seconds, including the restart delay and model load; arithmetic passed.
Endpoint `http://192.168.1.147:8001/v1`, model `qwen3.8-flash-next-ninfer`.
See [results and limits](../../ninfer-qwen38-observations.md).

## Scope and identity

- Spark 1: `192.168.1.147`, GB10 / ARM64 / sm_121a, about 121 GiB unified memory.
- Source: `Neroued/ninfer`, commit `22c225b6017d228ed21c9bf1464d3d9ff24b46de`.
- Weights: `neroued/Qwen3.8-Flash-Next-NInfer`, revision
  `d3bafd5a92ead0080f3406702a3cfd4d94d5c1bf`.
- Four artifact parts, 108,445,200,388 bytes total. `download.py` verifies
  each size and SHA256 against pinned Hugging Face LFS metadata.
- Isolated directory: Spark 1 `~/ninfer-trial/`; build container `ninfer-trial`,
  based on the retained `qwen38-flash-dgx` CUDA 13.0 image. Development
  packages and toolkits are installed only in isolated trial containers,
  not on the host.
  Runtime container `ninfer-qwen38` has a retained CUDA 13.4 image,
  `ninfer-qwen38-trial:cuda134-20261202`, and uses `seccomp=unconfined`: the default Docker
  syscall filter blocks the io_uring operations needed by disk-backed PLE.
- Native `dgx-spark-release` preset, separate `build/dgx-spark-cuda134` directory;
  single device, no distributed workers. The initial CUDA 13.0 build loaded
  73.9 GiB of weights but crashed with an illegal instruction during adaptive
  speculation calibration. That attempt is retained in `evidence/attempt1/`.
  Rebuilding the same source with CUDA 13.4 resolved the startup failure;
  the host toolkit and driver remain unchanged. Upstream has a
  [related CUDA 13.0 / GB10 report](https://github.com/Neroued/ninfer/issues/454).
- Spark 2 runs Clef and is inspected read-only. No processing is scheduled
  there for this trial.

## Configuration and recovery

`trial.toml` specifies the artifact, Vision, MTP3 with optimized full-vocabulary
head, FP8 KV, eight resident request lanes, a 262144-token logical limit, and
an explicit 8 GiB shared Context pool. A logical context limit does not prove
the physical pool can sustain all eight requests at that length. Prefix reuse
was disabled for measurement and is enabled in the final configuration.
Thinking defaults off and can be overridden
per request. The service ID is `qwen3.8-flash-next-ninfer` on :8001.

`ninfer-default.service` is an enabled system service running as `kostadis`,
ordered after Docker and network startup. It runs `run-server.py`, which samples
global available memory once per second and stops only the runtime container
below 8 GiB. Systemd restarts after any exit with a 30-second delay. Before
loading, it requires 100 GiB available, so host memory pressure causes retries
without repeatedly allocating model weights. `ExecStopPost` stops the container
even if the guard itself dies. Docker restart policies are disabled on both
`ninfer-qwen38` and the retained vLLM container; systemd owns NInfer startup.
The CPU cgroup limit is 108 GiB with no cgroup swap; CUDA allocations require
the separate global guard.

The final image ID is
`sha256:9c36d186732138f6f429db47f96a7af265366c3245ae470b884e24ee356810a1`.
The existing runtime container has CUDA 13.4 in its writable layer; the
committed image retains it for recreation. Model files and build outputs
stay in the mounted `~/ninfer-trial` tree and are not inside that image.

The original `qwen38-flash` container, image, flags and weights are retained.
Its old `unless-stopped` restart policy is now `no`, preventing competition
with the default NInfer service at startup. Routine management on Spark 1:

```bash
systemctl status ninfer-default.service
sudo systemctl restart ninfer-default.service
curl http://127.0.0.1:8001/health
curl http://127.0.0.1:8001/v1/models
```

The service's main PID is the memory guard:
`systemctl show ninfer-default.service -p MainPID`. The former manual
`guard.pid` file was retired as `manual-guard-stopped.pid`. Do not launch the
historical nohup guard while the system service is enabled.

To restore vLLM as the persistent default, deliberately disable NInfer first:

```bash
sudo systemctl disable --now ninfer-default.service
docker stop ninfer-qwen38
docker update --restart=unless-stopped qwen38-flash
docker start qwen38-flash
```

Wait for :8001 health and the old model ID before returning clients. vLLM's
cold startup can take several minutes. Do not run both model servers together.
To return to NInfer, stop vLLM, disable its Docker restart policy, and run
`sudo systemctl enable --now ninfer-default.service`.

For service recreation after restoring the container and mounted files:

```bash
sudo install -m 644 ~/ninfer-trial/ninfer-default.service /etc/systemd/system/ninfer-default.service
sudo systemctl daemon-reload
sudo systemctl enable --now ninfer-default.service
```

The unit is versioned beside this README. Crash recovery was exercised;
a physical reboot was not performed. Evidence is `evidence/autostart-recovery.json`.

`current-setup.md` records the verified final deployment state; this file
describes the trial and its procedures.

## Measurement

`benchmark.py` is copied from the existing Qwen DFlash experiment: five exact
arithmetic/copy checks followed by three 384-token prose/code/prime-list
requests. The live vLLM baseline was captured before stopping Qwen. NInfer
uses the same prompts, temperature zero, seed, output budget and thinking-off
request controls. Wall rates include prefill and HTTP time; native timings,
when supplied, are separate. Generated benchmark code is truncated and is
not executed or graded as a complete coding solution.

`validate.py` checks strict JSON, tool call and result history, thinking-on,
a generated solid-red PNG, eight concurrent arithmetic requests, and optional
five-fact synthetic archive retrieval. It saves full responses and expected
values; a passing retrieval check requires all five exact values. These are
functional smoke checks, not a broad model-quality benchmark or proof of
numerical equivalence to another quantization/runtime.

Raw evidence is saved remotely under `~/ninfer-trial/evidence/`; selected
logs and results are copied into `evidence/` here. Source docs:
[NInfer](https://github.com/Neroued/ninfer),
[model card](https://huggingface.co/neroued/Qwen3.8-Flash-Next-NInfer),
[Spark configuration](https://github.com/Neroued/ninfer/blob/master/examples/configs/spark-qwen3_8-flash-next.toml).
