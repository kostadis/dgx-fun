# Qwen4 FP8 on one DGX Spark

The official Qwen4-35B-A3B-FP8 model starts on Spark 2 with its native **1,048,576-token context window**. That is a combined input/output limit, not a guarantee of review accuracy. A request with **1,033,596 input tokens** completed successfully and recovered all five test facts.

## Full-document review

Three sequential no-thinking reviews used exactly the previous Qwen3.8 benchmark's system/user messages: the production prompt, full frozen historical context and complete 3,702-word Phandalin Chapter 62 document. No Mem0, retrieval, shortening, new transcript or scoring labels were supplied. Output allowance remained 32,000 tokens. This changes model, backend and sampler; it is not an isolated architecture comparison.

| Measure | Trial 1 | Trial 2 | Trial 3 |
|---|---:|---:|---:|
| Elapsed seconds | 122.3 | 69.1 | 65.5 |
| First content token, seconds | 47.49 | 0.23 | 0.23 |
| Known correction topics detected / 12 | 3 | 4 | 4 |
| Formal rejected topics repeated / 3 | 1 | 1 | 0 |
| Raw issue entries | 13 | 12 | 11 |
| Input tokens | 139,510 | 139,510 | 139,510 |
| Output tokens | 3,187 | 2,893 | 2,751 |
| Reported reasoning tokens | 0 | 0 | 0 |
| Finish reason | stop | stop | stop |
| Repair location distinction | Missed | Missed | Missed |
| Separate lock distinction | Missed | Missed | Missed |

Totals: **418,530 input tokens, 8,831 output tokens, 256.93 seconds**. Repeated input counts include any cache reuse. Prefix caching was enabled; the much shorter time to first token on repeats is consistent with reuse, but this frontend did not return cached-token counts. These are local usage measurements, not API dollar charges or electricity measurements.

All three caught Mnemazar and Leilon spelling and explicitly corrected pronouns. Pronouns receive partial topic credit because each report also challenges the played imp/death portrayal. Trials 2 and 3 detect the coaching constraint; trial 2 overstates a categorical prohibition rather than retaining an unconfirmed party proposal. Trial 3 explicitly offers the unresolved-proposal framing, alongside another categorical alternative. Thus 3/4/4 means **partial topic detection, not that many safe edits**.

All missed the repair's location and separate-lock distinction. Trial 3 even suggests “executing the repair in Leilon,” reproducing the location error. None detected the opening qualification, repair-ownership scope, unsupported unlimited funding, insurance attribution, collapse/wolves ordering, correct unescorted descent, or missing quotation false start. Trial 1 discusses the descent but questions the absence of an escort, opposite to the approved correction.

All three wrongly normalize the protected Bimbo alias and question played events using their absence from prep. Trials 1 and 2 repeat the rejected spectral-wolf/glyph challenge; no report repeats the other two formal rejected topics. The fixed three-label denominator is not an exhaustive false-positive count. Other suggestions remain unadjudicated; no campaign edits were applied.

The earlier Qwen3.8 no-thinking runs detected 2/1/1 topics, versus 3/4/4 here. This small, non-contemporary comparison suggests broader detection in this configuration, but does not establish equivalent production quality or explain the remaining failures. Both configurations missed the two focused distinctions in every full-document run. The frozen historical context lacks the current-session transcript used in later production adjudication; this is a first-pass benchmark, not the complete production workflow.

## Reproduction

- Model: `Qwen/Qwen4-35B-A3B-FP8`, revision `4d35041fcd017a5608bd83bb65388757919d029c`.
- Runtime: `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`.
- Hardware: one Spark 2, approximately 121.7 GiB host unified memory.
- Launch: native 1,048,576 window, FP8 KV, disk-offloaded Engram table, MTP1, GPU utilization 0.62, one active sequence, 100 GiB cgroup, no cgroup swap. KV allocation: 33 GiB; startup reports 2,860,123 cache tokens. That aggregate cache figure does **not** extend the native per-request window.
- The official checkpoint requires its custom processor. Initial startup without `--trust-remote-code` failed before capacity testing; source was inspected and the required flag added. The failed log is retained.
- Thinking disabled with `chat_template_kwargs.enable_thinking=false`; official non-thinking sampler: temperature .7, top_p .8, top_k 20, min_p 0, presence penalty 1.5, repetition penalty 1.
- `verify.py` checks unchanged messages, target hash, SSE reconstruction, receipts, normal finishes and context budget. `scoring.json` contains exact manually checked evidence against all fifteen fixed labels.

Sources: [official checkpoint](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8), [NVIDIA discussion](https://forums.developer.nvidia.com/t/qwen4-35b-a3b-fp8-is-live/391093), [inspected community launcher](https://github.com/tonyd2wild/Qwen4-35B-A3B-DGX-Spark). Official source snapshots and runtime evidence are retained under `evidence/`.

## Measured context capacity

The near-limit synthetic archive placed five unique station/code pairs at approximately 2%, 25%, 50%, 75% and 98% of its rows. The model returned **5/5 correct**. Preflight tokenization and actual server usage both reported **1,033,596 input tokens**, plus 86 output tokens, with a normal stop and zero reasoning tokens. Total latency was **416.66 seconds (6m 57s)**; first content arrived at 414.66 seconds. This was one cold synthetic retrieval probe, not a long-document consistency benchmark or a repeated reliability estimate.

The supported native/configured maximum is **1,048,576 tokens total**; the largest exercised input is **1,033,596 tokens**. With the normal 32,000-token response allowance, reserve at most **1,016,576 prompt tokens**. We did not extend the native window or test concurrent million-token requests. Simple retrieval success does not establish reasoning quality across that entire window.

Minimum host available memory across 72 ten-second samples during review and capacity testing: **40.69 GiB**. These samples can miss brief peaks.

## Final service state and evidence

Qwen4 is stopped with restart disabled. The original Clef container ID is unchanged and `/health` reports both stock and tuned heads ready. Spark 1 still serves `qwen3.8-flash-next-ninfer` with its 262,144-token window. No production client was repointed; downloaded weights and runtime are retained.

Private archive: `/home/kostadis/data/decision-eval/phandalin-qwen4-full-nothink-v1` (including the synthetic capacity payload, SSE, results, model/source snapshots and checksums). Repository files include `results.json`, `capacity-results.json`, `scoring.json`, both verification scripts, protocol and launcher. The existing paper was not regenerated by this trial.
