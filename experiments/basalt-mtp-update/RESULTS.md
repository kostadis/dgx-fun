# Updated Qwen4 MTP versus deployed DFlash2

The updated MTP pack works, but neither tested MTP drafting window beat the current DFlash2 configuration on Spark 1. The original DFlash2 default is restored. No permanent model or drafter change was made.

## Speed

Same Basalt v0.7.1 ARM64 runtime, 1M context, int8 KV, RAM n-gram lookup, one active request, temperature zero, seed 604 and 384-token output cap. Three fixed prompts, twice per condition. Sequence: original-pack DFlash2 baseline, updated-pack MTP spec=8, updated-pack MTP spec=2, original-pack DFlash2 return baseline. Not randomized. Every response reached the 384-token cap; these are throughput tests, not complete-code correctness scores.

Warmed second-call rates, output tokens divided by total HTTP time:

| Prompt | DFlash2 before / after | Updated MTP spec=8 | Updated MTP spec=2 |
|---|---:|---:|---:|
| Prose | 84.3 / 84.5 | 82.5 | 76.9 |
| Code | 130.8 / 133.0 | 110.8 | 86.1 |
| Structured output | 145.5 / 143.2 | 128.9 | 90.6 |

Units: tokens/second. Full first/repeat measurements are in `results.json`; cold first calls include startup-related overhead. The return baseline supports the observed ranking but this small sample is not a universal performance guarantee. Only spec=8 and spec=2 were tested; this is not exhaustive tuning. We did not benchmark the old MTP weights, so this does not measure the improvement over old MTP. It answers whether updated MTP beats our current DFlash2 configuration on these prompts.

## Correctness and scope

Updated MTP spec=8 recovered all five synthetic facts from 28,335 input tokens in 5.21 seconds with a normal stop. Tokenization and actual usage matched. This does not retest million-token retrieval, full campaign-review quality, sampled reasoning or long-form code correctness.

Five of six MTP responses in each setting exactly matched their corresponding initial DFlash2 response. However, the initial DFlash2 code response itself differed between repeats, and only three of six return-baseline outputs exactly matched the initial baseline. Exact-output parity is therefore **not established**. These variations cannot be attributed specifically to the MTP update from this experiment; no quality improvement or degradation is inferred from byte differences alone. Main-weight invariance is the publisher's statement, not a tensor-by-tensor audit performed here.

## Artifacts and final state

The pinned updated pack and checksum are documented in `README.md`. Both old and new packs remain on Spark 1. Temporary `basalt-mtp-update` is stopped with restart disabled; original `basalt-default` runs on :8001 with its unchanged `unless-stopped` policy. Default inference was verified by six return-baseline requests and model discovery. Spark 2 was not changed.

`verify.py` audited identical request fields except model ID, SSE reconstruction, no emitted reasoning, usage and output lengths. Raw speed responses, requests, streams, context probe and logs are archived at `/home/kostadis/data/decision-eval/basalt-mtp-update-v1`. Configuration for spec=8 is `config.json`, spec=2 is `config-spec2.json`; the stopped remote trial currently points to spec=2.
