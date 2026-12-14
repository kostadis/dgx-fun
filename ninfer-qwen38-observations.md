# NInfer Qwen3.8-Flash-Next on DGX Spark — observations

## 2026-12-01–02 Pacific — single-Spark trial, left running

**NInfer works on Spark 1 and is a useful serving improvement in this small
trial.** Repeated short-request wall throughput was 41–51% above the retained
vLLM baseline; five-fact retrieval from 251K uncached tokens passed; an
eight-request code wave achieved 201 tok/s aggregate. Spark 2 Clef was not
changed. These are runtime/quantization comparisons and functional checks,
not a broad quality evaluation.

Final LAN verification: **December 2, 00:18 Pacific**. Endpoint
`http://192.168.1.147:8001/v1`, model **`qwen3.8-flash-next-ninfer`**.
Original `qwen38-flash` is stopped and retained. NInfer has no boot autostart.
[Deployment inventory](current-setup.md),
[runbook and scripts](experiments/ninfer-qwen38/README.md).

### Configuration

- Spark 1, GB10, ARM64 / sm_121a, about 121 GiB unified memory.
- NInfer source `22c225b6017d228ed21c9bf1464d3d9ff24b46de`; no source patches.
- Official `neroued/Qwen3.8-Flash-Next-NInfer` v3 artifact, revision
  `d3bafd5a92ead0080f3406702a3cfd4d94d5c1bf`. Four files totaling
  **108445200388 bytes**, all size/SHA256 verified against pinned HF LFS metadata.
- NVIDIA NVFP4 experts / Q8 projections / NF4 disk-backed PLE, native MTP
  and optimized full-vocabulary head, Vision enabled.
- CUDA **13.4.92** inside the trial container. Host driver **580.173.02**
  and host CUDA toolkit unchanged.
- 262144 logical context, eight lanes, FP8 KV, FP32 recurrent state,
  explicit 8 GiB shared Context pool, 4096 prefill chunks, CUDA Graphs,
  adaptive MTP3. Thinking defaults off with working per-request overrides;
  default output allowance 32000 tokens, sharing the context with input.
- Prefix reuse disabled for measurements, then enabled and checked on the
  final service. Raw measurement configuration is retained in evidence.

### Setup traps

