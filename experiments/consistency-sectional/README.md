# Section-by-section consistency verification

Experimental comparison of whole-document and local verification with matched pooled evidence. [Protocol](PROTOCOL.md). Completed results: [RESULTS.md](RESULTS.md).

The runner partitions ten frozen targets into exact paragraph units and 101 passages, then retrieves eight semantic Mem0 hits and up to twenty lexical source excerpts per passage. Both arms have the same evidence pool; the whole arm sees its union, while local calls receive relevant packets and neighboring target context. Local work is sequential within each document. A reconciliation call for each arm operates on compact check ledgers and findings, grouping duplicates without deleting original candidate statements and checking quoted claims for cross-unit contradictions.

This changes evidence organization and number of calls, not only target length. It is not an equal-compute benchmark. No production code, service configuration, campaign documents or stored rulings are changed.

The 1,468 target paragraph units form 101 passages (maximum 800 target words; the one oversized paragraph is kept intact). Prepared user payloads have medians of 19,104 words for whole review and 3,572 for local review, including serialized metadata and evidence. These are approximate input-word counts, not token counts. Both conditions use the new verification prompt and retrieved source pool; earlier full-context discovery results are not matched controls.

Accounting is per paragraph, not exhaustive atomic-claim extraction. A paragraph may contain supported facts and unverified quotations. Unresolved checks are preserved in the ledger but do not automatically become proposed corrections. The historical scoring panel counts an issue only when the report actually flags that particular error.

Scripts:
- `run.py`: prepare retrieval and run paired conditions using the existing authorized model backend.
- `audit.py`: record missing paragraph checks and inexact model quotations without regenerating responses.
- `score.py`: match completed paired reports against frozen historical labels; manual review is separate.
- `verify.py`: validate artifacts, evidence matching, accounting, reconciliation and reviewed scores.
- `status.py`: display saved progress.

Use `/tmp/clef-mem0-venv/bin/python` for the runner/verifier and `/home/kostadis/.venvs/main/bin/python` for scoring. Scripts assume `/tmp/consistency-precedence-v1` frozen inputs and `/tmp/consistency-explicit-v1` Qdrant indexes; prior archives can restore them. Backend: existing `experiments/consistency-agentic/model_step.py`, gpt-6.1-sol medium. Existing responses are reused, never regenerated to improve an outcome.

Working artifacts: `/tmp/consistency-sectional-v1`. Archive destination: `/home/kostadis/data/decision-eval/consistency-sectional-v1`. All exact requests, responses, retrieval hits, offsets, audits and reviewed scoring are preserved.
