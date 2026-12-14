# Explicit rulings: full consistency-memory replay

Completed December 2, 2026. Making the historical rulings explicit improved detection when all rules were supplied, but did not improve either Mem0 workflow in this single-run comparison. No campaign documents or production services were changed.

## What ran

Ten complete frozen documents: Chapters 36–40, 70, 72–74 and 76. Chapter 71 remains excluded for unresolved historical provenance. Rewrote 226 original records into 537 scoped entries, including non-actionable administrative and incomplete records. Every source record is represented; every evidence excerpt matches its source exactly. Five wording/status interpretations were corrected during review before their checker runs.

Ran explicit TF-IDF, fixed Mem0, all-rulings, and adaptive Mem0 for each session: 40 new whole-document checks. Added six missing original adaptive controls, and reused four existing adaptive controls plus saved baseline/fixed-retrieval/all-rulings reports. Model: gpt-6.1-sol, medium. Same complete targets and context, original fixed queries and top-three retrieval, and unchanged eight-turn adaptive loop. The original and explicit adaptive input captures match exactly for all ten sessions. No focused Eldeth-only instruction was added.

Mem0 used local Qdrant and Qwen embeddings at the authorized 192.168.56.1:11434 endpoint. Codex performed rewriting, consistency checking, and evidence-linked scoring. The embedding endpoint is not assumed to be Spark 1 or Spark 2.

## Results

The historical panel contains 15 approved corrections (14 substantive and one editorial DM→GM change) and 64 rejected topics. These are incomplete historical labels, not general recall or precision. Known-error detection does not guarantee a correct proposed remedy. Rejected-topic matches count labels; overlapping topics can occur in the same finding. Unmatched findings remain unadjudicated.

| Method | Total findings | Known corrections detected | Repeated rejected-topic matches |
| --- | ---: | ---: | ---: |
| No added memory | 80 | 11/15 | 32 |
| Original TF-IDF | 51 | 8/15 | 19 |
| Explicit TF-IDF | 56 | 8/15 | 17 |
| Original fixed Mem0 | 59 | 9/15 | 22 |
| Explicit fixed Mem0 | 62 | 7/15 | 25 |
| Original all-rulings | 54 | 5/15 | 24 |
| Explicit all-rulings | 60 | 9/15 | 22 |
| Original adaptive Mem0 | 47 | 10/15 | 17 |
| Explicit adaptive Mem0 | 53 | 9/15 | 22 |

## Why explicit wording alone was insufficient

### The Eldeth case: retrieval coverage remains a problem

The original all-rulings check missed both historical Chapter 74 corrections. Supplying all explicit rules caught both: Eldeth’s earlier warnings must remain broad, and pale material comes from the runner’s cough rather than the shaft air.

Fixed Mem0 changed which error it caught: the original caught the pale-material issue; the explicit version caught the warning issue. Both caught one of two. The explicit warning entry itself was not selected in the fixed run; broad-warning information also exists in unchanged campaign context, so this detection cannot be attributed solely to retrieving the new entry.

Adaptive Mem0 still caught only the pale-material issue. Its queries explicitly mentioned Eldeth and broad warnings, but rule 127 was never returned or read. This demonstrates missing rule coverage in this run; it does not establish that every retrieval miss has the same cause. Full details: `2026-10-26-chapter_74/warning-coverage.json` and the saved trace.

### The Nomi case: a system instruction overrides the ruling

The checker system prompt says the entity registry is the highest-trust source and wins over any other context document. The explicit memory says to use Nomi Pathshutter and treat Naomi as registry drift. The adaptive checker read that exact rule, then explicitly called it lower-trust and recommended changing Nomi to Naomi anyway. All nine conditions repeated this historical rejected spelling correction. This is an observed authority conflict, not an inferred retrieval failure. Evidence: the Chapter 39 `authority-conflict-evidence.json`.

### Some useful information is absent from the indexed records

Several records contain only a verdict, an ID, or an unresolved issue description. Chapter 72, for example, has only two indexed records: a proposed registry name and a descriptive-heading ruling. Rewriting those cannot add its missing substantive decisions. We retained their limitations instead of adding facts from later review labels. The original campaign context may contain additional rulings, but that does not make them available as explicit indexed entries.

## Interpretation

Use explicit scoped rulings as a representation improvement, but this experiment does not justify adopting the current Mem0 checker as an accuracy upgrade. The next controlled changes would be to define how approved, scoped GM rulings override stale registry/prep facts, and to require coverage of applicable rulings rather than assuming semantic top-three retrieval will provide them. Those changes were not implemented or tested here.

Splitting records also changes retrieval granularity: a top-three search over short rules exposes fewer bundled facts than a top-three search over long sections. Normalization therefore changes both wording and packaging, not just grammar. Approval status and temporal scope were preserved, with sparse and contradictory historical records left explicit rather than silently reconciled.

This is a retrospective, one-run-per-condition comparison with reused controls, no variance estimates, incomplete labels, and imperfect pre-manifest snapshot provenance. Chapter 74 was a known development example, and its vague keep-broad entry was manually expanded to a general prohibition on unsupported specificity. It is not a blind result. Scoring was model-assisted, exact-quote validated, and manually reviewed; it is not an independent human adjudication of every newly reported issue.

## Per-session known-correction detection

| Chapter | Known panel | Baseline | Original fixed Mem0 | Explicit fixed Mem0 | Original adaptive | Explicit adaptive | Original all | Explicit all |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 38 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 39 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 2 |
| 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 70 | 4 | 3 | 2 | 0 | 3 | 2 | 1 | 2 |
| 72 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 73 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 74 | 2 | 2 | 1 | 1 | 1 | 1 | 0 | 2 |
| 76 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |

## Saved evidence

Private archive: `/home/kostadis/data/decision-eval/consistency-explicit-v1/`. It contains explicit rulings and original evidence, full prompts/responses, retrieval selections and adaptive traces, original reports, frozen targets, historical scoring labels, exact matched quotations, manual review notes, and verification receipts. Qdrant indexes are regenerable from the saved records. Repository scripts and the protocol are alongside this report.
