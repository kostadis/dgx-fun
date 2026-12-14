# Campaign training comparison

Approved educational experiment: compare Qwen3-0.6B unchanged, continued pretraining (CPT), supervised task training (SFT), and CPT followed by SFT for campaign facts and Aletra roleplay. Production services are preserved.

- Design and implementation plan: `docs/superpowers/{specs,plans}/2026-12-09-campaign-training-comparison*`.
- Model revision: `Qwen/Qwen3-0.6B@c1899de289a04d12100db370d81485cdf75e47ca`.
- Runtime image: `sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2`.
- Original corpus: immutable MiniMind v1 snapshot, 1,560 training and 159 Hillsfar held-out documents. Cleaning and split unchanged.
- CPT: 4,319,232 tokens used in 8,436 blocks of 512; microbatch four, gradient accumulation two, one pass, AdamW, FP32 parameters/BF16 autocast, peak LR 1e-5 with 2% warmup and cosine floor 10%.
- SFT: 68 source-cited factual examples and 20 explicitly synthetic Aletra responses; each shown with and without evidence, 176 variants, three epochs, microbatch one / accumulation four, LR 2e-5, same schedule form. Assistant answer only is supervised. This is a small hand-curated/local-teacher pilot, not a general dialogue corpus.
- Evaluation: 24 facts (18 training-source facts and 6 Hillsfar-source questions) plus 12 roleplay situations, each with and without evidence/persona. 72 outputs per arm, 288 total. Original eval frozen before teacher examples. Six overly long evidence spans shortened to exact source bullets in pinned `eval-render.json` before any model output; prompts and reference answers unchanged.
- Roleplay runtime timeline: immediately after chapter 59; no hints of future events. Synthetic dialogue is never written into campaign canon.
- Generation: thinking disabled, max 120 tokens, temperature .7/top-p .9/top-k 20, seed 604 + case index. Same settings for all arms. Capped and failed cases retained.
- Scoring: blinded local Basalt rubric judgments with retained requests/results, followed by primary-agent spot checks. Basalt also generated training candidates: shared teacher/grader bias is a limitation. Scores are exploratory model judgments, not authoritative human ratings. Semantic overlap between training QA and factual tests measures recall with new wording, not unseen-fact reasoning. New roleplay scenarios can share themes with training dialogues.
- Hardware: Spark 2 finite network-disabled container, 24 GiB/no swap limit, eight CPUs, no ports and no restart policy. Spark 1's existing Basalt is used for dataset generation/scoring. No additional external processing.

Scripts: `freeze_eval.py` creates original evaluation; `build_train.py` generates candidates (curation recorded in data/curation.json); `checks.py` validates provenance/masks/output keys; `run.py` benchmarks or runs all arms; `launch.sh` starts the isolated full job; `score.py` records blind rubric judgments. `LEDGER.md` records implementation decisions and review fixes.

Remote root: `/home/kostadis/campaign-training-comparison-v1`. Large checkpoints remain there. Local `results/` contains receipts, metrics and generated answers. The combined arm uses more compute than either single stage. This experiment cannot isolate the value of training order at equal compute.

Completed: see [RESULTS.md](RESULTS.md) and the offline [side-by-side review](review.html). All 288 main outputs and judgments are retained.

Follow-up: [Vizeran diagnostic](vizeran/RESULTS.md), 72 outputs from the saved models; no additional training.
