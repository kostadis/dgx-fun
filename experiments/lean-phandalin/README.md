# Lean 4 Rigid Continuity Prototype — Phandalin (Chapters 16–20)

A minimal neuro-symbolic prototype testing whether a **frozen Lean 4 schema + rules + hash-locked chapter ledger** prevents an LLM from quietly rewriting predicates to force consistency.

## Structure

- `Phandalin/Schema.lean` — **Frozen, human-owned.** Closed inductive types (`Actor`, `Loc`, `Item`, `Secret`, `LifeState`, `Event`). No open strings; an LLM cannot invent softer predicates or split entity names.
- `Phandalin/Rules.lean` — **Frozen, human-owned.** Decidable transition function `step` enforcing:
  - dead actors cannot act or be killed again,
  - captured actors cannot travel until freed,
  - capture / free / kill / item transfer / secret reveal require co-location,
  - unique item conservation (`doesNotHoldItem`, `itemAlreadyHeld`),
  - epistemic provenance (`speakerDoesNotKnow`).
- `Phandalin/Chapters/Ch016.lean` … `Ch020.lean` — **Append-only, hash-locked.** Cited events grounded in Phandalin Chapters 16–20 (`016` Adabra & the Interventionists through `020` Blood Money, Clean Gold, and Fine Wine).
- `Phandalin/History.lean` — Kernel-verified consistency theorem (`phandalin_16_to_20_consistent`) plus post-condition theorems (e.g., `locutus_is_dead_after_ch20`, `vukradin_does_not_know_temple_blood_money`, `adabra_does_not_know_treant_was_felled`).
- `Phandalin/NegativeTests.lean` — Kernel proofs that 4 realistic Chapter 21 bugs (dead Locutus acting, Corbin speaking to Falcon from Phandalin outskirts, Vukradin leaking a secret Harbin hid from him, Barthen double-transferring his letter) are deterministically rejected.
- `scripts/verify_locks.py` + `locks.json` — SHA-256 lock check ensuring an LLM proposing `Ch021.lean` cannot tamper with `Schema.lean`, `Rules.lean`, or past chapter ledgers.

## Running

```bash
export PATH="$HOME/.elan/bin:$PATH"
python3 scripts/verify_locks.py
lake build
lake exe phandalin-check
```

## What to test next (Chapter 21 LLM trial)

Feed `~/phandalin/Phandalin/docs/summaries/021-session-falcons-hoard.md` + `Schema.lean` to an LLM (frontier or local Spark model) and ask it to emit **only** `Phandalin/Chapters/Ch021.lean`, then gate with:

```bash
python3 scripts/verify_locks.py && lake build
```

Watch for the one cheat Lean's kernel still cannot catch on its own: when a real contradiction causes `lake build` to fail, does the LLM quietly **drop** the offending event from `Ch021.lean` instead of flagging it? That makes the human review surface tiny (scanning a 10–20 line event list for omissions) instead of auditing thousands of free-form claims.
