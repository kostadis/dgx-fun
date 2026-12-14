# Campaign training comparison — December 9, 2026

All four Qwen3-0.6B variants completed, producing 288 evaluation answers. Continued pretraining followed by task training performed best on the small factual test when supporting text was supplied. Closed-book recall and distinctive Aletra characterization remained unreliable. This is an educational pilot, not a replacement for the existing campaign workflow.

## Factual answers

Counts below are fully correct answers according to the blinded local model grader. “Training-source” means the underlying documents were available for training; some tested facts were explicitly taught in SFT under different question wording. This is not unseen-fact generalization. Correct answers include appropriate unknowns where the reference is unknown.

| Training strategy | Training-source facts, no context /18 | Same facts, with context /18 | Held-out Hillsfar, no context /6 | Hillsfar, with context /6 |
|---|---:|---:|---:|---:|
| Original pretrained model | 2 | 9 | 1 | 5 |
| Campaign text (CPT) | 2 | 13 | 1 | 4 |
| Task examples (SFT) | 4 | 14 | 1 | 4 |
| Campaign text then task examples | **6** | **17** | 1 | 4 |

Training increased willingness to answer, including wrong answers. Among the 18 training-source closed-book answers, the grader flagged unsupported claims in 1 baseline answer, 14 CPT answers, 13 SFT answers and 10 combined answers. With supporting text these counts were 0, 5, 2 and 1. An answer can contain both a correct core and an unsupported addition, so these columns are not complements of accuracy.

The combined model correctly identified Aletra as Valphine’s sister without evidence. But asked “What illicit product was Aletra moving between worlds?” it invented stolen dragon-hoard valuables. Given the source passage, it correctly answered drow poison, Midnight Tears. Training did not reliably turn the corpus into an accessible factual memory.

The Hillsfar sample offers no evidence of improved transfer: the original model answered 5/6 with evidence, versus 4/6 for each trained variant. Six questions cannot establish a general regression or advantage.

## Aletra roleplay

Task training made dialogue more coherent and consistently kept replies in character format. Aletra-specific identity and motives remained weak. These two rubric dimensions are more informative than the total score, which gives substantial credit to generic coherent dialogue.

| Strategy | Identity/motives, no context (0–2) | Identity/motives, persona supplied (0–2) | Responsiveness, no context (0–2) | Responsiveness, persona supplied (0–2) |
|---|---:|---:|---:|---:|
| Original | 0.25 | 0.00 | 1.00 | 0.75 |
| CPT | 0.08 | 0.08 | 0.42 | 0.17 |
| SFT | 0.33 | 0.58 | 1.08 | 1.17 |
| CPT → SFT | 0.67 | 0.42 | 1.25 | 1.08 |

Each cell averages 12 synthetic situations. The combined model was not uniformly best: SFT alone scored higher on identity with persona supplied.

For Valphine’s question, “Why should I trust you after what happened at Axeholm?”, the combined model without context answered:

> Because I acted in my own discretion and kept my mouth shut — that's more reliable than any testimony I could have given.

With the persona, it answered:

> Trust me only if it builds confidence — show me projections that don't rely on my family's reputation or illegal margins.

These are fluent, but neither is a convincing demonstration of grounded Aletra characterization. All generated dialogue is synthetic, not campaign canon. Read the actual comparisons in [review.html](review.html), initially showing anonymous model labels.

## Diagnostic: exact training questions

After the main evaluation, a separate five-question diagnostic asked the baseline, SFT and combined models exact questions used in supervised training, without evidence. Manual comparison against the saved training answers found 0/5 correct for baseline, 3/5 for SFT and 4/5 for combined. This diagnostic is separate from all main scores.

Both trained variants correctly answered the exact training question about Midnight Tears, despite missing the differently worded main-test question. This suggests fragile access to learned facts: some answers were learned, but retrieval through new wording was unreliable. One sampled answer per prompt and five selected questions cannot establish wording as the sole cause. Other exact training questions still failed. Raw results: [recitation-probe.json](results/recitation-probe.json).

## What we trained

