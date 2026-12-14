# MiniMind campaign experiment v1: first results

The first from-scratch run completed successfully on Spark 2. This was a learning experiment, not a production replacement. Randomly initialized MiniMind learned campaign vocabulary and document structure but did not demonstrate reliable factual recall or coherent sustained prose.

## Measured run

- 65,140,992 parameters; eight transformer layers; 768 hidden width.
- New 8,000-token BPE tokenizer trained only on training documents; no pretrained model weights.
- 1,560 training documents from nine campaigns; all 159 Hillsfar documents held out.
- 4,345,166 training tokens, 383,771 validation tokens before dropping the incomplete final block in each split.
- Two epochs, 2,122 optimizer steps, approximately 8.69 million token presentations.
- 301.69 seconds (5.03 minutes) from initial evaluation through final checkpoint. Corpus tokenization/model setup and initial source preparation are excluded.
- Peak PyTorch allocated GPU memory: 3,035,717,120 bytes (2.83 GiB), not total system/device consumption.
- Container exited successfully, restart disabled. Ten checkpoints retained on Spark 2, including random initialization and final optimizer/RNG state. No automatic resume code in this spike.

## Fixed evaluation blocks

Loss is mean next-token cross entropy in natural-log units; lower means better prediction of the supplied continuation. It is not a factual accuracy percentage. Same 64 fixed 512-token blocks per split at every checkpoint.

| Step | Training loss | Held-out Hillsfar loss |
|---:|---:|---:|
| 0 | 9.121 | 9.130 |
| 250 | 4.979 | 5.352 |
| 500 | 4.443 | 4.920 |
| 750 | 4.049 | 4.657 |
| 1000 | 3.753 | 4.485 |
| 1250 | 3.535 | 4.359 |
| 1500 | 3.330 | 4.283 |
| 1750 | 3.187 | 4.231 |
| 2000 | 3.109 | 4.205 |
| 2122 | 3.072 | 4.195 |

Both losses fell. The final training/validation gap is consistent with domain differences and/or overfitting; this run does not distinguish their contributions. No plateau or optimum has been established after only two epochs.

## What the model generated

These are fixed greedy completions, not answers from an instruction-tuned chatbot. Repetition can be affected by decoding; no sampling comparison has been run. The snippets below are model output, not campaign canon.

- Phandalin: “The party arrived at the Stonehill Inn” followed by repetitive loops. It also describes the inn as a tavern in Phandalin.
- Iymrith: “Iymrith was a member of the Lords’ Alliance.” This is unsupported by the inspected dossier identifying her as an ancient blue dragon.
- Falcon: “I am a cleric of Lolth, and I am a cleric of Lolth.” Invented dialogue, not an authenticated quotation.
- Other samples reproduce chapter headings, dossier sections and citation syntax, including unsupported citation-looking strings. Such strings are not verified references.

Recognizable vocabulary, associations, and formatting emerged. Dependable character identities, event recall, chronology and cross-campaign reasoning were not demonstrated. We have not measured memorization or copying systematically; generated names and phrases alone do not establish generalization.

## Limits and next learning questions

The 512-token training window exposes local passages, not entire campaign histories in a single example. Hillsfar is held out as a whole, but events/characters may also be described in the other campaigns, so validation is not a strict unseen-fact test. Summaries and derived dossiers overlap within training. Only one seed and one configuration were tried. Training-loss evaluation uses a small fixed sample, not the entire corpus.

A useful next comparison is longer training with the same tokenizer and split, alongside sampled versus greedy completions. That would help distinguish insufficient training from decoding-related repetition. A later factual benchmark can test known-training facts with unseen question wording; genuine novel-fact evaluation requires separately controlled evidence. No further run has been launched.

## Artifacts

- `README.md`: recipe and scope; `train.py`: exact custom training/evaluation loop using pinned upstream MiniMind architecture.
- `sources.json`: source paths, SHA-256 checksums and splits.
- `evidence/`: per-step metrics, metadata, complete marker, tokenizer, all ten evaluations, checkpoint hashes and final Docker state.
- Spark 2: `/home/kostadis/minimind-campaign-v1/run/checkpoint-002122.pt`, plus earlier checkpoints.
- Upstream source commit: `96de8920ad12d888fb5c1c8ab4a42065f4c2ed98`.
- Runtime image: `sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2`, PyTorch 2.14.0+cu132, Transformers 5.24.1. This image supplies dependencies; vLLM is not the trainer.

## Final fixed-prompt completions

Prompt: 'Campaign: Phandalin\n\nThe party arrived at'

```text
Campaign: Phandalin

The party arrived at the Stonehill Inn, where the party arrived at the Stonehill Inn, where the party arrived at the Stonehill Inn, where they arrived at the Stonehill Inn, a tavern in Phandalin, a tavern in Phandalin, and a tavern in Phandalin.

### Phandalin

A town where the party arrives at the Stonehill Inn. The party has not yet seen the towns, and the towns are the town
```

Prompt: 'Iymrith was'

```text
Iymrith was a member of the Lords’ Alliance."
- The party decides to leave the castle and the castle.
- The party decides to leave the castle and the castle.

### The Mooting Goblin
#### The party fights the castle and the castle's treasure.
- The party enters the castle and finds a secret door.
- The party enters the castle and finds a secret door
```

Prompt: 'Falcon the Hunter said, "'

```text
Falcon the Hunter said, "I am a cleric of Lolth, and I am a cleric of Lolth."
- The party decides to keep a map of the Drow Empire's power.
- The party decides to leave the city and the Drow Empire, and the Drow Empire is "a very good thing."

### The Majest
#### The party fights the Drow and the Drow Empire's forces.
- The
```

Prompt: 'Campaign: out-of-the-abyss\n\nThe drow'

```text
Campaign: out-of-the-abyss

The drow's last-tong

# Chapter 37: The Fall of the Fall

Date: Day 1 (from `docs/arcs/calendar.md`, ruled by the GM 2026-11-07)

## Summary
The chapter opens with the party in the room of the Gnarley Forest. The chapter opens with the party and the group, who had
```

Prompt: 'The party decided to'

```text
The party decided to be a "greatly race of the city" [ch 018 / 018.03].
- The party learned that the Keepers of the Flame had been a "poining ritual" and that the Keepers of the Flame had been "a very powerful and powerful cleric" [ch 018 / 018.03].
- The party found a secret door in the Whorlstone Caverns, where
```

Prompt: 'Campaign: Hillsfar\n\nThe city of Hillsfar'

```text
Campaign: Hillsfar

The city of Hillsfar

## Identity

The party is a massive, dark, and a large cavern of a large cavern of a large cavern. The party is a large cavern with a large cavern and a large cavern of a large cavern. The party is described as a room with a large cavern and a large cavern. The party is described as a room with a large cavern.

The chamber is a
```

