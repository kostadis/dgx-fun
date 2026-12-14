# Storm Giants checks applied to Phandalin Stage 0

First-pass pilot completed December 1, 2026 (America/Los_Angeles).

**The transferred procedures ran successfully, but did not improve detection on this document.** Both ordinary review and the Storm Giants checklist caught five of twelve historical correction topics in Phandalin Chapter 62. This is one complete Stage 0 document, not a campaign-wide result.

| Measure | Ordinary review | Storm Giants procedures |
|---|---:|---:|
| Historical correction topics caught | 5/12 | 5/12 |
| Formally rejected challenges repeated | 0/3 | 0/3 |
| Raw findings, including repetitions | 27 | 29 |
| Paragraph units accounted for | 57/57 | 57/57 |
| Required procedure entries returned | — | 70/70 |
| Exact target/evidence citation audit failures | 0 | 0 |

The 70 procedure entries are ten checks across seven passages: 63 marked checked, four not applicable, three insufficient evidence. These statuses establish checklist accounting, not exhaustive claim verification or correctness. Raw findings include repeated name corrections and are not unique problems. Unmatched findings remain unadjudicated; the zero in the rejected-topic panel is not a zero false-positive rate.

## What transferred

Ten portable procedures were abstracted from Storm Giants Stage 0 decisions in chapters 87–91:

1. Verify names and established titles against campaign-local records.
2. Verify actual actors, recipients and speakers rather than infer them from prominence or capabilities.
3. Check quoted wording, speaker boundaries, captions and out-of-game remarks.
4. Distinguish proposed or attempted actions from completed results.
5. Read through take-backs, reversals and later execution.
6. Preserve event order, recap boundaries, existing effects and time jumps.
7. Verify counts, totalizing claims, damage and resource depletion.
8. Preserve attribution, uncertainty and knowledge boundaries.
9. Verify exact roles, ownership, components, mechanisms and forms.
10. Use played evidence and scoped rulings over contradictory prep or later state.

Each rule has specific Storm Giants decision references in rules.json. These are analyst abstractions from approved/rejected history, not new universal GM rulings. Model inputs contained only the portable instructions and Phandalin evidence, not Storm Giants names or plot facts.

## Historical matches

Both caught:

- Lost surprise presented as established fact rather than a character's qualified interpretation. This is partial detection of s0-01; neither recovered its separate recap-framing correction.
- The clerk's name spelling (a-01).
- Coaching presented as confirmed permission rather than an unconfirmed proposal (s0-04).
- Leilon spelling (a-02).
- Indefinite protection attributed to the clerk rather than Valphine's interpretation (s0-09).

Both missed:

- The clerk's pronoun correction, while preserving the played imp portrayal (s0-03).
- Leilon as the source of a resonator rather than the asserted restoration site (s0-05).
- Limiting the contractual exception to the repair claim instead of whole-machine ownership or unrestricted restoration (s0-06).
- The unsupported unlimited-funding promise (s0-08).
- Collapse before wolf summoning (s0-10).
- The party going downstairs without an escort (s0-11).
- The missing false start in the drug-the-ink quotation (s0-18).

Detection is counted per historical topic, not per occurrence or complete repair. Proposed remedies remain subject to human review.

## What the misses tell us

The location and repair-ownership misses were not simply missing evidence. For target unit 11, the packet included the relevant historical transcript cue ranges. The transfer response nevertheless treated the ownership consequences as supported while discussing spelling and coaching. A broad requirement to check relations did not force a separate comparison of restoration location, component provenance, repair ownership and whole-machine ownership.

The relevant prior-review cues for the unlimited-funding and collapse-order issues were absent from the respective local packets. Those are retrieval limitations as well as review misses. Their absence does not prove no other supplied source could help. The independent transcript used to preserve the unidentified object was not part of the packet. A wider forward-reading or evidence-request step remains necessary when a rule cannot be settled.

