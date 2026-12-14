# Two-pass consistency experiment

Experimental comparison of independent discrepancy discovery followed by Mem0 ruling review, versus a fresh run of the prior combined one-pass checker. See [PROTOCOL.md](PROTOCOL.md).

Completed results: [RESULTS.md](RESULTS.md) and [results.json](results.json). Two-pass review detected 9/15 known corrections and repeated 21 rejected topics, versus 6/15 and 12 in the fresh one-pass comparison. The filter retained every known correction found during discovery, but the workflow still missed six corrections and generated more repeat challenges.

`run.py` uses the ten frozen inputs from `/tmp/consistency-precedence-v1`, reads and verifies the 537 existing Mem0 entries from `/tmp/consistency-explicit-v1` Qdrant collections, and performs three calls per session: fresh combined, discovery, filter. It uses the existing `experiments/consistency-agentic/model_step.py` backend (gpt-6.1-sol, medium). No new embeddings or index writes are requested.

The first pass receives original document/context without the appended memory entries. The second pass receives every stored session entry and adjudicates each original candidate. Its output cannot create or rewrite findings. Suppressed candidates require exact evidence; uncertain candidates remain in the retained report and are separately identified in `filter-response.json`. These are experimental reports, not approved edits.

`score.py` scores three outputs against the prior frozen historical panel, after generation. Manual reviews are saved as `score-reviewed.json`; `verify.py` checks input integrity, Mem0 equality, response receipts, filtering as an exact candidate subset, evidence quotations, scoring completeness and label retention. `status.py` displays progress.

Working artifacts: `/tmp/consistency-two-pass-v1`. Private archive destination: `/home/kostadis/data/decision-eval/consistency-two-pass-v1`. Scripts assume the original local paths and environments; restoring prior frozen experiments is necessary to reproduce verification. Existing responses are reused without regeneration. Use a new output directory for a new trial.

One validation implementation was corrected during the run: evidence may quote original context while also citing a memory ID in the rationale. The original validator incorrectly required such a quote to occur in the cited memory. The correction accepts an exact quote from either allowed source, as specified by the unchanged prompt. Original model responses were preserved; this did not trigger a model rerun.
