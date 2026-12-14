# Full-context paragraph review on Spark: Qwen with and without thinking

**Qwen on Spark 1 detected both target distinctions in all three thinking-enabled runs. With thinking disabled, none of three runs detected either specific distinction.** Thinking took 6–8.4 minutes per run; no-thinking took 67 seconds cold and 15–19 seconds with cached context. This is a repeated single-paragraph pilot, not an estimate of campaign-wide accuracy or equivalence to Sol.

## Conditions and results

Same production system prompt, full historical context and 94-word target as the successful Sol medium replay. No Mem0, no context trimming, no campaign edits. Live Spark 1 discovery identified `qwen3.8-flash-next-ninfer`, with a 262144-token context limit. Spark 2's recorded Inkling endpoint at `192.168.1.121:8004` refused connection, so only Spark 1 was tested. No models were swapped or services changed.

| Model / condition | Repair location distinction | Separate lock / restoration scope | Run times |
|---|---:|---:|---|
| Sol medium, previous single replay | 1/1 | 1/1 | 20.1 s |
| Spark Qwen, thinking on | 3/3 | 3/3 | 361.2, 466.4, 504.6 s |
| Spark Qwen, thinking off | 0/3 | 0/3 | 66.8, 18.8, 14.9 s |

“Repair location” requires identifying that Leilon supplies the resonator while the machine is repaired in Neverwinter; spelling alone is insufficient. “Restoration scope” requires distinguishing escaping Margaster's repair claim from unrestricted restoration, including the separate Aletra lock/Beacon requirement. Generic uncertainty about success is not enough to demonstrate that distinction.

This focused score is narrower than the earlier full-document topic score. No-thinking run 3 questions the final sentence's optimism and notes repair uncertainty. That is a related concern and might receive partial credit under a broader historical-topic rubric, but it does **not** identify the contractual-versus-magical distinction or the remaining lock. It also treats “could still be won” as an assertion of victory, a questionable reading. We therefore report the specific mechanism test rather than claiming it found nothing related.

## Thinking-enabled findings

All three thinking responses identify the resonator's Leilon location separately from the machine's Neverwinter location, and all three explain the surviving magical lock. For example, run 1 says:

> Leilon is where the resonator/component must be obtained or inspected, not where the machine is restored.

Run 3 says:

> Step 1 does not beat Aletra’s lock; the machine remains locked until Thalivar’s Beacon is used.

All three also flag the coaching restriction and Leilon spelling. All recognize Bimbo as an approved alias, although runs 2 and 3 suggest optional canonical-name clarification. The output is not equivalent to approved edits: run 1's ownership rewrite still retains a machine claim, while its separate restoration finding catches the broader historical issue. Extra eligibility, manifest-definition, title and faction-ambiguity findings remain unadjudicated.

Runs 2 and 3 question the completed contract discovery because the supplied campaign state predates the session. They also invoke unplayed prep's intended doubt. Those concerns need transcript adjudication; the historical production workflow used that second step. Full context and thinking do not eliminate stale-state or prep-versus-play errors.

## No-thinking findings

Runs 1 and 2 detect coaching and Leilon spelling but omit both specific target distinctions. Run 1's proposed coaching rewrite explicitly keeps restoration “at Leilon,” reinforcing the location error.

Both also propose replacing Bimbo with Bimble despite the approved alias. They invent a narrower narrative-versus-dialogue exception to the preservation ruling. Run 2 presents an added “only as player dialogue/nickname” restriction inside an alleged quotation; the supplied ruling does not contain that restriction. These are adverse preservation/citation observations, not merely stylistic preferences.

Run 3 detects neither coaching nor spelling. It questions the completed discovery and raises general uncertainty about repair. It does not identify Neverwinter as the repair site, Aletra's surviving lock, or Thalivar's Beacon as the separate release step.

## Request integrity, tokens and latency

The original production replay's system and user messages are unchanged in all six requests. The two Qwen payloads differ **only** in `chat_template_kwargs.enable_thinking` (true/false). Both use dgxlib's registered 32,000 output-token allowance, native server sampling defaults, streaming, and one request at a time. No seed was pinned, no retries occurred, and no outputs were discarded. Thinking-on and thinking-off were run sequentially, without concurrent test requests.

| Condition / run | Prompt tokens | Cached prompt tokens | Completion tokens | Reported reasoning tokens |
|---|---:|---:|---:|---:|
| Thinking 1 | 134794 | 0 | 12231 | 10426 |
| Thinking 2 | 134794 | 134787 | 17813 | 15578 |
| Thinking 3 | 134794 | 134787 | 19619 | 16782 |
| No-thinking 1 | 134758 | 0 | 1034 | 0 |
| No-thinking 2 | 134758 | 134749 | 778 | 0 |
| No-thinking 3 | 134758 | 134749 | 588 | 0 |

The 36-token input difference is associated with the native thinking template, not changed source text. Every request fits the advertised limit with its output allowance and finishes normally with `stop`; none was length-truncated. The same prompt-token count is reported within each condition, and server usage confirms substantial prefix reuse in repeats. This verifies full submitted content and server accounting, not effective attention to every token.

Median latency was 466.4 seconds thinking versus 18.8 seconds no-thinking. Do not treat the approximately 25× ratio as universal: the median is dominated by warm repeats, conditions were not randomized, and external service load was not controlled. Cold first calls were 361.2 versus 66.8 seconds. Sol was tested once on another backend, so hardware, service and caching differences prevent a clean speed attribution to model size alone. Qwen thinking-on is not asserted equivalent to Sol medium reasoning.

## Conclusion and practical limits

For this paragraph, the locally served Qwen is a viable **candidate** for detecting the same two distinctions when it has the full production context and thinking enabled. Disabling thinking substantially reduced latency but lost those distinctions in all three samples and introduced alias-preservation errors. This supports retaining thinking for the next broader evaluation, not deploying either configuration as a proven replacement.

These results also show why reasoning conclusions are model-specific: raising Sol from medium to high did not fix the earlier excerpt-based misses, while enabling Qwen thinking with full production context made a large observed difference here. The evidence/prompt change and the model change remain separate experimental axes.

## Artifacts

- [Protocol](SPARK-PARAGRAPH-PROTOCOL.md)
- [Runner](spark-paragraph.py)
- [Per-run scores and timings](spark-results.json)
- [Production paragraph reconstruction](PRODUCTION-PARAGRAPH-RESULTS.md)
- Thinking archive: `/home/kostadis/data/decision-eval/phandalin-spark-paragraph-v1`
- No-thinking archive: `/home/kostadis/data/decision-eval/phandalin-spark-paragraph-nothink-v1`

Each archive retains original input, exact payload, live model-discovery receipt, streamed responses, final reports, usage/timing receipts, manual scoring, verification and SHA-256 manifest. Raw reasoning streams are retained for audit but were not used as substitutes for final-answer detections.
