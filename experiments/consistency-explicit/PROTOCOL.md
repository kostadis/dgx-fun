# Explicit-ruling full replay

Requested December 2, 2026. Experimental replay, no campaign or service changes.

Use the nine valid frozen sessions from the ten-session batch and Chapter 76 pilot. Chapter 71 stays excluded. Preserve model (gpt-6.1-sol, medium), complete target and context, retrieval queries/top-k, and adaptive turn budget. Reuse saved original reports as historical controls; these are single-run comparisons, not variance-controlled estimates.

Normalize only the previously indexed historical records, without target text or later adjudication labels. Split independent constraints; preserve scope, uncertainty, and approval status. Proposed or pending changes must not become approved canon. Every explicit rule carries its original record ID, source, and exact evidence excerpt. Retain records that cannot support a rule as non-actionable evidence. Review normalization before checker execution.

Run explicit TF-IDF, fixed Mem0, all-rulings, and adaptive Mem0 on every eligible session. Complete missing original adaptive controls. Do not add a focused-rule audit instruction: this run tests memory packaging within the whole-document task. Keep original campaign context unchanged, including any original rulings already present there. Use fresh local Qdrant indexes and the existing authorized Ollama embedding endpoint. No external Mem0 service.

Report completed runs, source coverage, exact-evidence validation, findings counts, known correction detection, historical rejected-topic recurrence, and unresolved findings separately. Later decisions may be read only for scoring. Known Chapter 74 diagnosis makes that case a development example, not a blind test. Snapshot provenance and incomplete historical labels remain limitations.
