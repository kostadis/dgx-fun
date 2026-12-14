# Qwen4 FP8 full-document trial

Use the official Qwen/Qwen4-35B-A3B-FP8 checkpoint, revision 4d35041fcd017a5608bd83bb65388757919d029c. Serve on Spark 2 in an isolated temporary vLLM container; preserve and restore Clef. Retain Spark 1's existing service. Use 262144 context, FP8 KV, disk-offloaded Engram table and MTP1 per inspected community recipe; pin runtime image digest before launch. This is a new model/backend, not a one-variable architecture ablation.

First run three sequential non-thinking full-document requests, using the exact system/user messages from the archived Qwen3.8 full-document no-thinking test, same 32000 output allowance, and the Qwen4 card's recommended non-thinking sampler (temperature .7, top_p .8, top_k 20, min_p 0, presence_penalty 1.5, repetition_penalty 1). Use dgxlib's enable_thinking=false switch, supported by the official card. Record model discovery, actual payload, SSE, finish reasons, final answers, server token/cache usage and latency. Never truncate context or select retries by outcome. If all calls complete, manually score the twelve known correction topics and three rejected topics, with partial credit explicitly qualified. Also score the two narrow location/lock distinctions and preserve adverse alias/played-event findings. New issues remain unadjudicated. No campaign edits.

This tests whether the newly requested model improves the previously failed no-thinking baseline. It does not isolate why prior systems failed, equate different model-native samplers, or compare electricity/dollar costs. Smoke tests verify serving and thinking suppression before the large inputs. Download/setup time is separate from model-review time. After trials, stop the temporary Qwen4 service, restore Clef, verify service health and update inventory to actual final state.

## User-added capacity test

Before serving, the user requested maximum context on the DGX. Start at the native 1,048,576-token limit instead of 262144, while keeping the same review request and 32000 output allowance. Verify actual allocation and a near-limit synthetic multi-position retrieval request, plus measured input usage and memory headroom. If startup fails, preserve failure and test a lower window. Advertised, allocated and successfully exercised context are separate results. A synthetic retrieval probe is not broad long-document accuracy evidence.

## Runtime compatibility correction

The first launch stopped before inference because Transformers required the official pinned checkpoint's custom processor. After inspecting the downloaded processor/tokenizer source, the launcher enabled `--trust-remote-code`. No model inputs, sampler, context size or score criteria changed. The failed startup log is retained.
