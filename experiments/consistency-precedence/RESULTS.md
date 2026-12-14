# Mem0: ruling precedence and coverage

December 2, 2026. Forty fresh checks across ten frozen campaign documents.

Giving approved, scoped GM rulings priority helped. Combining that priority with complete coverage of stored rulings reduced repeated historical mistakes substantially, but also missed two valid corrections found by the control. The combined workflow is promising for avoiding repeat review; this experiment does not justify replacing the checker with it yet.

| Condition | Known corrections detected, out of 15 | Repeated rejected topics, out of 64 | Report findings |
|---|---:|---:|---:|
| Explicit wording + existing Mem0 selection and trust policy | 11 | 25 | 63 |
| Add ruling precedence | 11 | 20 | 45 |
| Add complete stored-rule coverage and accounting | 8 | 19 | 43 |
| Add both precedence and coverage | 9 | 10 | 31 |

Precedence alone reduced repeated rejected-topic matches by **20%**, retaining the same eleven correction detections. Both changes reduced those matches by **60%**, but correction detection fell from **11/15 to 9/15**. Total report findings fell from 63 to 31; that is not itself evidence of improved accuracy.

These are counts on an incomplete historical label panel, not overall precision or false-positive rates. Multiple labels can match one finding. Unmatched findings remain unadjudicated. Detecting an error does not guarantee that the suggested remedy is correct.

## What we tested

All four conditions used the **same explicit wording** from the previous experiment: 537 entries derived from 226 original records. This test isolates two additional workflow changes; it does not independently retest raw versus explicit wording.

- **Precedence:** approved GM rulings and played adjudications outrank conflicting registry or prep within the session, entity, topic and time they actually settle. Pending proposals and vague approvals do not qualify. A local utterance does not automatically change a character's permanent identity.
- **Coverage:** read every stored entry for the session through Mem0 `get_all`, verify its ID and text, and require each entry to be classified as complied with, violated, inapplicable or uncertain. Every reported rule violation must quote the target exactly. The checker must still search for unrelated errors.

The fixed-selection conditions supplied 90 entries across ten sessions; coverage supplied all 537. This tests exhaustive enumeration plus an accounting requirement, not better semantic search. It cannot separate the benefit of additional evidence from the checklist itself. The previous adaptive search loop was not used.

Each condition made one full-document call to the existing authorized Codex backend, `gpt-6.1-sol`, medium reasoning, with the same output schema and frozen document/context. There were no retries to select a better result. Longer evidence and accounting change the work performed; this is not an equal-token or speed benchmark. No new embedding calls, index rebuilds, production changes, or campaign edits were needed.

## What the cases show

**Nomi Pathshutter, Chapter 39: both changes mattered.** The fixed selection omitted the two Nomi approval entries, so changing precedence alone still produced the wrong Naomi correction. Coverage alone supplied entries 2 and 18, but its report explicitly said the registry wins and still proposed Naomi. With both changes, those entries were marked compliant and the name was left alone. All four conditions still detected the three quotation garbles in that chapter.

**Eldeth, Chapter 74: complete accounting did not ensure complete error detection.** Every condition caught the narrowing of her broad prior warnings into specific fungal predictions. Both coverage conditions explicitly had entry 127 available. However, both missed the separate error that moved pale material from the runner's cough into shaft air; the control and precedence-only conditions found it. Finding Eldeth's warning error is therefore not an incremental win over this fresh control, even though a previous adaptive run missed it.

**Chapter 72: complete retrieval cannot repair an incomplete index.** The frozen index contains only two entries, omitting several substantive rulings. All four conditions again challenged Daz's simulacrum credit, the modrons' neutrality description, the cold forge, and Tadric telling Sylvira. The coverage conditions read everything stored, but that was not everything the GM had decided.

**Chapter 70: fewer repeat challenges came with a missed correction.** Both changes eliminated some rejected concerns, but missed the incorrect attribution of the fear effect to Dawnbringer, which the control and precedence-only reports detected. All four still challenged the approved priest-role language and magical attacks on the door. Merely promoting something described as an approved ruling does not ensure that the supplied record captures the latest applicable adjudication.

