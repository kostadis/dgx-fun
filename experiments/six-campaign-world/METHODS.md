# Six-campaign world-learning methods

This is an educational comparison of a small language model learning the user's campaign world. It does not replace the existing campaign pipeline. Exactly six campaigns are included: Drow Empire, TODQ, Stormgiants, Phandalin, Out of the Abyss, and Curse of Strahd. GM secrets and future plans are included with labels.

## Sources and authority

The frozen corpus contains 1,462 records from campaign-specific private working copies: current NPC dossiers, reviewed session summaries, voice guides, and selected world/preparation documents. It excludes raw transcripts, nested pipeline drafts, tool instructions and published-module archives. Source paths and byte hashes are retained. Exact long paragraph deduplication removed 314 duplicates; semantic repetition between dossiers, summaries and world documents remains.

Labels on corpus records are coarse and sometimes explicitly mixed. They do not certify every sentence as canon. Nine generated Zariel variants with contradictory authority claims were quarantined instead of inventing a resolution. Public counterparts were found for 1,296 selected paths, with four differences; 122 central private counterparts differed. Working copies are primary, not a majority vote among mirrors.

The corpus contains 6,316,726 content tokens, or 7,069,155 real tokens after repeating campaign/source/type labels in each block. It produces 14,443 blocks of 512 tokens, with no discarded tails and masked padding. Six composite evidence records support evaluation only and are excluded from corpus training.

## Comparison

All arms use Qwen/Qwen3-0.6B revision `c1899de289a04d12100db370d81485cdf75e47ca`, never the older Aletra-trained weights:

| Arm | Starting weights | Training |
|---|---|---|
| Baseline | Pinned public base | None |
| CPT | Pinned base | One pass over campaign text |
| SFT | Pinned base | Three passes over accepted question/answer examples |
| CPT+SFT | Saved CPT model | Three passes over the same accepted examples, fresh optimizer |

Supervised examples are presented both with and without their selected evidence. Training uses full parameters, FP32 weights with BF16 autocast, AdamW, SDPA, gradient clipping at 1, weight decay 0.01, 2% warmup and a cosine schedule with 10% floor. CPT has microbatch 4, accumulation 2 and learning rate 1e-5; SFT has microbatch 1, accumulation 4 and learning rate 2e-5. SFT loss applies to answer tokens only. Inputs exceeding 2,048 tokens are rejected rather than silently truncating answers. Each arm has a three-hour training cap.

Spark 2 runs finite containers with 24 GiB RAM, no swap, eight CPU cores, no network/ports, and no restart. The public base is mounted read-only. Existing Clef serving is preserved. Spark 1's existing Basalt Qwen4 service generates, critiques and later grades examples; this teacher/critic/grader overlap is a limitation. No third-party training or generation service is used. The primary Codex agent independently inspects source-backed samples; this is not human gold validation.

## Data and evaluation controls

Generation targeted 720 supervised examples: six factual, two knowledge-boundary, two roleplay and two hypothesis examples per source bundle, ten bundles per campaign. Exact quotation alignment, overlap filtering and source critique reduce the final count. Actual counts and rejections are retained. Proposed quotes and raw teacher responses remain available for audit. An independent pre-training sample examined the first example of each kind in each campaign, marking additional unsupported examples for removal. This is a spot check, not certification of the entire set.

The evaluation was fixed before training answers were generated and contains 111 cases: 47 factual, 26 boundary, 19 roleplay and 19 hypothesis cases. It includes six deliberately constructed source-backed checks covering cross-campaign identity and knowledge, Vizeran's cage/consent constraints and hypothetical comparisons. Two reference-answer corrections were pinned before training or inspection of model outputs; they change neither the frozen questions nor source evidence. Details are in `data/evaluation-errata.json`.

Each arm answers each case with and without curated evidence: 888 outputs total. This tests recall and evidence use separately. It does not test an automatic retrieval system. Exact/near question overlap is filtered from training, but overlapping underlying facts remain; this is not an unseen-fact generalization benchmark.

All small-model evaluation generation uses thinking disabled, a 120-token output limit, temperature 0.7, top-p 0.9, top-k 20, and matched seeds (604 plus case index). Capped and errored answers are retained. One training seed and one sample per condition make this exploratory rather than a statistical model ranking.

## Assessment and accounting

Fact/boundary scoring separates correctness, unsupported claims and epistemic errors. Creative scoring separates responsiveness, grounding, character fidelity, coherence, specificity, invented history, knowledge leakage and framing. Anonymous answer labels hide the training arm from the local grader. A separate stratified sample is prepared for primary-agent blind source review before unblinding. Phrase overlap is diagnostic only: shared aliases and common wording require interpretation.

Training timing includes checkpoint/model saves inside the training stage, but excludes initial loading and tokenization. Evaluation records per-answer time and input/output tokens. Raw teacher/critic/grader usage is retained, including failed or superseded preparation attempts where recorded; local compute is not zero-cost merely because there is no per-token API bill.

A successful answer with supplied evidence demonstrates use of that evidence, not memorization of the whole world. A failed answer from this 0.6B recipe does not establish that larger models or different training strategies cannot learn the campaigns. Useful novel ideas must remain explicitly hypothetical and respect source constraints; fluency alone is insufficient.

## Final supervised coverage

720 generated candidates became 689 after exact/near question filtering. Automatic source critique accepted 666 and rejected 23; the independent 24-example spot check removed seven additional accepted examples. The final set contains **659 examples**, each presented with and without evidence. All 1,318 encodings passed exact decoded-answer and prompt-mask checks (maximum 473 tokens; 307,013 input tokens and 85,008 answer tokens per epoch). The spot check was purposive and small, so 7/24 is not a population error estimate. It does demonstrate that the automatic critic missed material issues.

| Campaign | Examples |
|---|---:|
| Phandalin | 111 |
| curse-of-strahd | 107 |
| drow-empire | 111 |
| out-of-the-abyss | 112 |
| stormgiants | 106 |
| todq | 112 |

Task counts: 117 boundary, 320 fact, 106 hypothesis, 116 roleplay. Character labels retain spelling/casing aliases; each campaign still includes at least three distinct named characters.

Supervised epistemic-label counts: established_fact=217, future_plan=5, gm_secret=26, hypothetical=222, played_event=130, reported_belief=24, unknown_or_mixed=35. These labels describe the selected answer, not certification of the entire source document.
