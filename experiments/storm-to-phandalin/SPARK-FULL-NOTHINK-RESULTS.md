# Qwen full context and full document, thinking disabled

Three sequential trials completed normally. Disabling thinking avoided the previous output-budget exhaustion, but **did not establish comparable review quality**: the reports detected parts of 2/12, 1/12 and 1/12 historical correction topics. Neither of the two focused repair distinctions was detected in any trial. The cause of the quality gap remains unresolved.

## Controlled change

The actual JSON payload is identical to the preceding thinking-enabled full-document attempt except for `chat_template_kwargs.enable_thinking=false`. Same Qwen service on Spark 1, complete frozen 3,702-word Phandalin Chapter 62 target, approximately 74,025 words of historical context, production system prompt, source order, native sampler defaults and 32,000 output-token allowance. No Mem0, trimming, additional clues, new transcript or reconciliation. Three trials, no retries or discarded outputs. Only the thinking toggle changed; server-native templates yield a 36-token prompt-count difference.

## Results

| Measure | Trial 1 | Trial 2 | Trial 3 |
|---|---:|---:|---:|
| Seconds | 68.2 | 12.8 | 49.6 |
| Known correction topics / 12 | 2 | 1 | 1 |
| Formal rejected topics repeated / 3 | 0 | 0 | 0 |
| Raw Issue entries | 10 | 3 | 8 |
| Repair location distinction | Missed | Missed | Missed |
| Separate lock distinction | Missed | Missed | Missed |
| Prompt tokens | 139,497 | 139,497 | 139,497 |
| Cached input tokens, included above | 131,568 | 139,488 | 139,488 |
| Completion tokens | 2,684 | 544 | 2,015 |
| Reported reasoning tokens | 0 | 0 | 0 |
| Finish reason | stop | stop | stop |

The trials took 130.6 seconds in aggregate (rounded row values); exact times are in the JSON receipts. Prompt tokens total 418,491 and completion tokens total 5,243, including repeated cached context. Cached tokens are not an extra charge or additional token count. These are local server usage measurements, not a dollar-cost estimate. All trials benefited from substantial cache reuse; trial 1 is not a cold-cache measurement. Differences in output length contribute to latency variation.

## What was detected

- Trial 1: Mnemazar spelling and an explicit they/them correction. The latter earns partial s0-03 topic credit despite the same finding wrongly proposing a mortal-clerk rewrite instead of preserving the played imp portrayal.
- Trial 2: the unsupported unlimited-funding promise.
- Trial 3: Mnemazar spelling. Its evidence quotes they/them, but it does not instruct correction of the erroneous pronouns and continues using “he”; mentioning evidence is not detection of that correction.

Questions about Vukradin's revival do not match the approved unescorted-descent correction. Contract-title clarification does not match correction of repair location or ownership scope. Trial 1 mentions the blacked-out contract while challenging the Bimbo alias; it does not challenge the redaction itself, so this is not fp-12.

All reports were read against all fifteen labels. No trial detected lost-surprise qualification, coaching scope, Leilon spelling, component source versus repair location, limits of the repair claim, limited insurance/attribution, collapse-before-wolves ordering, unescorted descent, or the quotation's missing false start. Trial 1's pronoun detection and trial 2's funding detection were not stable across repeats.

## Preservation and report quality

Zero repeats among the three formal rejected labels is not zero false positives. Trials 1 and 3 challenge the imp portrayal and use prep to question played events or their description. Trial 1 also wrongly normalizes the approved Bimbo alias. Trial 2 objects to the eye-glow passage despite its already saying brighter than before. These supplementary observations remain separate from the fixed three-label denominator.

Trials 1 and 3 include extensive speculative spell-name discussion in their visible answers, despite zero server-reported reasoning tokens. Several entries explicitly propose no change or accept an event, so raw Issue counts must not be interpreted as distinct error counts. New suggestions were not independently adjudicated and no edits were applied.

## Interpretation

With full historical context and a single paragraph, Qwen thinking-on previously detected both focused distinctions in 3/3 trials; thinking-off detected neither in 3/3. With the full document, thinking-on exhausted 32,000 reasoning tokens in its one attempted call and produced no final report. Thinking-off now finishes but misses both distinctions in 3/3 trials and most of the wider historical panel.

This supplies a completed baseline for the no-thinking configuration. It does not establish that local/simpler models generally cannot do the task, that retrieval caused all prior failures, or that the thinking process exceeded an intrinsic model capacity. The thinking-on full-document accuracy remains unmeasured. Same-context paragraph versus full-document trials differ in target scope, and the earlier runs were not randomized contemporary controls. The historical context lacks the current session transcript; the complete production workflow normally adjudicates first-pass findings against it.

The goal was comparable decisions with less context or simpler models. This tested no-thinking, full-document configuration does not meet that goal. The failure mechanism remains a research question rather than an established conclusion.

## Verification and artifacts

Offline audit passed: only the thinking toggle changed relative to the archived full-document payload; full target hash and context match; all SSE text reconstructs the final answers; usage, finish reasons and response/request hashes match receipts; input plus output allowance fits the advertised limit. All three reports ended normally with nonempty output. Generation integrity is distinct from answer quality.

- Protocol: `SPARK-FULL-NOTHINK-PROTOCOL.md`
- Runner: `spark-full-nothink.py`
- Verifier: `verify-spark-full-nothink.py`
- Usage: `spark-full-nothink-results.json`
- Exact manual score evidence: `spark-full-nothink-scoring.json`
- Private archive: `/home/kostadis/data/decision-eval/phandalin-spark-full-nothink-v1`

No campaign files, service deployments, production prompts or stored memories changed.
