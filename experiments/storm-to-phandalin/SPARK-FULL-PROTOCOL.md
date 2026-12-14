# Qwen full-context, full-document baseline

Question: can the previously tested local Qwen review the full Phandalin Chapter 62 document when retrieval does not reduce its historical context?

Use exactly the frozen production-paragraph system and context, replacing only its 94-word target with the complete frozen Stage 0 target (3,702 words, SHA-256 49e7ee740f1f51487e0e11774ffff7aafc07d5a39f0eab9903ac3454f3e965dc). No retrieval, additional hints, transcript, labels, chunking or reconciliation. Preserve original source order and production trust policy. The historical production context itself lacks the current-session transcript; its generation step normally precedes transcript adjudication.

Run three sequential calls to the existing Spark 1 qwen3.8-flash-next-ninfer service, thinking enabled, with the same registered output budget and sampler defaults as the earlier paragraph experiment. No service changes, retries selected by outcome, or input truncation. Save exact payload, discovery response, stream, final text, usage, finish reason, elapsed time and hashes. Treat output-limit termination as an incomplete result, not a passing review.

After generation, manually score the existing twelve approved topics and three rejected challenges, including partial-topic qualifications and exact output evidence. Also report the two narrower paragraph distinctions and preservation issues outside the formal panel. Do not infer precision from unjudged findings. This adds a missing baseline; it does not by itself isolate the cause of earlier failures or establish parity with the complete production workflow. Three repeats of one familiar document remain exploratory. Report first/warm-call cache differences and token usage rather than estimating cost from local runtime.
