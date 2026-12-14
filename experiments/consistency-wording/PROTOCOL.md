# Broader wording-check replay

User-authorized experimental follow-up to the Hall of Stone diagnostic, December 1, 2026.

Replay all 101 frozen local passage requests across ten documents, changing only the system instruction to the exact detailed wording instruction already tested. Model remains gpt-6.1-sol medium through the existing Codex backend. Evidence, targets, memory retrieval, response schema, and reconciliation remain unchanged. Clef is not involved. There are 101 checking calls plus ten reconciliation calls. No campaign or production edits.

Reuse the previously completed section condition as the baseline (5/15 known corrections, six repeated rejected topics). This is an exploratory before/after comparison, not a randomized concurrent replicated trial. The prompt was developed on Hall of Stone in this same dataset; report results both including and excluding that topic. Do not infer generalization to unseen documents.

Score final reports manually against the frozen 15 approved correction and 64 rejected-topic labels. Preserve exact quotations and topic-scope notes. Count recovered and lost corrections and new/resolved historical false-positive topics. Report total findings separately: unlabelled findings are unadjudicated, not automatically correct or incorrect. Preserve accounting and citation failures without regenerating outputs. Reconciliation may group findings but cannot discard their original text.

Requests and their paired baseline hashes are frozen before execution. Existing responses are reused on recovery; no outcome-selected retries. Final verification must check unchanged payload/schema, exact added instruction, source/request/response hashes, candidate preservation, accounting audits and exact manual-score quotations.
