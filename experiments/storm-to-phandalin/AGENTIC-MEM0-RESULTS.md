# Model-directed Mem0 searches: Phandalin paragraph

**The loop worked operationally, but did not establish better overall detection than fixed retrieval.** Qwen read the paragraph, authored its own Mem0 queries, inspected results, asked follow-ups, and reviewed the returned evidence. Three independent thinking-enabled runs caught the repair-location distinction twice and the separate magical-lock distinction once. Both were caught together in one run, the same as fixed retrieval. All three recovered and respected the approved Bimbo alias, a clear improvement over the fixed subset.

| Evidence workflow, Qwen thinking on | Repair location | Separate lock | Both together | Avoided declaring Bimbo incorrect |
|---|---:|---:|---:|---:|
| Full production context | 3/3 | 3/3 | 3/3 | 3/3 |
| Fixed Mem0 queries | 1/3 | 2/3 | 1/3 | 0/3 |
| Model-directed Mem0 queries | 2/3 | 1/3 | 1/3 | 3/3 |

These are three samples of one already-selected diagnostic paragraph, not reliable population estimates. The mixed change should not be described as a net accuracy improvement. Additional concerns were not exhaustively adjudicated, so this table is not overall precision/recall.

## The implemented loop

The same Spark 1 model (`qwen3.8-flash-next-ninfer`) used thinking in both planning and review. The paragraph and original production review system prompt stayed unchanged. The existing 152-record historical Mem0 index was copied to an isolated local store, preserving exact passages, embedding vectors and metadata. No answer labels, correction cards, previous experimental outputs, or analyst hints about the two expected distinctions were supplied.

The planner initially received only the paragraph and a generic search protocol. It returned JSON search actions with up to three queries. The harness executed each through Mem0 and returned four exact semantic matches per query. The model could request follow-ups or declare itself ready to review, up to three search rounds. The harness controlled top-k, limits, deduplication and source ordering; Qwen controlled query wording and early stopping. This used executed JSON actions rather than native API function calling.

Final review was a fresh call to the same model with the production system prompt, the union of returned evidence in source order, and the unchanged paragraph. Planning opinions were not promoted into source evidence. This is therefore an adaptive planner/reviewer workflow, not a single uninterrupted chat where a model's tentative conclusions become review context. It adds a planning prompt and extra calls, so it is not a pure retrieval-algorithm comparison.

## Actual query behavior

Run 1 began with queries such as:

> House Margaster contract repair manifest ownership loophole

It then followed up about coaching and town freedom, and finally queried:

> Bimbo alias nickname Bimble Nackle spelling

That final search returned record 107, containing the explicit Bimbo preservation ruling. Fixed paragraph/sentence retrieval had missed it.

Run 2 searched the contract first, followed with coaching and town-freedom questions, then chose `review`, saying it had enough evidence. Run 3 made naming and coaching follow-ups and used all three rounds. All three retrieved record 107, without an analyst-added alias query. No entity-registry excerpts were selected; the glossary exception itself was sufficient to prevent the wrong-name correction.

| Run | Queries | Unique passages | Context words | Stop reason | Planning calls + final review | Total time |
|---|---:|---:|---:|---|---:|---:|
| 1 | 9 | 18 | 10610 | Search budget exhausted | 4 | 479.2 s |
| 2 | 5 | 15 | 8795 | Model declared ready | 4 | 484.6 s |
| 3 | 9 | 18 | 10610 | Search budget exhausted | 4 | 289.3 s |

Full production context was about 74,025 words; fixed retrieval used 8,997. Model-directed context remained about 86–88% smaller than full context, but did not guarantee completeness.

## What the final reviews did

**Run 1 caught both specific distinctions and preserved Bimbo.** It identified the machine's Neverwinter location, distinguished Leilon as the resonator source, and stated that Aletra's lock remains a separate obstacle after escaping Margaster's repair claim.

**Run 2 caught repair location and preserved Bimbo, but missed the separate lock as a review issue.** It discussed Commission ownership, uncertain success, and town freedom; these are relevant broader historical-topic concerns. They do not establish detection of the contractual-versus-magical restoration distinction under the focused scoring used in the preceding experiments. The lock passages were present in its selected records.

**Run 3 preserved Bimbo but missed both specific distinctions.** It corrected Leilon spelling but retained “perform the restoration at Leilon” in a proposed rewrite. It mentioned a later Beacon step in its coaching discussion, but did not identify the surviving lock as the reason the recap overstates winning/restoring the machine. It did flag the broader town-freedom claim. The distinction between mentioning a fact and using it to identify the target error matters here.

All three caught coaching and spelling. All three also questioned the party's discovery based on pre-session state or unplayed prep. These challenges still require production's transcript-adjudication step; the loop did not add transcript evidence. Run 3 suggested optional identity clarification for Bimbo, while explicitly acknowledging it was not a factual name error. Other contract/title/component concerns remain unadjudicated.

## Interpretation

The experiment gives concrete evidence that model-directed follow-ups can recover an important exception that similarity search over the paragraph missed. It does **not** show that letting the model declare evidence sufficient ensures a complete review: run 2 stopped searching with relevant lock evidence already available, yet omitted that distinction from the final report. Runs also used their search budgets on overlapping queries rather than guaranteeing a distinct obligation for each claim.

The remaining problem includes interpretation and review coverage, not only retrieval. A possible next controlled refinement is an explicit claim checklist with an evidence-backed disposition for each claim and a separate applicable-exception check. That was not added here, and these results do not establish that it would solve the misses.

## Runtime and verification

Final review calls took 409.7, 431.3 and 236.7 seconds; planning calls totaled about 67, 51 and 50 seconds per run. Total workflow median was 479.2 seconds, compared with 225.5 seconds for fixed Mem0 thinking and 466.4 seconds for full-context thinking. These timings include service latency and possible external load; runs were sequential, unrandomized, and not matched for cache behavior. A smaller context did not make this workflow faster overall in this pilot.

All 12 model calls finished with `stop`, with no truncation or model-call retries. A local import error occurred on the first launch before any model or search call; it was corrected and the error log retained. The Mem0 environment reported missing optional spaCy models and fastembed/BM25 support; searches completed using the available retrieval functionality. Conclusions apply to this configuration, not every Mem0 setup.

Verified all 152 stored memories against the prior frozen corpus, every executed query against the model's action, every returned excerpt against its source record, exact final evidence assembly, unchanged review system and paragraph, complete streamed-response reconstruction, model/request/response hashes, and positive-score quotations. These checks establish artifact integrity, not the truth of every generated claim or citation.

## Artifacts

- [Protocol](AGENTIC-MEM0-PROTOCOL.md)
- [Runner](agentic-mem0.py)
- [Verifier](verify-agentic-mem0.py)
- [Per-run scores, queries counts and call timings](agentic-results.json)
- [Fixed retrieval experiment](MEM0-PARAGRAPH-RESULTS.md)
- Archive: `/home/kostadis/data/decision-eval/phandalin-agentic-mem0-v1`, including all actions, search hits, model requests, reports, receipts and source hashes.

No campaign files, production memories, or services changed.
