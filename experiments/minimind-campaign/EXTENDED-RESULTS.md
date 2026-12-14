# MiniMind extended training: six total epochs

The retry completed all four additional epochs (4,244 optimizer steps) in 575.59 seconds, or 9.59 minutes. The model has now completed six total epochs, 6,366 optimizer steps. This remains a from-scratch campaign learning experiment, not a production replacement.

## Finding

Training prediction improved while held-out Hillsfar prediction worsened at every saved additional-epoch checkpoint. This is consistent with overfitting to the training corpus under this continuation recipe. It does not establish the best attainable result for this architecture, dataset, or another training schedule.

| Total epochs | Fixed training-block loss | Fixed held-out loss |
|---:|---:|---:|
| 2 | 3.072 | 4.195 |
| 3 | 2.726 | 4.211 |
| 4 | 2.319 | 4.267 |
| 5 | 2.014 | 4.389 |
| 6 | 1.862 | 4.512 |

Loss is next-token cross entropy, not factual accuracy. The same 64 fixed blocks per split were used throughout. The gap could reflect several factors, including repeated source material and campaign differences; this single run cannot isolate their effects. These results give no evidence that six passes produce better generalization than the two-pass checkpoint.

## Text generation

Both baseline and final model were evaluated on the same six prompts with greedy decoding and temperature 0.8 / top-k 40 sampling. Sampling used one fixed seed per prompt. Visually, sampling reduced some severe loops already present in the two-pass baseline, but neither decoding method produced dependable campaign facts. This is a small qualitative comparison, not a robust factual benchmark or a broad decoding study.

At six epochs:

- The Phandalin samples contain names such as Vukradin, Soma and Valphine, as well as locations such as the Woodland Manse and Wayside Inn. Recognizable names alone do not establish accurate relationships or events.
- Greedy completion of “Iymrith was” calls her “a good person but a dwarf cleric”; this contradicts the inspected source dossier identifying her as an ancient blue dragon. The sampled completion is also incoherent.
- Falcon's sampled continuation introduces Strahd and other characters without grounded justification.
- Hillsfar prompts generate dossier formatting and citation-like strings rather than a reliable description of the city. Generated citations were not verified.
- The model also imitates editorial boilerplate. At four epochs a sample included an “Enhanced summary derived from…” passage. Data cleaning is a separate future variable, not changed during this run.

We did not measure verbatim memorization systematically. Improved training loss means better prediction of familiar source text; it does not prove exact memorization, and it does not prove factual understanding. The 512-token training window and lack of instruction tuning remain important limits.

## Continuation and interruption

The original continuation was interrupted by a host reboot before its first new epoch checkpoint (exit 255, OOMKilled=false, last printed step 880). The reboot's cause was not established. Original output remains in `run-extended` for inspection. The retry restarted from the intact original two-epoch checkpoint, not from unsaved partial progress. It reproduced both original evaluation losses and all six greedy completions exactly before continuing.

Training data, tokenizer, architecture and batch settings were unchanged. The continuation used a new lower learning-rate schedule (peak 0.0001, floor 0.00001), so this is a continuation-recipe experiment, not a pure duration-only intervention. Retry memory cap was 8 GiB with no swap, compared with the interrupted attempt's 16 GiB. Peak PyTorch allocation was approximately 2.83 GiB. No service was stopped or reconfigured by this experiment; Clef remained running during the retry.

## Artifacts and verification

- `EXTENDED-PROTOCOL.md`, `extend.py`: recipe and code.
- `evidence-extended-retry/`: all five checkpoint evaluations, metadata, 4,244 finite training-step records, successful completion marker, checkpoint hashes and final Docker state.
- Spark 2: `/home/kostadis/minimind-campaign-v1/run-extended-retry/checkpoint-004244.pt`, plus baseline and intermediate epoch checkpoints. These are raw training checkpoints, not a deployed chat service.
- `minimind-campaign-extended-retry` exited 0, restart disabled. Original artifacts retained. No training process remains from this retry.

## Final completions (unedited, including errors)

### greedy: 'Campaign: Phandalin\n\nThe party arrived at'

```text
Campaign: Phandalin

The party arrived at the Woodland Manse, where they encountered the Woodland Manse. Soma’s Staff and the Boots of Elvenkind, the Rat-Tusk Ogre, and the Wayside Inn. The party was greeted with surprise and a long, bundling with the Wayside Inn. The party was left in the Woodland Manse, where the party had previously encountered a group of orcs and an
```