For the ink quotation, the transfer check acknowledged wording after an omitted false start but raised no correction issue for that omission. Merely recognizing a detail in a check record is not detection in the correction report.

These observations support testing more concrete, claim-specific obligations and explicit follow-up for missing evidence. They do not establish that procedural transfer is ineffective in general; this trial transfers ten generalized procedures, not exact Phandalin correction rules, and has one sample per condition.

## Preservation audit beyond the three formal false-positive labels

Both methods proposed omitting the unidentified object at Valphine's feet. The historical n-13 note explicitly preserved it using an independent transcript. It was excluded from the three formal rejected labels because it was a note rather than a rejected finding. This is still an adverse preservation result and must not disappear behind the 0/3 headline.

The ordinary review also questioned the approved Bimbo alias; the procedure condition preserved it. That alias protection occurs in the rationale for a name correction, rather than a separate rejected-topic label. It is reported separately rather than silently expanding the scoring denominator after seeing outputs.

Neither method tried to deny the played NDA redaction, reject the Conjure Animals spectral-pack mechanics, or rewrite attributed demonic language—the three formal rejected topics. Narrowing the breadth of NDA redaction is a different concern. Questions about a separate fog spell are not the Conjure Animals label.

## Evidence and contamination handling

Chapter 62 was chosen because staged_review/stage0_before.md is explicitly recorded as its pre-review Stage 0 source. Its SHA-256 matched stage0_snapshot.json. It contains 3,702 whitespace-delimited words across 57 paragraph units, packed into seven passages. The two conditions received identical target, speaker map and evidence for each passage. The transfer condition additionally received ten required procedures and required one result per procedure. The same gpt-6.1-sol medium Codex backend and finding schema were used.

Evidence retrieval used deterministic lexical matching, with overlapping transcript windows containing cue IDs and surrounding dialogue, plus the prep set from the historical manifest and local identity references. It did not use correction labels to select windows. No Mem0 index was built or queried in this pilot; no Clef scoring was used. The rules were applied directly so retrieval of rules was not a confounding factor.

An initial 14-call pilot included the current party reference. Its outputs exposed Chapter 62 review-result leakage, including an explicit later grounding patch. Those outputs were preserved but excluded from all scored comparisons. A second matched 14-call comparison removed the entire current party reference and known-addition notes, plus text carrying Chapter 62/review-patch/post-session markers. Both arms were rerun on the same cleaned evidence; the original outputs were not selectively reused. Total completed calls: 28, of which 14 form the scored comparison.

This cleanup addresses the identified leakage, not a complete historical reconstruction of every reference file. Current corrected transcripts and current prep/glossary files were used; the original review manifest's prep selection was retained. Some canonical names and rulings already reflect prior corrections, as in the operational pipeline. The transcript itself includes approved corrections. It remains a retrospective first pass, not a strict temporal holdout. Limited Phandalin metadata and finding examples were inspected during data-availability checks; the portable rules were sourced only from Storm Giants records. No claim of preregistered blind evaluation is made.

## Verification and artifacts

Verified original target hash, reference-file hashes, rule provenance hashes, identical paired payloads, complete target-unit and procedure accounting, source IDs, exact target/evidence strings, and every request/response receipt. All findings were manually read and matched to historical decisions with exact supporting report quotations. The historical panel consists of nine approved source cards, two automatic spelling corrections, and one approved quote/tape carryback; three false-positive records are scored separately. Two historical notes are retained outside that panel.

- rules.json: portable procedures and Storm Giants decision provenance.
- results.json: audited totals and supplementary preservation findings.
- /home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1: scored requests, outputs, reports, labels and manual scoring.
- /home/kostadis/data/decision-eval/storm-to-phandalin-contaminated-v1: excluded initial outputs for auditability.

No campaign documents, production pipeline, registries, services or stored memories were edited. The first pass provides a reusable, provenance-linked checklist and a measured baseline; it does not yet justify deploying the checklist as an accuracy improvement.
