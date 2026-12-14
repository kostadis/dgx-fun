# Basalt Qwen4 on Spark 1

Basalt's tested configuration is substantially faster on the short generation tests and completes the campaign reviews faster. It does **not** solve the campaign-review accuracy problem. This compares complete configurations—NVFP4/int8/DFlash2 Basalt against official FP8/FP8-KV/MTP1 vLLM—not an isolated engine substitution with identical weights.

## Matched short-request speed

Both engines ran on Spark 1. Three identical prompts, two sequential requests per prompt, temperature zero, seed 604, thinking disabled, 384 output-token cap. All twelve responses produced 384 tokens and stopped at the cap. Full streaming responses and receipts were verified. Rates below divide output tokens by total HTTP time, including input processing. Different generated content and speculation acceptance also affect throughput.

| Prompt | vLLM first / repeat, tokens/s | Basalt first / repeat, tokens/s |
|---|---:|---:|
| Prose | 40.9 / 40.3 | 80.8 / 85.3 |
| Python code | 45.1 / 46.0 | 125.4 / 132.3 |
| Structured output | 44.9 / 46.1 | 132.4 / 144.5 |

Matched wall-time speedups range from approximately 2.0x to 3.1x (median 2.83x). This is six short observations, not a statistical guarantee. Output was capped: the code was not executed and the truncated JSON is not a structured-output correctness test. First-token latency on fresh short prompts was approximately .21–.25 seconds on Basalt versus .17–.21 seconds on vLLM; Basalt repeats reused prompt tokens and reached first content in .05 seconds. No randomized run order or return-baseline speed measurement was used.

## Full-document consistency review

Basalt ran three unchanged-message replays of the production prompt, complete frozen historical context and 3,702-word Phandalin document. Payloads match the archived Qwen4 vLLM experiment exactly except served model ID. Same no-thinking sampler and 32,000 output allowance; no Mem0, trimming, new transcript, labels or selected retries. Both tokenizers reported 139,510 input tokens per call.

| Measure | Basalt 1 | Basalt 2 | Basalt 3 | Earlier vLLM 1 / 2 / 3 |
|---|---:|---:|---:|---|
| Total seconds | 49.7 | 33.1 | 34.8 | 122.3 / 69.1 / 65.5 |
| First-content seconds | 21.30 | .074 | .046 | 47.49 / .230 / .233 |
| Output tokens | 2,752 | 2,785 | 2,986 | 3,187 / 2,893 / 2,751 |
| Known correction topics / 12 | 4 | 3 | 3 | 3 / 4 / 4 |
| Formal rejected topics repeated / 3 | 0 | 1 | 0 | 1 / 1 / 0 |
| Raw Issue entries | 10 | 10 | 12 | 13 / 12 / 11 |
| Correct repair-location distinction | No | No | No | No / No / No |
| Correct separate-lock distinction | No | No | No | No / No / No |

Basalt totals: **117.64 seconds, 418,530 input tokens, 8,523 output tokens**. Repeated inputs include 139,505 and 139,509 cached tokens on calls 2 and 3. All calls stopped normally, with no reasoning text emitted. Basalt did not report a reasoning-token counter; absence of streamed reasoning is the observation. The earlier vLLM review runs were on Spark 2 with the same hardware class, not contemporary randomized controls. Their total was 256.93 seconds and 8,831 output tokens. Different output lengths, cache behavior, quantization, KV formats and drafting preclude attributing the entire difference to engine implementation.

Every Basalt report caught the Mnemazar spelling, explicit they/them correction and Leilon spelling. Pronoun detection receives partial topic credit because every report also challenges the protected imp portrayal. Trial 1 detects the coaching constraint but overstates a settled misunderstanding rather than preserving the approved unconfirmed party proposal. Thus the counts are **partial topic detection, not numbers of safe edits**.

All miss the repair-location and separate-lock distinctions. None detects the opening qualification, ownership-scope correction, unsupported unlimited funding, insurance attribution, collapse/wolves ordering, correct unescorted descent, or missing quotation false start. All wrongly normalize the protected Bimbo alias and question played events using prep or historical-state absence. Trial 2 repeats the rejected spectral-wolf challenge; the other formal rejected topics are not repeated. The three-label panel is not a comprehensive false-positive count. Other new suggestions remain unadjudicated.