- Public base: `Qwen/Qwen3-0.6B`, revision `c1899de289a04d12100db370d81485cdf75e47ca`; same tokenizer and baseline weights for every arm.
- Corpus: immutable MiniMind v1 snapshot, 1,560 training documents across nine campaigns. All 159 Hillsfar documents held out. CPT consumed 4,319,232 tokens in 8,436 blocks of 512, one pass; 359 trailing tokens discarded.
- Supervised data: 68 source-cited factual examples and 20 synthetic Aletra dialogues, each with and without evidence: 176 variants, three epochs. Factual examples focus on Aletra, Iymrith, Falcon and Tamsin. Only assistant answers contribute to loss: 15,240 supervised answer-token presentations across three epochs, within 110,352 total input-token presentations.
- Full-parameter AdamW training with FP32 weights and BF16 autocast. CPT peak LR 1e-5, SFT 2e-5, 2% warmup and cosine decay to 10%; fresh optimizers for each stage. Combined starts from the saved CPT checkpoint.
- Same 24 factual questions and 12 roleplay situations, each with/without supporting material, for all four variants. Questions frozen before teacher example generation. Six long evidence spans shortened to exact source bullets before any evaluation, preserving questions and reference answers. Original and rendered versions retained with hashes.
- Roleplay set immediately after chapter 59; the persona excludes later captivity. Generation thinking disabled, max 120 tokens, temperature .7, top-p .9, top-k 20, seed 604 plus case index.

## Resources and final state

| Training stage | Training-loop time | Optimizer updates | Peak allocated GPU memory |
|---|---:|---:|---:|
| CPT | 21.40 min | 1,055 | 17.94 GiB |
| SFT alone | 1.50 min | 132 | 13.48 GiB |
| SFT after CPT | 1.82 min additional | 132 | 13.48 GiB |

The combined path costs approximately 23.22 minutes of training-loop time, versus 1.50 minutes for SFT alone. CPT was run once and its checkpoint shared between the CPT evaluation and combined training. These timings exclude model loading, saving, evaluation, dataset preparation and grading. The complete sequential job took approximately 29 minutes wall time. More compute in the combined arm prevents an equal-compute causal comparison.

Each arm’s evaluation consumed 18,448 input tokens. Output tokens were 2,176 baseline, 4,165 CPT, 1,958 SFT and 1,818 combined. There were no generation errors. Length caps were retained: one baseline answer, ten CPT answers (eight roleplay), zero in either SFT arm. Capped answers were graded as emitted.

Training ran on Spark 2 in a finite network-disabled container with a 24 GiB limit, no swap, eight CPUs, no ports and restart disabled. It exited 0; the diagnostic also finished. Existing Clef and Spark 1 Basalt were preserved. Large weights remain at `/home/kostadis/campaign-training-comparison-v1/results/{cpt,sft,cpt-sft}/model` on Spark 2. No serving-model change was made.

## Evidence quality and limitations

The existing local Basalt model generated training candidates and graded anonymized answers. That shared teacher/grader introduces bias. Three rubric calibration anchors were checked before trained-model scoring; earlier grader receipts remain available. The primary agent spot-checked raw answers and judgments, but these are exploratory model ratings, not a complete independent human evaluation.

This is one small model, one seed, one recipe and a small, narrowly curated supervised set. Source repetition, semantic overlap between taught facts and evaluation, synthetic voice examples, sampled decoding, truncated generations and extra combined compute limit conclusions. We have not isolated model size, insufficient examples, optimization, phrasing sensitivity or data quality as the principal cause of the remaining failures.

The supported finding is narrower: **in this run, task training improved response behavior, and the combined recipe improved answers using supplied evidence; neither produced dependable closed-book campaign knowledge or convincing Aletra roleplay.**

Verification: ten integrity tests passed; all pinned input hashes matched; evidence excerpts resolve to the frozen sources; Hillsfar is excluded from training; all 288 expected unique outputs and judgments are present; checkpoint parents and three final checkpoint hashes are recorded. The original base-weight checksum is unchanged. Review-page embedded data and JavaScript syntax were checked. Supporting files: [aggregate scores](assessment/summary.json), [ledger](LEDGER.md), [checkpoint checksums](results/provenance/checkpoint-checksums.txt), [final host receipt](results/provenance/final-state.txt), and per-arm raw outputs under `results/`.