### greedy: 'Iymrith was'

```text
Iymrith was a good person but a dwarf cleric I can speak.”
- The party agrees to return to Phandalin before departing with the town.

### The Confrontation
#### The party returns to the Lionshield Coster to Neverwinter and is greeted by a mysterious, unstable house.
- The party arrives at the Stonehill Inn and is greeted by the party’s report of the Lionshield Coster
```

### greedy: 'Falcon the Hunter said, "'

```text
Falcon the Hunter said, "I am not a demon."

### The map
#### The party enters a room that is "a little bit of a mess."
- The party enters the room and finds a room full of zombies.
- They discover a room with a room full of zombies and a room full of zombies.
- They find a room with a room with a door to the north, a room
```

### greedy: 'Campaign: out-of-the-abyss\n\nThe drow'

```text
Campaign: out-of-the-abyss

The drow, the party, and the Avowed — the Avowed

## Summary

### Candlekeep

A sentient, sentient-longued city of Candlekeep and the Avowed of Candlekeep. The party member noted that the Avowed had been expensive enough to make the party's own academic research was to be found. The party noted that the Avowed had been the only person who had been left in the middle
```

### greedy: 'The party decided to'

```text
The party decided to go to the second level and then back to the second level of the temple. The party had already used the temple as a way to escape.
- The DM: "the last time you had to do was to be the new leader, you know, the power of Earth and Fire Temple forces that you have to go find out and then kill the temple, and then you will go find out
```

### greedy: 'Campaign: Hillsfar\n\nThe city of Hillsfar'

```text
Campaign: Hillsfar

The city of Hillsfar

## Identity
Gilzuhn is a Harper agent of the Lords of Waterdeep; the First Faction has not yet killed. [ch 036 / entry; ch 036 / 036.05]

## Personality and Motivations
The supplied summaries do not establish his personality or motivations. The summaries do not establish his personality or personal motivations. [ch 036 / entry; ch 036 /
```

### sampled: 'Campaign: Phandalin\n\nThe party arrived at'

```text
Campaign: Phandalin

The party arrived at the dragon and asked about the dragon. Then says they would find a dragon, a dragon, and the party if they can locate the dragon. Vukradin also notes that the dragon has nothing to understand the name, and the dragon can find anything useful for him. Soma argues that the dragon does not understand, and Valphine rolls a natural 1, and Vukradin’s first attempt at to use Va
```

### sampled: 'Iymrith was'

```text
Iymrith was a moment of tiester" — and he, in the creature's mind sailed up and ran down. Vardis, not Orsik, shouted, "Ah yes, the Doomfather! Go outside!" and bore his blade and Thistle followed the gong with his bow, Unla Key struck it twice and swung it off, and the creature collapsed in from it, blocking
```

### sampled: 'Falcon the Hunter said, "'

```text
Falcon the Hunter said, "This is what happens when you do the job to do." When Merrin asks for an oath, she sighs and points out a question of "the unparalleched good cleric who will be pleased with all of Strahd’s plans." She tells Slerdax, "Do you know that Strahd will be delighted that the revenant will be pleased with the idea that we could kill him all?" The
```

### sampled: 'Campaign: out-of-the-abyss\n\nThe drow'

```text
Campaign: out-of-the-abyss

The drow scout, along with several far armour — the former guard with a wage, his two eye mail ape feud. The party immediately clarified that his own reputation may be more urgent than herescers, so the drow could never find something else. Academically, the drow said only, looked into the dark as he declared that he was not lying but sobery
```

### sampled: 'The party decided to'

```text
The party decided to wait back to the last of the Temple of Elemental Evil. The party was the other way the session ended when Calmer asked where they were.

## Scenes
### 027.01 The Chimera's Symbol
#### The party fights the Greater Temple of Elemental Evil and strikes with Calmer at the table, the Air Temple's leader, and a pair of bugbears.
- The party was
```

### sampled: 'Campaign: Hillsfar\n\nThe city of Hillsfar'

```text
Campaign: Hillsfar

The city of Hillsfar

## Identity
Vamna Szassovia is a member of the Emerald Enclave; Delaan Winterstalker and Malfire as part of the alliance. [ch 036 / 036.04]

## Personality and Motivations
His recollection states that the cult has made him an offer. She gives him advice and says that the party must be the better decision without it. [
```

