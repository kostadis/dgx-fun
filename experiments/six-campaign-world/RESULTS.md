# Six campaigns in a small model: learned fragments, unreliable world knowledge

**Completed December 10, 2026.** Four training arms, 888 evaluation outputs, 888 validated local-model grades, and a separately frozen 96-answer blind review are saved.

The experiment has demonstrated some learning of campaign facts, but it has not produced a dependable model of the whole campaign world. In the independently reviewed sample, the trained models frequently combined a correct name or fact with invented history, mixed character identities, and failed explicit knowledge boundaries even with relevant evidence supplied.

The strongest factual result is **SFT: 13/47 clean-correct factual answers without notes**, versus 0/47 for baseline; with notes, SFT reaches 26/47 versus baseline 21/47. Boundary tasks remain weak (at best 4/26 with notes). CPT+SFT has the highest automatic hypothesis-grounding score with notes, but it is still only 0.84/2 and the independent cross-world checks fail.

This is an educational result for one Qwen3-0.6B recipe, not evidence that campaign training in general cannot work. The existing campaign workflow was not changed.

## What ran

Exactly six campaigns were included: Drow Empire, TODQ, Stormgiants, Phandalin, Out of the Abyss, and Curse of Strahd. The frozen corpus contains 1,462 source records, about 4.20 million words and 6.32 million content tokens. Campaign/source/type labels increase the actual real-token stream to 7.07 million tokens. GM secrets and future plans are included, with coarse file-level labels and more specific labels on task examples.

Four arms share the same pinned Qwen3-0.6B base: unchanged baseline, one pass of campaign-text training (CPT), three passes of supervised question/answer training (SFT), and CPT followed by SFT with a fresh optimizer. The final supervised set has 659 examples: 320 factual, 117 boundary, 116 roleplay and 106 hypothetical. Each is presented with and without evidence.

The evaluation contains 111 fixed cases, each answered by all four arms with and without curated source excerpts: **888 outputs**. It measures factual recall, evidence use, knowledge boundaries, NPC reactions and hypothetical ideas. The questions were frozen before training answers were generated. Underlying training/test facts can overlap; this is not unseen-fact generalization. No retrieval or Mem0 loop is involved.

See [methods](METHODS.md), [source coverage](COVERAGE.md), [final dataset coverage](data/final-coverage.json), and the [offline answer comparison](review.html).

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

## Concrete successes and failures

**A real recall success:** SFT, without notes, correctly explains that Aletra's hidden motive is smuggling Midnight Tears around the multiverse while using the Calliope installation as cover. The unchanged model does not recover this answer. This demonstrates learning of at least some campaign information.

**Correct fact plus invented explanation:** CPT+SFT also recalls the poison trade, but says Aletra's public purpose was safely transporting drow prisoners. That cover story is unsupported. Both supervised models recall Iymrith's Adimond Kroskas and Doom of the Desert aliases, but attach incorrect court roles; SFT makes her an Emerald Enclave high priest.

**Identity mixing:** In the Vizeran consent scene, SFT has Vizeran claim to be an “interplanar-vampire-killer, trained by the great van Richten.” In a different answer, Rudolph van Richten acquires a “monopoly on safe drinking” and a commercial strategy. These are coherent-looking fragments attached to the wrong character or unsupported history.

**The cage remains a failure:** The supplied rule is short: after Tripod activation, killing Vizeran drops the cage; before activation, his deadman notes allow reconstruction. None of the eight answers in the independent sample correctly handles both branches. With the rule present, baseline and CPT misplace reconstruction; the supervised models partly capture release but invent earlier conditions, a kill trigger or a numerical threshold.

**Player knowledge is not character knowledge:** The KP/Vukradin case explicitly distinguishes Dave's table knowledge from Vukradin's knowledge. Answers confuse the players and characters, invent events, or contradict themselves. The unchanged model with evidence gets the central separation mostly right but incorrectly says Dave played KP, rather than having played in KP's era. Training does not consistently improve this distinction.

**Cross-campaign boundaries fail:** Asked whether Phandalin's Iymrith dossier establishes her dragon–fairy research agenda, all sampled models blend or misattribute the two dossiers. The Phandalin excerpt explicitly says its evidence is silent on specific motives; the research agenda is supplied by the Stormgiants excerpt.

**An evidence-use success:** CPT+SFT with notes accurately explains Whistler's resentment of his new conscience, use of Milo as a moral guide, and continuing attempts to find exceptions allowing theft.

## Independent review

The primary Codex agent reviewed 96 blinded answers from 18 cases before opening the arm mapping. The sample rotates task types across the six campaigns and includes both evidence conditions for all six constructed sentinel cases. It is deliberately diagnostic and is not a representative error-rate estimate for every possible campaign question. This is independent of the local teacher/grader, not human gold annotation.

| Arm | Fully adequate | Partly adequate | Unsupported claims flagged |
|---|---:|---:|---:|
| Baseline | 1/24 | 11/24 | 15/24 |
| CPT | 0/24 | 5/24 | 15/24 |
| SFT | 1/24 | 9/24 | 23/24 |
| CPT+SFT | 1/24 | 10/24 | 21/24 |

“Adequate” means the requested core is correct or, for creative tasks, the response is coherent, source-consistent and properly framed. It does not mean distinctive prose. Partial credit is kept separate from unsupported claims, so a partly useful answer may still contain invented details. The only fully adequate answers in this sample were a generic baseline reassurance, SFT's Aletra recall, and CPT+SFT's Whistler answer.