**CUDA 13.0 compiled but failed at runtime.** The first build loaded 73.9 GiB
of weights and initialized the runtime, then aborted during speculative cost
calibration with `cudaErrorIllegalInstruction`. Rebuilding the same source
with CUDA 13.4 got past calibration with the same model/configuration and
also passed sampled decoding. This supports using the newer toolkit; the
precise bad instruction was not identified. [Upstream issue #454](https://github.com/Neroued/ninfer/issues/454)
describes a related GB10/CUDA 13.0 failure and the maintainer flags the old
toolkit. [Initial attempt evidence](experiments/ninfer-qwen38/evidence/attempt1/).

**Docker's default syscall filter blocks io_uring.** Queue init returned -1
under the default profile and 0 with `seccomp=unconfined`. Disk-backed PLE
needs it. Only the trial container uses that setting. Development packages
and toolkits were installed in containers; host packages and existing
service images were not modified.

### Matched short-request comparison

Five arithmetic/copy checks passed on vLLM and both NInfer passes. Same
prompts, seed 604, temperature zero, thinking off, 384 generated tokens.
Rates below are completion tokens divided by **total HTTP wall time**,
including prefill, not native decode rates.

| Prompt | vLLM baseline | NInfer first | NInfer repeat | Repeat / baseline |
|---|---:|---:|---:|---:|
| Distributed-cache guide | 28.95 | 42.10 | 40.75 | 1.41x |
| Python LRU cache and tests | 38.85 | 58.02 | 58.52 | 1.51x |
| Prime-number list | 44.47 | 61.99 | 63.19 | 1.42x |

All rates are tok/s. Repeated native decode was **41.21 / 59.44 / 64.39 tok/s**;
MTP acceptance **47.7% / 77.4% / 91.5%** respectively. Predictable output
benefits more from drafting than prose.

One baseline pass, two NInfer passes, no randomized order or return baseline.
Runtime, KV precision, draft strategy and artifact representation differ.
Outputs were capped; generated code was not executed or scored as a complete
program. This is observed service latency on these requests, not isolated
kernel speedups, equivalent quality, or a statistical performance guarantee.

### API, concurrency and context

Both validation runs passed strict JSON Schema, named tool call with valid
Paris arguments, tool-result round trip, thinking-on arithmetic with a
reasoning field, temperature-0.6 arithmetic, solid-red PNG recognition, and
eight concurrent arithmetic requests. The client supplied a synthetic tool
result; NInfer does not execute returned tools.

Five random hex facts near 1%, 25%, 50%, 75% and 99% of each synthetic archive
were recovered exactly:

| Actual input tokens | Cached tokens | Native prefill | Server first-token boundary | Total HTTP time |
|---|---:|---:|---:|---:|
| 28675 | 0 | ~3250 tok/s | ~8.8 s | 10.78 s |
| **251416** | **0** | **3032.94 tok/s** | **~82.9 s** | **84.96 s** |

The large test requested 1024 output tokens and ended after 134. It does not
validate a full 32000-token answer or broad long-context reasoning. The
logical limit is **262144 total tokens**, including output allowance.

Eight code requests produced 384 tokens each: **3072 tokens / 15.249 s =
201.45 tok/s aggregate wall throughput**. Native logs showed eight decode-ready
requests and batch size 8. No eight-way vLLM baseline was measured.

### Final prefix reuse and memory

After enabling prefix reuse and restarting, the same 28675-token input returned
all five correct values on both calls:

| Call | Reused tokens | Total HTTP time | Native prefill time |
|---|---:|---:|---:|
| Cold | 0 | 10.845 s | 8.897 s |
| Reused | 28666 | 1.931 s | 0.058 s |

Startup reported 73.9 GiB weights, 9.66 GiB runtime resources, an 8 GiB Context
pool and ~570548 estimated shared tokens. The pool is shared by eight lanes,
not eight independent 262K reservations. Minimum global MemAvailable:
**29.59 GiB** measured run; **29.27 GiB** sampled final prefix-enabled run;
~8.5 GiB before stopping vLLM. Different KV formats/runtime allocations
contribute; this is not a weight-size-only saving.

The guard samples each second and stops only NInfer below 8 GiB available
memory. No memory-floor termination occurred. The 108 GiB CPU cgroup has no
cgroup swap; CUDA unified allocations require the separate host-level guard.
Existing host swap was present and is not evidence of new inference swapping.

### Final state and judgment

Independent LAN health, model discovery, advertised 256K context and
default-thinking-off arithmetic passed. Retained dependency/toolkit image:
`ninfer-qwen38-trial:cuda134-20261202`. The new served ID and request behavior
are in `dgxlib/models.yaml`. Application configurations were not repointed;
hardcoded callers using the old alias need the new ID or discovery.

Clef's before/after container ID, image, start time and readiness were identical.
Only Spark 1 was used for build, download and inference.

**Keep NInfer running for hands-on use.** Faster short requests, strong
prefill, working prefix reuse and useful headroom make it worth using.
Campaign-summary fidelity, quote preservation, voice and longer real tool
workflows still need task-level evaluation before claiming preserved quality.

[Raw evidence](experiments/ninfer-qwen38/evidence/) includes outputs, timings,
checksums and memory samples. `summarize.py` regenerates `summary.json`.

## 2026-12-02 — promoted to default with automatic recovery

At the user's request, NInfer is now the persistent default on Spark 1.
`ninfer-default.service` is enabled for system boot, requires Docker, and runs
the existing memory guard as `kostadis`. `Restart=always` with a 30-second delay
covers model or guard exits, including the existing guard's zero exit status.
`ExecStopPost` stops the container, preventing an orphaned model if the guard
dies. Before loading, an available-memory preflight requires 100 GiB; after
loading, the 8 GiB runtime floor remains active.

Both chat containers use Docker restart policy `no`: systemd is the sole
automatic owner, and the stopped vLLM recovery container cannot compete on
reboot. NInfer's model ID, port, context, cache, speculation, thinking defaults
and weights are unchanged. `dgxlib` already discovers the NInfer model at its
default Spark 1 URL. No consuming application's configuration was edited.

**Real recovery test passed:** after verifying the model was idle, SIGKILL
terminated `ninfer-serve` inside the container. Systemd's restart counter
increased 0 → 1, its guard PID changed 438552 → 439684, and a new model instance
became healthy and answered `17 × 19 = 323` without manual intervention.
Measured recovery: **60.19 seconds**, including delay, teardown and reload.
The unit is enabled in `multi-user.target`; no physical reboot was performed.

The historical nohup launch and manual PID-file instructions above are
superseded by the [current service runbook](experiments/ninfer-qwen38/README.md).
Stop/disable `ninfer-default.service` before any manual vLLM rollback.
Evidence: [recovery test](experiments/ninfer-qwen38/evidence/autostart-recovery.json),
[service unit](experiments/ninfer-qwen38/ninfer-default.service).
