# Lean 4 Neverwinter Arc Benchmark — Phandalin (Chapters 50–59)

A 10-chapter sequential stress test of **frozen Lean 4 schema + rules + hash-locked chapter ledgers** against **`claude-opus-4-6`** on Phandalin's Neverwinter arc (`050`–`059`, 485 KB, 65 scenes).

## Schema & Rules

- `Neverwinter/Schema.lean` — Frozen, closed inductive types: 33 `Actor`s, 16 `Loc`s, 11 `Item`s, 11 `Secret`s, 4 `LifeState`s (`alive`, `captured`, `sheltered`, `dead`), and 10 `Event` constructors (including D&D-specific `speakWithDead` and `shelter`).
- `Neverwinter/Rules.lean` — Flat association-list `WorldState` (replacing nested closures so kernel `decide` stays O(1) depth per lookup) + `step` enforcing death, captivity, sanctuary, co-location, item conservation, and epistemic provenance.
- `scripts/verify_locks.py` + `locks.json` — SHA-256 locks on `Schema.lean`, `Rules.lean`, and every verified chapter ledger `Neverwinter/Chapters/Ch050.lean` … `Ch059.lean`.

## Results (`results/report.md` & `results/scoreboard.json`)

- **9 / 10 chapters passed Lean 4 kernel `decide` on Attempt 1** (`Ch050`–`Ch057`, `Ch059`) — **268 kernel-verified cited events** across 65 scenes.
- **1 / 10 failed (`Ch058`)** due solely to a missing comma in a multiline Lean struct literal (`scene := "..." \n event := ...`), not an invariant violation.
- **Lean kernel scaling**: `lake build Neverwinter.History` with pure kernel `decide` (`set_option maxRecDepth 20000`) scaled smoothly from **0.40s** (17 events) to **1.70s** (268 events).
- **LLM latency**: `claude-opus-4-6` averaged ~3–5 minutes per ~50 KB chapter.

## Running

```bash
export PATH="$HOME/.elan/bin:$PATH"
python3 scripts/verify_locks.py
lake build Neverwinter.History
```
