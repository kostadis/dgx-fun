# Six-campaign world-learning experiment

## User objective and authorized scope

Teach a model the user's campaign world so it can answer questions across campaigns, explore implications, and generate grounded character thoughts or reactions. Educational experiment; existing production services remain unchanged. Include played history, GM secrets and future plans, clearly distinguished. Exactly six campaigns: Drow Empire, TODQ, Stormgiants, Phandalin, Out of the Abyss, Curse of Strahd.

This extends the existing four-arm training comparison. The user has authorized the experiment and data scope. Numerical dataset sizes below are proposed implementation defaults, not user requirements.

## Sources and authority

Candidate primary working copies found:

| Campaign | Local root |
|---|---|
| Drow Empire | /home/kostadis/drow-empire/drow-empire |
| TODQ | /home/kostadis/todq/todq |
| Stormgiants | /home/kostadis/storm-giant/stormgiants |
| Phandalin | /home/kostadis/phandalin/Phandalin |
| Out of the Abyss | /home/kostadis/out-of-the-abyss/out-of-the-abyss |
| Curse of Strahd | /home/kostadis/curse-of-strahd/curse-of-strahd |

Compare these to private central and public mirrors before snapshotting; do not assume a working copy is newest or silently combine conflicting versions. Read each repository's authority rules and preserve unresolved discrepancies. Hash source bytes and retain exact excerpts. Exclude tooling instructions, generated test answers, abandoned drafts, duplicate pipeline stages, and unrelated campaigns. Background/module possibilities are not events that happened. Raw transcripts are supporting evidence where reviewed versions leave a gap, not an equal duplicate of every reviewed summary.

Every selected unit carries campaign, source, chapter/date when available, authority, and one of: played event, established world fact, character belief/report, GM secret, future plan, hypothetical. Unknown metadata remains unknown. Labels indicate intended training behavior; they do not guarantee secrecy or prevent model leakage.

## Approaches

Closed-book generation tests knowledge learned into weights. Generation with the same curated source passages tests use of evidence. Compare both on every arm; do not mix scores. Retain the four-arm structure: unchanged Qwen3-0.6B, corpus continued pretraining, balanced supervised examples, and both stages. Start fresh from the pinned public base rather than the Aletra-specialized weights. Keeping the same model separates the effect of better data coverage from model-size changes. Larger models are a later independent experiment.

## Dataset and training

Use relevant selected material from all six campaigns, including voices, rulings and plans, with explicit labels. Deduplicate and report document/token counts and omissions per campaign before running. Do not claim exhaustive world coverage merely because all six names appear.

Target 120 supervised examples per campaign (720 total): 60 factual/relational, 20 chronology/epistemic distinction, 20 character reactions, and 20 grounded hypothetical consequences. At least three sufficiently documented characters per campaign; balance character examples and include Aletra and Vizeran. Include uncertainty and adversarial prompts that tempt invented history, personality mixing or forbidden knowledge. Unsupported source material is skipped rather than filled in. Cross-campaign examples require evidenced links; a shared name alone does not establish shared identity. Synthetic outputs remain labeled synthetic.

Use the existing pinned model/runtime, assistant-only loss, and finite sequential Spark 2 jobs. One corpus pass and three SFT epochs are initial defaults, subject to token/memory benchmark and recorded runtime cap before launch. Preserve source labels in training text and structured instructions. Basalt can generate candidates locally, but source checks and review must reject invented claims and character knowledge violations.

## Evaluation frozen before generating training answers

Target 20 cases per campaign (120 total): eight fact/chronology, four knowledge-boundary, four character reactions, four plausible-new-idea cases. Include cross-campaign reasoning only where supported links exist. All campaigns enter training; withhold evaluation questions and scenarios, not an entire campaign. Document semantic overlap with taught facts and do not call that unseen-fact generalization. Any source-withheld cases are separately labeled and scored.

Evaluate four arms with and without identical source excerpts: 960 outputs at the target size. Same decoding and seeds. Supporting passages are deliberately curated, not retrieved by a new memory system: this controls evidence availability. Freeze gold facts, required constraints and character knowledge limits in advance. New ideas have no single gold answer: judge grounding, relevance, internal coherence, distinctness and explicit hypothetical framing separately.

Report factual accuracy and unsupported claims, history/plan confusion, NPC secret/future leakage, responsiveness, character fidelity, and source adherence. Retain raw failures and capped outputs. Blind variant labels for review. Disclose local teacher/grader overlap; include an independently reviewed subset and examples for the user's judgment. No aggregate intelligence score or assertion that a small single-seed run proves success/failure of the general idea.

## Execution and deliverables

First publish the source inventory and corpus coverage, then freeze evaluation, generate/curate training examples, benchmark, run, and assess. All campaign processing stays on the user's machine and private Sparks. No service replacements or third-party campaign uploads. Save checkpoints, configs, manifests, evaluation prompts, outputs, scores, resource usage and a Markdown report under a new six-campaign experiment directory. Keep current-setup.md synchronized with actual finite jobs. The earlier experiments remain intact.
