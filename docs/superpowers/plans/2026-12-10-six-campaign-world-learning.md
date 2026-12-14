# Six-campaign world learning implementation plan

> **For agentic workers:** Use superpowers:executing-plans inline, with a fresh final review. Steps use checkbox syntax.

**Goal:** Run the approved six-campaign factual, epistemic and creative learning comparison.
**Architecture:** Read-only source inventory → frozen labeled corpus/evaluation → curated local-teacher examples → pinned four-arm Spark training → retained outputs and independent spot checks.
**Tech Stack:** Python, existing Transformers/PyTorch image, local Basalt, Docker, Markdown.
**Spec:** ../specs/2026-12-10-six-campaign-world-learning-design.md

## Global constraints
Exactly six requested campaigns. GM secrets/plans labeled, never silently promoted to historical events. No source edits, third-party campaign uploads, service replacements or unsolicited commits. Preserve previous experiments. Reuse isolated /tmp/dgx-campaign-training and copy finished artifacts to original repo. Start all arms from correct fresh parents. Retain capped/error outputs. Freeze evaluation before training answers. Same evidence and decoding across arms. One seed, exploratory scoring.

## Review focus
- Same entity/name across campaigns does not prove identity.
- Plans and character beliefs must not become historical facts.
- Mirrored/generated material must not overwhelm canonical source through duplication.
- NPC replies must respect knowledge/time boundaries despite GM evidence.
- Teacher/grader overlap and supervised/evaluation fact overlap must remain visible.

## Tasks
1. Source inventory and corpus
- [x] Compare private working copies/central/public mirrors; record source hashes, selection and exclusions.
- [x] Implement section records with campaign, source authority and epistemic labels, preserve mixed/unknown content explicitly.
- [x] Test out-of-scope exclusions, duplicate removal and label preservation; publish coverage and conflicts.
2. Frozen evaluation and supervised data
- [x] Select source-grounded bundles across six campaigns and at least three characters each.
- [x] Freeze 120 target evaluation cases, including facts, boundaries, reactions and hypothetical reasoning; retain source quotes, references and requirements.
- [x] Generate target 720 balanced training examples with local teacher; reject source mismatch, leaked exact prompts, unsupported claims and missing labels. Record actual coverage/shortfall.
3. Runner and training
- [x] Adapt prior tested runner to explicit dataset/output directories, four task types and immutable manifest. Test masks, provenance, parents, resume keys and cap/error retention.
- [x] Pin runtime/base, tokenize and benchmark, record finite wall cap and resource estimate.
- [x] Run baseline/CPT/SFT/CPT→SFT with/without evidence, preserve checkpoints, update host inventory.
4. Assess and report
- [x] Blind labels, score dimensions separately, inspect independent source-backed subset and phrase leakage.
- [x] Fresh reviewer checks data integrity and execution logic; fix important findings.
- [x] Verify full output keys, scores, hashes, finite metrics and final host state; save write-up/review/raw artifacts in DGX fun.

Ruling: user's “Go” authorizes this execution; no extra handoff approval. Plan is the implementation of the approved design, not a new scope request. Execute inline; source uncertainty is logged and excluded from authoritative claims where it cannot be resolved.

Actual evaluation: 111 cases after source critique plus sentinels, with two pinned pre-run scoring errata. Corpus records carry file-level mixed labels and source IDs per chunk; section-specific distinctions are in task examples, not a claim that every corpus sentence was independently classified.
