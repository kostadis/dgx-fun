# Six-campaign world-learning experiment

Completed December 10, 2026: training, all 888 outputs/grades, independent review and reporting. Scope: Drow Empire, TODQ, Stormgiants, Phandalin, Out of the Abyss, and Curse of Strahd. GM-only secrets/plans are included with labels. Campaign files and existing serving models were not changed.

- [Results and interpretation](RESULTS.md)
- [Offline side-by-side review](review.html): 111 cases, four models, with/without evidence; hidden model labels can be revealed. Four post-run reference concerns are visible in the affected cases.
- [Methods and limitations](METHODS.md)
- [Source inventory/coverage](COVERAGE.md) and [final supervised coverage](data/final-coverage.json)
- [Independent blind judgments](assessment/independent-judgments.json) and [summary](assessment/independent-summary.json)
- [Execution ledger](LEDGER.md) and [output-integrity checks](results/output-verification.json)

The final corpus has 1,462 source records; the supervised set has 659 examples, each trained with and without evidence. Four pinned Qwen3-0.6B arms produced 888 evaluation outputs. Exact input hashes, source provenance, rejected examples, raw teacher/critic/grader calls and capped answers are retained. Automatic source critique did not catch every unsupported detail; see the independent sample and exclusions.

## Artifact layout

`data/` holds the frozen corpus, source manifest, evaluation, accepted training examples, candidate/rejection records, exact teacher requests/responses and source critique. `results/` contains raw outputs, token/memory/training metrics and runtime/host/checkpoint receipts. `assessment/` contains grader calls and judgments, the separately frozen primary-agent review, reference concerns, and phrase-reuse diagnostics. Large model weights remain on Spark 2 under `/home/kostadis/six-campaign-world-v1/results/{cpt,sft,cpt-sft}/model`.

The primary base is mounted read-only from `/home/kostadis/campaign-training-comparison-v1/base`. Do not substitute the earlier Aletra fine-tunes. No inference service for these experimental weights was installed.

## Reproduction notes

The approved design and plan live in `docs/superpowers/` at repository root. Read the source-selection rules before rebuilding from changing campaign directories; the saved snapshot is authoritative for this run. Preserve the frozen evaluation and pre-run errata. Generate candidates, filter question overlap, source-audit them, then apply `data/manual-training-exclusions.json` **before** freezing `input-manifest.json`. Do not merely rerun candidate generation and assume every example passed review.

`results/provenance/finish-six-data.py` records the exact finalization/mask-check/launch sequence used here, including manual exclusions. Other scripts in that directory record the exceptional audit and score retries; they contain paths for this particular run and are provenance, not generic installers. The malformed responses were archived, not silently edited. Score request formatting was tightened to required fields/IDs after validation failures; the rubric remained the same.

Run `check_sft.py` with the real pinned tokenizer before any supervised gradient updates. `launch.sh corpus` runs baseline/CPT; `launch.sh all` resumes verified completed stages and runs SFT plus CPT+SFT. Container names and existing directories protect this completed run from accidental reuse; create a new experiment root for a new comparison. Assessment uses the existing private Spark 1 Basalt endpoint, with the same teacher/critic/grader bias disclosed in the report.

All endpoint generation, training and scoring ran on the local workstation/private Sparks. Primary Codex review is separate agent review, not human gold. Local API token accounting excludes primary-agent tokens and electricity/hardware costs.
