# Campaign learning: text training versus task training

## Intent

Explore how a pretrained small model learns the campaign world and portrays Aletra. The user's production setup already works well; this is an educational experiment. Both factual questions and roleplay are primary outcomes. No service replacement or model publication.

## Approaches selected

The user chose to investigate both continued pretraining on campaign text and supervised task training. Compare four descendants of the same pinned Qwen/Qwen3-0.6B checkpoint: unchanged baseline; campaign text only (CPT); task examples only (SFT); CPT followed by identical SFT. Qwen3-0.6B is the proposed starting model, not a user-specified model. It is small, already post-trained, and has a documented Transformers implementation. Use thinking disabled consistently.

MiniMind remains a historical from-scratch comparison, not a controlled same-size baseline. Train all parameters for this small experiment, subject to a GPU memory preflight; if that does not fit alongside Clef, report the constraint before substituting an adapter approach.

## Data

Reuse v1's immutable corpus snapshot and training/Hillsfar split. Use the new model's original tokenizer. Preserve source hashes. Remove publication/front-matter metadata as in v1; retain and document remaining editorial boilerplate rather than silently changing the corpus between arms. Train CPT for one pass; save intermediate checkpoints. Record exact token count, truncation/packing policy, elapsed time, peak memory, and learning-rate schedule before launch.

Prepare a small auditable SFT dataset with at least 60 factual QA examples and 20 Aletra dialogue examples. Every factual answer must have a source passage and provenance. Construct questions from source-supported relationships, chronology, claims versus established events, and explicit unknowns. Aletra dialogue is newly invented training material grounded in the dossier, labeled synthetic and never written into campaign canon. Restrict scenarios to an explicitly stated point in the campaign timeline. Use a common fixed SFT dataset and schedule for both SFT arms.

## Evaluation

Freeze evaluation before generating training responses or running training. At least 24 factual questions and 12 new roleplay scenarios; no exact evaluation prompt/answer pair in SFT. Separate (a) facts available in training text, asked using unseen question wording, from (b) Hillsfar facts whose only supplied source is a short evaluation passage. The latter tests use of supplied evidence, not closed-book recall of never-seen information. Cross-campaign source overlap remains a documented limitation.

Evaluate all four versions both without context and with the same short supporting fact/persona passages, explicitly distinguishing learned knowledge from supplied knowledge. Keep decoding settings, token limits, system instructions and seeds fixed. Report incomplete answers and generation failures rather than silently retrying only bad outputs.

Factual scoring: source-supported correctness, unsupported additions, appropriate uncertainty. Roleplay scoring: Aletra identity and motives, direct response to the situation, staying in character, coherent dialogue, and contradictions of supplied canon. Blind the model variant labels when reviewing outputs. Save all outputs, not just illustrative successes. Agent scoring is exploratory; preserve a compact side-by-side set for the user's own judgment. Report task scores separately; no blended 'intelligence' score.

## Execution and limits

Run sequential isolated jobs on Spark 2 with network disabled after dependencies/weights are staged. Preserve Clef and Spark 1 Basalt. Pin model revision, runtime and training configuration. First benchmark a short training segment and estimate remaining runtime before the longer runs. Use a finite wall-time cap and checkpoints. No third-party upload of campaign material and no external experiment tracker.

The combined arm receives more total training than either single-stage arm: report this and compute cost rather than claim a compute-matched comparison. One seed, one small model and a small evaluation set establish an exploratory result only. SFT can teach a supplied characterization; success is not proof of independently reconstructing a personality from raw history.

## Deliverables

Versioned source manifests, training/evaluation examples and provenance, reproducible runner/configuration, saved model checkpoints, all raw outputs, resource measurements, and a Markdown comparison showing factual and roleplay outcomes separately. No deployment changes.
