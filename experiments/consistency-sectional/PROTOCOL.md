# Section-by-section verification experiment

Authorized experimental spike, December 1, 2026 (America/Los_Angeles).

Compare whole-target verification with local passage verification on the same ten frozen documents. Same model (gpt-6.1-sol medium), explicit ruling text and approved source corpus. No campaign or production edits. No held-out or statistical claim.

Partition target into exact paragraph units and pack adjacent units into passages of at most approximately 750 words, retaining heading paths and nearby context. Oversized paragraphs remain intact and are reported. Every target paragraph must receive a check; this proves accounting, not correct interpretation or exhaustive atomic-claim extraction.

For each passage retrieve eight Mem0 entries by semantic search of its exact text. Retrieve original-context source paragraphs deterministically using lexical relevance: top eight for the passage plus top two for each target paragraph, capped at twenty. Preserve source offsets and heading paths. Source paragraphs longer than 350 words are split on line boundaries where possible, with exact offsets. Source retrieval is not model-driven.

Whole and local conditions receive the identical pooled source/memory evidence across the session. Whole receives all target units and the union of all packets. Each local call receives only its passage, nearby context and its packet. Thus this is a direct test of local versus pooled review organization with matched available evidence, not a pure target-length or equal-compute experiment. Local evidence routing and additional calls are part of the treatment. Neither arm gets hidden historical labels or outcome-specific hints. Earlier whole-context runs are secondary context only.

Checker output: one accounting check per unit with a short claim summary, exact representative quote and supported/disputed/unresolved/nonfactual status; separate candidate issues with exact target and evidence quotes and source/memory IDs. Lack of retrieval support is uncertainty, not automatic error. Preserve scoped GM precedence. Verify quotations and IDs mechanically.

After each arm, a reconciliation call receives compact check records and candidate issues, not the full document or corpus. It partitions all candidates into duplicate groups without discarding any, and may flag cross-unit contradictions only with exact ledger quotes. Render grouped findings deterministically using original candidate text. Preserve raw and reconciled reports. Reconciliation is not a new source-reading pass.

Use frozen 15 approved-correction / 64 rejected-topic labels only after generation. Score whole-final and section-final, with exact report quotes and manual review. Inspect whether each known miss lacked evidence, was missed locally, or was lost in reconciliation. Report call counts, paragraph coverage, input sizes, duplicates and uncertainty. Do not interpret perfect coverage accounting as perfect review.

Compliance failures (missing checks or inexact quotations) are recorded separately and preserved in raw outputs, not repaired by regenerating a model response. Completion means the experiment ran, not that every model response met every requirement. Historical detection scores do not certify evidence accuracy.
