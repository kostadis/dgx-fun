# Broader wording-check replay: results

Completed December 1, 2026 (America/Los_Angeles). All 111 authorized calls completed: 101 passage checks and ten reconciliation calls. All ten final reports manually scored against the frozen historical panel.

**The added instruction did not improve total known-correction detection in this run.** It recovered Hall of Stone but lost Philemon's specialty. It avoided one previously rejected objection while producing substantially more findings for human review.

| Measure | Original section instruction | Added wording instruction |
|---|---:|---:|
| Known correction topics detected | 5/15 | 5/15 |
| Detected, excluding Hall of Stone | 5/14 | 4/14 |
| Previously rejected topics repeated | 6/64 | 5/64 |
| Raw candidate findings | 45 | 69 |
| Final findings including cross-unit findings | 33 | 54 |
| Paragraphs accounted for | 1,463/1,468 | 1,468/1,468 |
| Inexact issue-evidence quotes | 6 | 8 |
| Inexact paragraph-check quotes | 3 | 0 |

The 21 additional final findings are approximately a 64% increase in review items. This is not a false-positive rate: many findings fall outside the historical panel and remain unadjudicated. More findings could contain useful discoveries, unnecessary objections, or both. Topic detection also does not establish that every occurrence was found or that the proposed repair was complete.

## Changes in historical matches

- **Recovered:** Chapter 70 Hall of Stone. The full multi-paragraph passage now flags the move from “a hall of stone” to “the Hall of Stone.” This extends the focused result beyond an isolated paragraph, but the same case informed the instruction and is not independent validation.
- **Lost:** Chapter 72 Philemon's specialty. The old review flagged “sentient beings” versus “sentient artifacts.” The new review instead flags “a Lathanderite woman of the Dawn” versus “a woman of the dawn rites” in the same paragraph and does not propose the specialty correction. Its paragraph check is unresolved, not a detection of that error. This is an observed change in output, not proof of the model's internal attention mechanism.
- **Avoided:** Chapter 70's historically rejected priest-role objection.
- **Otherwise unchanged:** No other historical correction or rejected-topic match changed under the same conservative scoring scopes.

The retained valid corrections are the gambler's bone garble, broad historical warnings, runner's cough versus shaft air, and campsite fire ring/bedrolls garbling. The other ten known topics remain missed in this run, including Philemon.

## What this suggests

The targeted instruction helps detect the specific Hall of Stone distinction, but it is not a reliable general replacement for the original checker. The observed exchange of one detected error for another shows that a single paragraph check still does not enforce exhaustive claim coverage. The new checker also flags many additional differences involving titles, certainty, source conflicts and quotation details.

A separate factual check and wording-fidelity check is a hypothesis worth evaluating, with preserved findings and shared evidence. This experiment did not test that combination or establish that it would reduce noise. No production instruction was changed.

## Design and limits

All ten original targets, all 101 passage boundaries, all source excerpts and Mem0 memory packets were frozen. The exact same user payloads and response schemas were replayed on gpt-6.1-sol with medium reasoning through the Codex backend. Only the checker system instruction changed, using the exact generic addition from the Hall of Stone diagnostic. Reconciliation used the original instruction and schema. Clef was not used, and no new Mem0 retrieval or external scoring calls were performed.

The original section outputs were reused as the baseline. There was one new run per passage, not a randomized concurrent replicated experiment. Sampling variability remains an alternative explanation for individual changes. The prompt was developed on this same dataset, especially Hall of Stone; excluding that topic, known detection falls from 5/14 to 4/14. No claim of held-out improvement is justified.

The added instruction asks for individual claim and phrase comparison, including articles, capitalization, names, modifiers, attribution and certainty. The output schema still records one check per paragraph. It therefore does not enforce an explicit checklist for every factual claim, even when the paragraph is accounted for.

## Validation

Verification confirmed paired request hashes; identical targets, evidence payloads and schemas; the exact added instruction; response receipt hashes; preservation of every candidate's original statements through grouping; and exact quotations used in manual scoring. All 1,468 paragraphs received checks. Eight issue-evidence quotations were inexact, all in Chapter 72; these failures were recorded without regeneration. No outcomes were selected by retrying responses.

All ten reports were read alongside their frozen labels. Conservative scope decisions match the baseline: a grapple-ordering concern is distinct from a rules objection to escaping a grapple; uncertainty about nonviolent death is distinct from importing a heart-attack cause; Minor Illusion speaker ambiguity is distinct from a mechanics objection to lights; a conditional warning that adding an extra kill would break the count is not an assertion that the existing three-kill target is internally inconsistent. These decisions are recorded in each score-reviewed.json.

## Per-document scores

| Chapter | Original corrections | New corrections | Original rejected topics | New rejected topics | Original final findings | New final findings |
|---|---:|---:|---:|---:|---:|---:|
| 36 | 0 | 0 | 0 | 0 | 1 | 1 |
| 37 | 0 | 0 | 1 | 1 | 2 | 2 |
| 38 | 0 | 0 | 1 | 1 | 2 | 6 |
| 39 | 0 | 0 | 0 | 0 | 2 | 5 |
| 40 | 0 | 0 | 1 | 1 | 3 | 6 |
| 70 | 0 | 1 | 1 | 0 | 3 | 4 |
| 72 | 2 | 1 | 2 | 2 | 10 | 13 |
| 73 | 0 | 0 | 0 | 0 | 2 | 2 |
| 74 | 2 | 2 | 0 | 0 | 4 | 6 |
| 76 | 1 | 1 | 0 | 0 | 4 | 9 |

Machine-readable results: results.json. Working records: /tmp/consistency-wording-v1. Local archive: /home/kostadis/data/decision-eval/consistency-wording-v1. Campaign documents, services, stored rulings and production code are unchanged.
