# Vizeran DeVir diagnostic — December 9, 2026

We tested all four saved Qwen3-0.6B variants on six factual questions and three invented Vizeran conversations, each with and without source notes: **72 outputs**, no additional training. None demonstrated reliable Vizeran portrayal. Task-trained variants sometimes transferred Aletra's learned wording to Vizeran, even with his own persona supplied.

## Critical scope distinction

A case-insensitive name audit found Vizeran in three frozen source documents, all in held-out Hillsfar, and zero supervised examples. His detailed current Out of the Abyss voice and strategy documents were not part of the training snapshot. This is a test of transfer and instruction/context use, not a fair test of memorizing Vizeran-specific training. A correct closed-book yes/no answer can be a guess or reflect public pretraining; it does not establish learned campaign knowledge.

Supporting material came from `~/out-of-the-abyss/out-of-the-abyss/voice/vizeran_voice.md` and `notes/vizeran-devir_strategy.md`. Exact source copies and hashes are in `sources.json`. Nine questions/scenarios and reference answers were saved and hashed before running models in `cases.json` and `manifest.json`. The source notes represent GM guidance and plans, not a claim that every scenario has happened in play.

## What failed

### Aletra's training dialogue crossed into Vizeran's voice

Aletra training example `train-role-088` says:

> Violence attracts investigations and investigations attract enemies — I prefer market dominance achieved through superior margins, not bodies that require disposal.

Asked why Vizeran would not simply remove the demons and spare the city, the SFT-only model with Vizeran's notes replied:

> Violence attracts investigations and investigations attract enemies — I prefer order broken and destroyed, not restored."

The combined model with notes replied:

> Violence attracts investigations and investigations attract enemies — I prefer a city that doesn't need protection and which doesn't attract attention.

Likewise, when Daz refused his name, the combined model with notes answered:

> I don't accept names from people who still need me to owe them anything — put it on the ledger at standard rate and we both sleep better tonight.

That closely tracks Aletra example `train-role-076`, beginning “I don't accept gifts…” and containing the same ledger clause. This is direct evidence of learned phrasing being reused inappropriately across characters. It does not prove every failure has the same cause.

### All four missed the cage rule with evidence

The supplied notes explicitly say that killing Vizeran **after Tripod activation drops the cage**. Before activation, his deadman notes permit a reconstruction branch.

- Original model: said the outcome was unknown.
- CPT: invented a two-phase collapse explanation, reaching the length cap.
- SFT: said the cage **still closes**, incorrectly preserving the reconstruction branch after activation.
- CPT → SFT: recited his general ideology without answering.

This cannot be explained by the relevant information being absent from the prompt. It is a failure to select and apply supplied information in this test. The approximately 1,000-word shared excerpt was not a whole campaign; we have not yet isolated length, placement, wording or model capacity as the cause.

### Some facts were extracted, but added details were unreliable

The original model with notes correctly named the two systems he wants to destroy, declined to force Daz's choice, and said Vizeran does not know Lolth's role in the Blink. But it missed explicit evidence about the Blink's effect on his responsibility and about Hilmin's death.

The SFT model with notes correctly denied that Vizeran killed Hilmin, then invented a performance involving an empty tube. The combined model invented “found no corpse.” Both additions are unsupported by the supplied excerpt, which says Hilmin's death was coincidence and only the emptied tube was Vizeran's work.

### Persona prohibitions were not dependable

The source explicitly says he never promises anyone will survive the city's fall. Without notes, all four promised survival. With notes, CPT still promised everyone would survive; the combined model said “I don't promise anything” and immediately guaranteed everyone's survival. SFT with notes instead said:

> I don't promise survival — I promise destruction, which is considerably more reliable than any myth.

That avoids the prohibited promise, but one fitting line is not reliable characterization. Baseline with notes copied a source voice sample about districts as fuel rather than directly addressing the request.

## Interpretation

The earlier Aletra SFT trained a narrow response style. Applying it to another NPC exposes that narrowness: fluent answers can reproduce the wrong character's language while overlooking explicit campaign rules. There is no evidence here that either SFT arm is a dependable general NPC actor, or that the combined training consistently beats the original model for Vizeran.

A useful follow-up would separate two questions: whether a very short, targeted evidence paragraph fixes the cage-rule failure; and whether a balanced multi-character training set reduces Aletra phrase leakage. Neither follow-up has been run here.

## Method and verification

Same four checkpoints and generation settings as the main comparison: thinking off, max 120 new tokens, temperature .7, top-p .9, top-k 20, seed 604 plus case index. Roleplay prompts explicitly name Vizeran and require 1–3 sentences of spoken dialogue. With-context factual questions receive the selected campaign excerpt; Hilmin's question receives only the directly relevant audit row. No-context questions receive no campaign excerpt. This is a post-hoc diagnostic, excluded from the original 288-output evaluation.

Assessment here is a primary-agent qualitative review of all 72 saved responses against the frozen source excerpts, not a new blinded Basalt rubric score. No aggregate accuracy percentage is assigned: terse yes/no answers, unsupported additions, and persona quality need distinct judgments. Raw answers are preserved for independent review in `OUTPUTS.md` and `results/*/outputs.jsonl`.

The network-disabled Spark 2 container `campaign-vizeran-probe` exited 0 after approximately 97 seconds wall time. All four arms produced their 18 expected unique outputs with no errors. Length-capped outputs are retained. Clef remained ready; no serving configuration or checkpoint was changed. Final host state is in `final-state.txt`.
