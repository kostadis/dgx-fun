# Two-pass Mem0 consistency review

Authorized experiment, December 2, 2026. Ten frozen documents from consistency-precedence-v1, unchanged explicit memories and source context. No production or campaign edits.

Three measured outputs per session:
- fresh_combined: exact prior combined precedence + exhaustive coverage request, rerun once;
- discovery: same precedence-only system and raw document/context, with no appended Mem0 entries; one whole-document error-finding call;
- filtered: a second call receives discovery candidates, full original context, and every session-scoped Mem0 entry. It decides keep/suppress/uncertain for every candidate. Uncertain candidates remain visible. No new candidates or rewritten corrections are permitted; final report is deterministically assembled from original candidates.

First-pass supporting context may itself contain rulings; we remove only the appended Mem0 evidence, not source context. Filtering uses scoped GM precedence, requires exact evidence for suppression, and cannot suppress merely because memory lacks support. It accounts for candidates rather than every stored ruling. This tests a two-call workflow against one call, not equal compute, and cannot isolate reasoning effort from decomposition.

Read actual Mem0 get_all from the existing Qdrant collections and verify every ID/text against frozen entries. Preserve unchanged targets, requests, raw responses, candidate mappings, filter decisions and receipts. No new embedding calls or rule edits. Use existing authorized gpt-6.1-sol medium backend, one attempt per call; never select a rerun based on outcome. Capture malformed output as failure rather than silently improving it.

Evaluate only after generation against frozen 15 approved-correction and 64 rejected-topic labels. Score all three outputs with exact quotations, then manually review. Report candidate recall, retention/loss through filtering, and historical rejected-topic suppression; unmatched findings remain unadjudicated. Detection does not imply correct remedy. Compare fresh_combined primarily; prior results are secondary context. Same ten development documents, one trial per condition, no held-out or statistical claim.