Four sampled references had issues: two require facts absent from their evidence, one over-specifies Thorin's moral motivation, and one adds unsupported historical detail to an otherwise valid hypothetical task. These were discovered after generation, so the original test and main scores are preserved. A sensitivity analysis excludes those four cases. Removing them leaves the same three fully adequate answers among 80 sampled outputs. This does not make the remaining references certified gold.

Review records: [protocol](assessment/independent-review-protocol.md), [blinded judgments](assessment/independent-judgments.json), [frozen judgment hash](assessment/independent-judgments-freeze.json), [summary and sensitivity](assessment/independent-summary.json), and [reference concerns](assessment/evaluation-postrun-issues.json).

## Reused character dialogue

An exact eight-word phrase diagnostic flags 19 roleplay outputs: nine SFT and ten CPT+SFT, versus none from baseline/CPT. These are **not 19 automatically proven identity errors**; some phrases are ordinary expressions. Actor names were checked, and three full output/training pairs were inspected.

The strongest example has Rimardo repeat Stroud's synthetic training opening about not twisting someone's suffering into a promotion pitch. Vizeran reuses Aletra's “luxury for people who can afford the overhead” phrase. A Hekaton phrase also appears in Vizeran's failed consent reply. These examples support concern about reuse across characters, but phrase overlap alone does not establish the cause of every wrong answer. See [flags](assessment/phrase-reuse-flags.json) and [manual interpretation](assessment/phrase-reuse-review.json).

## Time, memory and token cost

| Arm | Training time | Peak training GPU allocation | Evaluation generation time | Capped answers / 222 |
|---|---:|---:|---:|---:|
| baseline | — | — | 3.77 min | 32 |
| cpt | 35.94 min | 17.99 GiB | 3.37 min | 15 |
| sft | 11.00 min | 11.90 GiB | 4.50 min | 2 |
| cpt-sft | 10.91 min | 11.90 GiB | 4.36 min | 0 |

CPT+SFT time in the table is its **additional SFT stage**. Its end-to-end recipe also requires the 35.94-minute CPT stage, which was shared in this experiment rather than computed twice. The three training stages total 57.85 minutes. Training timing includes checkpoint writes inside those stages; initial loading/tokenization and data preparation are excluded. Evaluation times sum per-answer generation time, not all orchestration overhead.

CPT processed 7,069,155 real tokens including repeated labels (7,394,816 padded positions; 7,054,712 next-token loss targets). Each supervised arm processed 921,039 input tokens over three epochs, with loss on 255,024 answer tokens including EOS. Across all model evaluations: 174,168 input tokens and 51,466 output tokens.

| Local API preparation/assessment | Recorded requests | Input tokens | Output tokens |
|---|---:|---:|---:|
| generation | 260 | 757,679 | 437,298 |
| source_critique | 121 | 333,468 | 67,894 |
| grading | 114 | 185,992 | 96,420 |
| Total | 495 | 1,277,139 | 601,612 |

These local API calls total **1,878,751 tokens**, including retained retries and superseded preparation attempts, with duplicate archived responses counted once. No paid per-token API was used for them. This excludes primary Codex-agent tokens, electricity/hardware cost, and any failed request without a saved response; it is not a total dollar-cost estimate. [Detailed accounting](assessment/local-api-usage.json).

Integrity checks found all 888 expected unique outputs, zero inference errors, finite training losses, correct model-parent lineage, and unchanged frozen-input/base hashes. Both training containers exited 0 without OOM and have restart disabled. Clef remained healthy. Checkpoint hashes and final host receipts are under `results/provenance/`. The review HTML was checked for all 111 cases/888 outputs and valid JavaScript syntax; no browser-rendering claim is made.

## Data quality and limits

Generating 720 candidates produced 689 after overlap filtering. The local source critic rejected 23, leaving 666. A separate 24-example spot check found seven additional accepted examples with material unsupported details; these were removed **before SFT**. Seven out of this purposive sample is not an unbiased estimate of the whole set's error rate, but it proves the automatic critic was imperfect. Residual training-label problems are a serious confound. Supervised epistemic labels include 26 GM-secret examples but only five future-plan examples; coverage of that distinction is thin even though plans also occur in the corpus.

The same larger local model generated, critiqued and graded the examples. Three malformed grader responses were rejected and retried; response formatting was tightened from an array to required per-answer object keys, while the rubric and already validated scores stayed unchanged. One source-audit response also required an ID-coverage retry. These operational failures and raw responses are retained. The independent sample reduces reliance on that grader but does not eliminate evaluation bias. Two reference corrections were pinned before training; four additional concerns were discovered afterward and retained transparently. Corpus files also contain semantically repeated and mixed-authority material despite exact paragraph deduplication and quarantine of nine conflicting generated variants.

Other limits: one seed; one small model; one training recipe; thinking disabled; 120 output tokens; no comparison to a larger base, LoRA, a different training schedule or a retrieval system. Capped outputs are retained. These results do not establish why the recipe failed causally. Observed failures include identity mixing, incorrect before/after logic and failure to respect explicit source boundaries. Possible contributors include model capacity, instruction-following damage from corpus training, insufficiently varied supervision and remaining data errors. This run does not isolate those causes.

## What this means for your goal

You can teach this model recognizable pieces of your campaigns. This run does **not** show that it can reliably answer about the whole world or generate trustworthy character reactions across all six campaigns. It can sound more campaign-specific while becoming more confidently wrong.

A useful next experiment would isolate one uncertainty: compare a larger untrained instruct model and its trained version on these same fixed questions, using a smaller, independently checked training set. That would separate the value of training from basic model capability more cleanly. No additional training is launched by this report.
