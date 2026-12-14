# Campaign Training Comparison Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Compare baseline, CPT, SFT and CPT+SFT for factual QA and Aletra roleplay.
**Architecture:** Immutable local JSON datasets and source receipts; pinned Hugging Face model; isolated sequential PyTorch jobs on Spark 2; saved outputs and blind scoring.
**Tech Stack:** Python, Transformers, PyTorch, Docker, Markdown.
**Spec:** ../specs/2026-12-09-campaign-training-comparison-design.md

## Global Constraints

No service replacement; preserve Clef and Basalt. No campaign upload to third parties. Network-disabled training. Same model/tokenizer, seed, decoding and evaluation for all arms. Thinking disabled. Full-parameter training subject to memory preflight. One CPT pass, common SFT recipe. At least 60 factual and 20 synthetic roleplay training examples; 24 factual and 12 roleplay evaluation items. Hillsfar excluded from training. Snapshot and evaluation hashes retained. Corpus overlap and extra compute in combined arm disclosed.

## Review Focus

- Source provenance must resolve to immutable snapshot passages, not current edited files.
- Evaluation prompts must be distinct from training prompts; Hillsfar must not leak into SFT.
- SFT loss must exclude system/user tokens and padding, including multi-token chat delimiters.
- Each SFT arm must start from its declared parent and an independent fresh optimizer.
- Truncated or failed generations must remain in outputs and scoring.

## Tasks

### 1. Freeze data
Files: experiments/campaign-training-comparison/{build_data.py,test_data.py,data/*}
- [x] Build source-cited factual evaluation and persona/scenario evaluation before training answers.
- [x] Implement dataset validation for source excerpts, Hillsfar split, prompt disjointness and required counts; demonstrate rejected corrupt fixture.
- [x] Author factual QA and explicitly synthetic dialogue; freeze hashes and manifests.

### 2. Stage model and runner
Files: experiments/campaign-training-comparison/{run.py,launch.sh,config.json}
- [x] Pin Qwen3-0.6B revision and existing runtime, download weights to private Spark.
- [x] Implement assistant-only SFT mask, fixed-token CPT packing, explicit parent selection, wall cap, metrics and checkpoint receipts.
- [x] Validate masking on one real chat template; fail if assistant target is empty or prompt tokens are included.
- [x] Run short full-parameter training benchmark; record peak allocation and predicted CPT runtime before full run.

### 3. Run comparison
- [x] Generate baseline outputs for all 72 fact/roleplay × context cases; record token usage/finish reason.
- [x] Run one-pass CPT and fixed SFT-only / CPT+SFT arms, retaining checkpoints and complete markers.
- [x] Generate identical evaluation suites for all trained arms.
- [x] Keep current-setup.md synchronized with active finite jobs and final state.

### 4. Assess and report
Files: experiments/campaign-training-comparison/{blind-review.json,scoring.json,RESULTS.md}
- [x] Blind variant labels, review correctness/unsupported claims/uncertainty and roleplay dimensions separately.
- [x] Preserve raw examples and scoring rationale; report small-sample and subjective scoring limitations.
- [x] Verify all required outputs, finish markers, checkpoint parents and hashes; report resources and final host state.

Execution is authorized by the user's approval of the design. Proceed inline; no commits or deployment changes requested.