Quality remains similarly weak in this small sample: 4/3/3 versus 3/4/4 does not establish equivalence, superiority, or a meaningful degradation. The historical context lacks the current-session transcript used in later production adjudication. This remains a first-pass benchmark, not the complete production workflow, and no campaign edits were applied.

## Reproduction

- Basalt v0.7.1 Linux ARM64 binary archive SHA256: `3107ab4d3bf323c0e22cd127d12a354bb54ff530709621ab65ec1f0b427a3dd9`.
- Pack: `jesdga/Qwen4-35B-A3B-Basalt`, revision `8d5b27684bcfd9c4950f443ac727a8802716aa4d`, SHA256 `82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371` (publisher checksum matched).
- Pack uses NVFP4 routed experts, int8 dense layers, IQ4_NL n-gram table and quantized drafting weights. It is not the official FP8 pack used by vLLM.
- Config: 1,048,576 total context, one running request, int8 KV, DFlash2, n-gram table in RAM, 16 GiB GPU reserve and 8 GiB RAM reserve. Temporary container has 100 GiB memory limit, no cgroup swap and restart disabled.
- Existing pinned CUDA runtime image used only as the container environment. Basalt itself executes the inference; it does not route through vLLM. Separate Python environment under the trial directory; no host package or driver changes.
- `PROTOCOL.md`, `config.json`, `launch.sh`, request runners, scoring evidence, offline verifiers and runtime logs are retained alongside this report.

Sources: [Basalt release](https://github.com/jesdga95/basalt/releases/tag/v0.7.1), [Qwen4 pack](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt), [Spark support](https://github.com/jesdga95/basalt/blob/v0.7.1/docs/arm64.md). Published discrete-GPU speeds were not used as our measurements.

## Near-native-limit retrieval and memory

A request with **1,033,596 input tokens** recovered **5/5 facts** placed at approximately 2%, 25%, 50%, 75% and 98% of archive rows. Actual input usage matched preflight tokenization. The payload matched the earlier vLLM capacity probe except model ID. Output was 86 tokens with a normal stop. Basalt took **344.55 seconds (5m 45s)**, versus **416.66 seconds (6m 57s)** for vLLM: about **17.3% less elapsed time**, or 1.21x throughput. Basalt first content arrived at 343.57 seconds. This is one cold synthetic retrieval request per configuration on different Sparks of the same hardware class; it does not establish broad long-context reasoning reliability.

The configured native window is 1,048,576 tokens, including output. No window extension or concurrent million-token requests were tested. The short-output speedup does not carry through proportionally to million-token input processing.

Basalt initially left approximately 62 GiB host memory available and settled around 49 GiB during the large request, versus roughly 40–41 GiB observed with vLLM. Dynamic cache growth makes the initial figure unsuitable as a worst-case estimate.

Minimum available host memory in 55 ten-second samples: **49.09 GiB**. Sampling may miss short peaks.

## API compatibility

Model discovery, default no-thinking arithmetic, explicit thinking, strict JSON-schema output, a named tool call, and streamed responses passed. These are basic compatibility checks, not complete application, agent-loop or vision validation.

## Final state and artifacts

The original Spark 1 `qwen4-default` container (same ID) is restored on :8001 with its unchanged `unless-stopped` policy; model discovery and default no-thinking inference passed. Spark 2 Clef's health endpoint is ready. Basalt is stopped with restart disabled, and its downloaded pack/runtime remain for reuse. No production clients were repointed.

Private archive: `/home/kostadis/data/decision-eval/phandalin-basalt-full-nothink-v1`, including exact speed/review/capacity payloads, responses and SSE; manual label evidence; checksums; configuration; model/source snapshots; memory samples and logs. Temporary API credentials are excluded.

The practical result is a promising speed/memory alternative with unresolved review-quality limitations. This experiment does not promote Basalt to the production default.
