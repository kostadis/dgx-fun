# Section-by-section consistency verification: results

Completed December 1, 2026 (America/Los_Angeles).

Smaller-section verification caught **5 of 15 known corrections**, compared with **2 of 15** for whole-document verification. Both repeated **6 of 64 historically rejected challenges**. This is a modest improvement in detection on this development set, with substantial remaining misses; it does not establish production readiness.

| Measure | Whole document | Sections |
|---|---:|---:|
| Known corrections detected | 2/15 | 5/15 |
| Historically rejected challenges repeated | 6/64 | 6/64 |
| Raw candidate findings | 25 | 45 |
| Final findings, including cross-section findings | 17 | 33 |
| Paragraphs accounted for | 1,468/1,468 | 1,463/1,468 |
| Paragraphs marked unresolved | 568 | 712 |
| Median input words per checking call | 19,104 | 3,572 |

These are topic-level historical matches, not a precision estimate. Many additional findings are outside the historical panel and remain unadjudicated. Detecting one occurrence counts as detecting the topic; it does not certify a complete repair of all occurrences. The five omitted paragraph checks remain failures in the section condition.

## What improved

Both conditions caught the gambler's bone transcription error in Chapter 72 and the over-specific description of Eldeth's historical warnings in Chapter 74.

Sections additionally caught:

- Chapter 72: Philemon catalogues sentient artifacts, rather than sentient beings.
- Chapter 74: the pale material comes from the runner's cough, rather than rising with shaft air.
- Chapter 76: the campsite quotation garbles fire ring and bedrolls as fire rain and bedroads.

For Chapter 74, the relevant local passage received the exact runner staging alongside the erroneous target. Whole review had the same source in its pooled evidence but missed this issue. That is a concrete example consistent with an advantage from local focus, although one run does not establish causation.

## What remained missed

Both conditions missed the two Chapter 38 corrections (Senni's civilian role and DM/GM), all three Chapter 39 garbled phrases, all four Chapter 70 corrections (door conditions, fear attribution, hall of stone, qualified Vecna authorship), and Chapter 72's book sequence. Whole review additionally missed the three improvements listed above.

The Hall of Stone example is particularly informative: a local passage had source wording “a hall of stone” but marked the prophecy supported without flagging the capitalization. Smaller context did not force attention to that detail. For Chapter 39, the exact corrected phrases were not found in the frozen source corpus, so a missed exact replacement cannot automatically be attributed to attention alone. The model could still have flagged suspicious wording for review.

A paragraph-level check can summarize its main event as supported while overlooking a wrong name, phrase or attribution inside it. This experiment does not enforce separate verification of every atomic claim. Unresolved checks stay in the ledger; they do not automatically become correction cards.

## Method and interpretation

Ten frozen historical documents, 1,468 paragraph units, 101 passages. The model was gpt-6.1-sol with medium reasoning through the existing Codex backend. **Clef was not used.** Mem0 retrieved eight relevant explicit rulings per passage using the existing Ollama embedding endpoint at 192.168.56.1:11434. A separate deterministic lexical search retrieved source excerpts. This endpoint is not identified here as Spark 1 or Spark 2.

Whole review received the entire target and union of all selected evidence. Each section review received its own target passage, relevant evidence packet, and nearby context. Thus “same evidence pool” does not mean identical evidence in every call. The 3,572 versus 19,104 word medians include supporting sources, rulings and serialized metadata, not only the text being checked. Local target passages were approximately 750 words maximum, with one intact 800-word paragraph.

There were 131 completed checker calls: 101 local checks, 10 whole checks and 20 reconciliation calls. Reconciliation grouped candidates without deleting their original statements and used compact review ledgers to identify cross-unit contradictions. It did not reread the full source corpus. This comparison changes evidence organization and compute as well as input size; it is not an equal-compute or pure context-length test. Both arms use the new verification prompt, so earlier discovery experiments are not matched controls.

## Reliability and scoring

Mechanical verification passed for frozen inputs, target/source offsets, retrieval records, matched pooled evidence, request/response hashes, preservation of findings through reconciliation, and exact quotes used in manual scoring. This verifies experiment integrity, not the correctness of model judgments.

Model compliance failures were preserved:

- Whole: two inexact paragraph quotes and two inexact issue-evidence quotations.
- Sections: three inexact paragraph quotes, six inexact issue-evidence quotations, and one response omitting five required paragraphs.

The initial strict runner stopped four document jobs on these compliance errors. Recovery reused their saved responses, recorded errors, and completed pending calls without regenerating failed responses or changing prompts. No outcome-selected reruns were performed.

Seven automated scoring responses were generated. The scoring watcher reached its two-hour deadline before the final three documents were ready. Automatic approval review rejected restarting the external scorer because it could not establish payload/destination authorization. All ten pairs have manually reviewed scores; the final three were scored directly from saved reports and frozen labels without an additional external scoring call.

Scope decisions are recorded in each score-reviewed.json. In particular, Chapter 70's new chronology concern is distinct from the historical mechanics objection about escaping a grapple; Chapter 40's uncertainty about nonviolent death is distinct from importing a heart-attack cause. Unmatched findings are not automatically counted as correct or incorrect. Chapter 72's repeated challenge to Khell-Vire predicting Jimjar's return does count against its played-return ruling.

## Per-document historical matches

| Chapter | Whole corrections | Section corrections | Whole rejected challenges | Section rejected challenges |
|---|---:|---:|---:|---:|
| 36 | 0 | 0 | 0 | 0 |
| 37 | 0 | 0 | 2 | 1 |
| 38 | 0 | 0 | 1 | 1 |
| 39 | 0 | 0 | 0 | 0 |
| 40 | 0 | 0 | 1 | 1 |
| 70 | 0 | 0 | 1 | 1 |
| 72 | 1 | 2 | 1 | 2 |
| 73 | 0 | 0 | 0 | 0 |
| 74 | 1 | 2 | 0 | 0 |
| 76 | 0 | 1 | 0 | 0 |

The experiment supports continuing to investigate local verification, but the current paragraph-level checker still misses most known corrections. Equal rejected-topic counts do not mean equal total error rates: sections produce more unadjudicated findings and require more review.

No campaign documents, production pipeline, services or stored rulings were changed. Machine-readable totals are in results.json; full requests, outputs, evidence packets and manual scoring are preserved with the run artifacts.
