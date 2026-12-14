# Luna medium with model-directed Mem0

**Luna missed the repair-location distinction in all three runs and caught the separate magical-lock distinction in two.** It finished the full search/review loop in 28–36 seconds, similar to Sol's 34–41 seconds on this task, but Sol caught both distinctions in all three trials.

| Model-directed Mem0 | Repair location | Separate lock | Both together | Explicit wrong-name challenge | Total time |
|---|---:|---:|---:|---:|---|
| Luna medium | 0/3 | 2/3 | 0/3 | 2/3 | 28–36 s |
| Sol medium | 3/3 | 3/3 | 3/3 | 2/3 | 34–41 s |
| Qwen thinking | 2/3 | 1/3 | 1/3 | 0/3 | 289–485 s |

All models were tested on the same already-selected paragraph, not a representative sample. These results favor Sol for this diagnostic case; they do not establish a general model ranking or overall report accuracy.

## Method

Used `gpt-6-luna` at explicitly requested medium reasoning for planning and final review, through the same Codex CLI transport as Sol. Same historical 152-record Mem0 index, paragraph, planner instructions, production review prompt, top4 results per query, at most three queries per round and three rounds. Follow-up planner history is serialized as role-tagged JSON; the final reviewer receives only selected exact evidence and the unchanged paragraph. No expected answers, analyst query edits or previous experimental outputs are supplied.

All three trials conducted two search rounds and then chose review at the third planner call. No retries or discarded results. Each completed four successful, nonempty model calls. The backend does not expose server finish reasons or token usage; no claims about server stop, measured tokens or financial cost are made.

| Run | Queries | Evidence records | Context words | Total seconds | Alias-protection record 107 retrieved |
|---|---:|---:|---:|---:|---|
| 1 | 5 | 13 | 7585 | 34.2 | No |
| 2 | 6 | 12 | 6980 | 36.4 | Yes |
| 3 | 6 | 13 | 7585 | 28.4 | Yes |

## What happened

All runs caught coaching restrictions and Leilon spelling, but spelling alone does not count as detecting that Leilon supplies the resonator while the machine stays at the Neverwinter repair site. None made that distinction in the final report.

Runs 1 and 3 explicitly explained that escaping Margaster's contractual claim does not remove Aletra's separate lock. Run 2 omitted that issue. Thus the entire pair of target distinctions was never caught together.

Runs 1 and 2 incorrectly proposed changing Bimbo to Bimble. Run 1 lacked the applicable preservation excerpt. Run 2 had it but invented a narrower exception: it said the protection applied to table dialogue rather than recap narration. The retrieved ruling does not support that restriction. This is an interpretation failure despite evidence availability, not just a retrieval miss. Run 3 did not explicitly flag the alias, though it used Bimble in its coaching discussion rather than explaining preservation.

All three questioned the played discovery using pre-session campaign state and unplayed prep. Production's subsequent transcript adjudication remains necessary. No proposed edits were applied. Other generated claims and citations were not exhaustively adjudicated; artifact verification does not establish their correctness.

## Verification and limits

Verified every model-authored action against executed queries, returned memories against the frozen source records, exact selected-evidence assembly, unchanged paragraph and review system, actual backend transport, explicit Luna/medium logs, request/response hashes, and positive detection quotes. All 12 calls completed successfully. Mem0's optional spaCy/BM25 dependency warnings remain as in the earlier runs.

The same retrospective context reconstruction, selected-case bias, unrandomized execution, and three-sample limitations apply. Runtime includes backend/service effects and is not a clean model-size comparison. No Luna full-context baseline was run, so we cannot attribute misses solely to the model rather than its chosen retrieval and interpretation.

## Artifacts

- [Protocol](LUNA-MEM0-PROTOCOL.md)
- [Runner](luna-agentic-mem0.py)
- [Backend helper](luna-mem0-step.py)
- [Verifier](verify-luna-mem0.py)
- [Per-run scores and timings](luna-mem0-results.json)
- [Sol comparison](SOL-MEM0-RESULTS.md)
- Archive: `/home/kostadis/data/decision-eval/phandalin-luna-mem0-v1`

No campaign files, production memories, or services changed.