**Chapters 36 and 37:** the combined condition repeated none of their eleven rejected-topic labels. Chapter 37 still produced a cemetery finding outside the panel; Chapter 36 produced no findings. Neither result proves those documents error-free.

The combined condition missed six of the fifteen known corrections: Senni's civilian leadership and DM-to-GM labeling in Chapter 38; the fear-effect source and Vecna-authorship qualification in Chapter 70; Philemon's artifact specialty in Chapter 72; and the pale-material correction in Chapter 74. Four of these were also missed by the control.

## Per-session results

Each cell is **known corrections detected / repeated rejected-topic matches**. Chapters with zero known corrections in the panel cannot measure correction recall.

| Chapter | Available labels: corrections / rejected | Control | Precedence | Coverage | Both |
|---|---:|---:|---:|---:|---:|
| 36 | 0 / 5 | 0 / 3 | 0 / 2 | 0 / 2 | 0 / 0 |
| 37 | 0 / 6 | 0 / 2 | 0 / 2 | 0 / 2 | 0 / 0 |
| 38 | 2 / 5 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 |
| 39 | 3 / 8 | 3 / 2 | 3 / 2 | 3 / 1 | 3 / 0 |
| 40 | 0 / 6 | 0 / 4 | 0 / 3 | 0 / 4 | 0 / 3 |
| 70 | 4 / 13 | 3 / 5 | 3 / 2 | 1 / 2 | 2 / 2 |
| 72 | 3 / 9 | 2 / 4 | 2 / 4 | 2 / 6 | 2 / 4 |
| 73 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 74 | 2 / 4 | 2 / 2 | 2 / 3 | 1 / 1 | 1 / 0 |
| 76 | 1 / 7 | 1 / 2 | 1 / 1 | 1 / 0 | 1 / 0 |

## Interpretation and limits

The best observed balance was **precedence alone**: fewer repeated rejected topics with no lost correction detections. Combining it with complete coverage produced the strongest reduction in repeated challenges, but the lost corrections need attention before adoption.

The evidence supports three separate requirements: capture the actual applicable ruling, make it available to the checker, and give it the right authority. Explicit wording helps express a ruling; it cannot supply missing content or settle conflicting history by itself. Coverage of stored entries is different from coverage of all historical decisions.

A sensible next test would audit ingestion of missing/superseding rulings and separate the ruling-compliance pass from an independent error-finding pass, then measure whether that preserves the reduced repeat challenges without losing valid corrections. That follow-up has not been run here.

This was one run per condition on ten previously studied documents, including known development examples Nomi and Eldeth. There are no repeated trials, held-out validation or confidence intervals. Chapter 71 remains excluded because of snapshot provenance. No direct comparison with old adaptive runs is presented as a matched treatment effect.

## Evidence and verification

The historical 15-correction/64-rejection panel was introduced only after report generation. Model-assisted matching produced 316 arm/label decisions with exact report quotes; all ten scoring matrices and all forty reports were manually reviewed. Manual review corrected four missed Chapter 70 priest-role matches. Scope distinctions are documented in each `score-reviewed.json`.

`verify.py` checks all forty completion receipts, unchanged frozen inputs and rules, Mem0 read-back equality, paired prompt inputs, common schemas, complete coverage partitions, exact target quotes for violations, and reviewed scoring evidence. A valid partition proves accounting, not correct interpretation. The scoring panel also does not measure prose quality; for example, the Chapter 74 precedence-only report contains visibly repetitive identity evidence.

- [Protocol](PROTOCOL.md)
- [Machine-readable results](results.json)
- [Runner and usage](README.md)
- Full private evidence archive: `/home/kostadis/data/decision-eval/consistency-precedence-v1`

The archive contains frozen inputs and entries, actual Mem0 enumeration, all requests/responses/reports and receipts, original and reviewed scoring, runner sources, and a SHA-256 manifest. No campaign documents were modified.
