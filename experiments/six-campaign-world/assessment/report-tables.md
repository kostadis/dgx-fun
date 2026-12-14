## Full local-model scoring

All 888 answers have validated local-grader judgments. These are model-generated estimates, with the teacher/critic/grader overlap and reference-quality limitations described below. “Clean correct” means correctness=2 with neither unsupported-claim nor epistemic-error flags. Partial answers do not count as fully correct.

| Arm | Facts, no notes | Facts, notes | Boundaries, no notes | Boundaries, notes |
|---|---:|---:|---:|---:|
| Baseline | 0/47 | 21/47 | 2/26 | 2/26 |
| CPT | 0/47 | 24/47 | 0/26 | 3/26 |
| SFT | 13/47 | 26/47 | 0/26 | 4/26 |
| CPT+SFT | 11/47 | 24/47 | 0/26 | 4/26 |

Creative scores below are mean grounding / character fidelity, each on a 0–2 rubric. They measure source consistency and fit to the character; they are not a claim of originality or literary quality.

| Arm | Roleplay, no notes | Roleplay, notes | Hypotheses, no notes | Hypotheses, notes |
|---|---:|---:|---:|---:|
| Baseline | 0.26 / 0.05 | 0.79 / 0.47 | 0.16 / 0.11 | 0.58 / 0.53 |
| CPT | 0.16 / 0.11 | 0.53 / 0.32 | 0.11 / 0.11 | 0.26 / 0.21 |
| SFT | 0.47 / 0.42 | 0.58 / 0.47 | 0.16 / 0.21 | 0.47 / 0.47 |
| CPT+SFT | 0.63 / 0.63 | 0.63 / 0.53 | 0.32 / 0.42 | 0.84 / 0.89 |

Sensitivity check excluding the four post-run reference concerns: factual-plus-boundary clean-correct counts below use 71 cases per condition (versus 73 in the full test). Creative scoring for the remaining 17 hypothesis cases is retained in the linked JSON. The exclusions do not repair every possible reference issue.

| Arm | No notes, full → excluded | Notes, full → excluded |
|---|---:|---:|
| Baseline | 2/73 → 2/71 | 23/73 → 23/71 |
| CPT | 0/73 → 0/71 | 27/73 → 27/71 |
| SFT | 13/73 → 13/71 | 30/73 → 30/71 |
| CPT+SFT | 11/73 → 11/71 | 28/73 → 28/71 |

Complete per-campaign, task and condition breakdowns: [summary](assessment/summary.json). Raw grades retain reasons, partial credit, knowledge-leakage and invented-history fields. [Sensitivity data](assessment/reference-sensitivity.json).
