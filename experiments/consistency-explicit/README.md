# Explicit historical ruling experiment

Whole-document replay of Chapters 36–40, 70, 72–74 and 76. Protocol: [PROTOCOL.md](PROTOCOL.md).

Private artifacts are in `/tmp/consistency-explicit-v1` during execution. Original snapshots and controls remain under `/tmp/consistency-ten`, `/tmp/consistency-full-replay`, and `/tmp/consistency-agentic*`. Chapter 71 is excluded for unresolved snapshot provenance.

- `normalize.py`: rewrite only historical indexed records, without target or scoring labels. Require every original record to be represented and every evidence excerpt to be an exact source substring. Review scope, approval status and semantics before writing `normalization-reviewed.json`. Sparse records remain explicitly incomplete. Manual normalization corrections are recorded with before/after text.
- `replay.py`: use unchanged original checker commands with replacement memory files; preserve target-only queries, retrieval settings, model and reasoning effort. Run TF-IDF, fixed Mem0, all rules and unchanged adaptive Mem0. Fill missing original adaptive controls. Completed runs have receipts; target hashes must remain unchanged.
- `score.py`: separately compare reports to later historical Stage 1 decisions. Require an exact report quote for every claimed match and a complete arm-by-label matrix. This is model-assisted matching, followed by manual review into `score-reviewed.json`.
- `summarize.py`: count findings from report bodies and aggregate reviewed labels. Historical rejected-topic matches are label counts, not necessarily distinct report findings; overlapping topics can match the same finding. Unmatched findings remain unadjudicated, not automatically true or false.
- `status.py`: inspect saved completion receipts.

This is a single-run retrospective experiment. Both atomic splitting and wording change. Retrieved context size changes, and normalization makes records longer. Existing campaign context is unchanged, so some original ruling information may already appear there. The known Eldeth example informed this experiment and is not a blind test. Historical accepted corrections form an incomplete detection panel; they do not establish general recall or precision. A correct detection is not necessarily a correct proposed replacement.

Providers: existing Codex subscription backend (`gpt-6.1-sol`, medium) for normalization/checking/scoring; local Mem0/Qdrant using the explicitly authorized Ollama embedding endpoint `192.168.56.1:11434`, `qwen3-embedding:0.6b`. No Mem0 cloud service, production deployment, campaign edits or provider fallback.
