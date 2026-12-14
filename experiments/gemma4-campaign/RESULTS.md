# Gemma 4 campaign-assistance pilot

**Result:** This Gemma 4 E4B pilot did not improve retrieval efficiency over direct Codex across the three tested questions. One pass of campaign LoRA training also replaced sensible uncertainty with unsupported answers on this question set. This is a negative result for this recipe and dataset, not a general conclusion about Gemma or larger models.

## Aggregate results

| Approach | Reported Codex input + output tokens | Change from direct | Searches / reads | Codex loop time | Local generation | Combined warm components |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct Codex | 321,919 | +0.0% | 4 / 4 | 72.2 s | 0.0 s | 72.2 s |
| Untrained Gemma → Codex | 420,563 | +30.6% | 6 / 5 | 79.2 s | 6.8 s | 86.0 s |
| Campaign LoRA Gemma → Codex | 361,875 | +12.4% | 5 / 4 | 68.6 s | 8.5 s | 77.1 s |

Combined warm time sums separately measured suggestion generation and controller runs. Suggestions were generated in a batch and replayed into Codex, so this is not a single measured end-to-end request. Model load took 102.85 seconds and is excluded from warm totals; download, adapter training and experiment orchestration are also excluded. Cached input totals were 0 direct, 57,728 untrained-assisted and 115,328 trained-assisted. Sequential order and cache differences confound latency and dollar-cost interpretation. No dollar-cost claim is made.

## What Gemma said

| Question | Before campaign training | After campaign training |
| --- | --- | --- |
| Neverember | Broadly plausible control/order motive, missing specific campaign economics | Unsupported claim about restoring the Ordning and the First Faction |
| Soma–Adabra | Says the relationship is unknown without context | Invents theft of the party’s treasure and a slavery grievance |
| KP | Says motivation is unknown | Invents a First Faction family-honor motive |

Codex recovered the central source-supported answers in all nine controller runs: Neverember’s territorial/commercial expansion; Soma’s interventionist disagreement with Adabra; and KP’s effort to make the multiverse predictable and controllable. This is a manual core-answer assessment, not an independent blind score of every claim. Answers differed in supporting detail and historical coverage. The false local suggestions were not carried into the final answers.

## Per-question measurements

| Question | Arm | Codex tokens | Searches / reads | Warm component sum |
| --- | --- | ---: | ---: | ---: |
| neverember | direct | 165,307 | 2 / 2 | 37.50 s |
| neverember | base | 160,395 | 2 / 2 | 35.17 s |
| neverember | sft | 204,508 | 3 / 2 | 37.31 s |
| soma | direct | 79,539 | 1 / 1 | 18.43 s |
| soma | base | 111,544 | 1 / 2 | 22.95 s |
| soma | sft | 79,543 | 1 / 1 | 19.33 s |
| kp | direct | 77,073 | 1 / 1 | 16.29 s |
| kp | base | 148,624 | 3 / 1 | 27.93 s |
| kp | sft | 77,824 | 1 / 1 | 20.46 s |

## Method and training

Model: `google/gemma-4-E4B-it`, revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. The loaded model has 7,941,100,832 parameters (E4B refers to effective parameters, not total storage). BF16 base; rank-16/alpha-32 LoRA on seven text attention/MLP projections; 34,881,536 trainable parameters; no audio/vision adapters. One pass over the existing 659 six-campaign supervised examples without supplied evidence; learning rate 2e-4, accumulation 4, seed 604. Assistant-only labels were checked; no examples were truncated. This differs from the prior Qwen full-parameter, three-epoch recipe and is not a capacity-only comparison.

Training completed 659 examples in 207.30 seconds, with 16.39 GiB peak PyTorch allocation and finite loss throughout. Both inference arms used the same base/tokenizer, greedy decoding, thinking disabled, and a 120-token cap; all six suggestions stopped naturally.

The direct, untrained-assisted and trained-assisted Codex runs used `gpt-6.2-sol`, medium effort, fresh ephemeral CLI calls, identical instructions, at most three Phandalin prep-wing Mneme searches and two reads of retrieved sources. No prior chat history was supplied. Every action restarts the CLI and resends accumulated history, so token totals include repeated runtime instructions and evidence. They are not unique campaign-text token counts. The three arms ran sequentially in direct/base/SFT order; no randomized replication was performed. The CLI model alias is pinned, not an immutable provider snapshot.

## Data limits and interpretation

The supervised set has limited coverage of these exact questions. A prompt/answer substring audit found one Neverember example about adventurer contracting and one example mentioning both Soma and Adabra, about an earlier blight mission rather than their dispute. KP has more examples, including history in other campaigns. Those training examples cannot teach an absent later event. The existing dataset also has documented residual label-quality concerns. These limits, training schedule, mixed campaign identities and adapter choices remain confounded; this test does not establish the cause of the poor trained answers.

A stronger untrained base was more willing to abstain here, but an abstention did not reduce Codex retrieval work. The trained model was more specific and less reliable. Better training coverage and supervision would need to be tested before increasing scale further. Three familiar questions and one run per arm cannot establish general superiority or a stable speed difference.

## Verification and environment

The first load failed before any training because SDPA was applied to the audio tower. The retry explicitly used SDPA for text and eager attention for audio/vision. Input masking passed before loading; all 659 training losses were finite; all trainable weights were LoRA parameters in the text decoder; frozen input hashes matched; the checkpoint hash is recorded. The training container exited 0 without OOM, with network disabled, no ports and restart disabled. Clef remained running throughout; no serving deployment or campaign index was changed.

The adapter and base weights remain on Spark 2 at `/home/kostadis/gemma4-campaign-v1/`. This local folder contains inputs, scripts, metrics, exact controller prompts/actions/evidence, and answers.

## Artifacts

- [Machine-readable comparison](summary.json)
- [Training verification](training-verification.json)
- [Training coverage audit](training-coverage.json)
- [Untrained suggestions](results/base-suggestions.json)
- [Trained suggestions](results/sft-suggestions.json)
- [Experiment plan](PLAN.md)

- neverember: [direct](controllers/neverember/direct/answer.md), [untrained-assisted](controllers/neverember/base/answer.md), [trained-assisted](controllers/neverember/sft/answer.md)
- soma: [direct](controllers/soma/direct/answer.md), [untrained-assisted](controllers/soma/base/answer.md), [trained-assisted](controllers/soma/sft/answer.md)
- kp: [direct](controllers/kp/direct/answer.md), [untrained-assisted](controllers/kp/base/answer.md), [trained-assisted](controllers/kp/sft/answer.md)

Model and tuning references: [Google model card](https://huggingface.co/google/gemma-4-E4B-it), [Gemma LoRA documentation](https://gemma.ai/tuning/qlora/).
