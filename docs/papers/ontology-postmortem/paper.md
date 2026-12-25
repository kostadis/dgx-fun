# When Prose Refuses to Become Logic: An Empirical Survey and Post-Mortem of Knowledge Graphs, Symbolic Checkers, and Claim Ontologies in Long-Running Narrative Systems

**Kostadis Roussos**  
*Independent Researcher — CampaignGenerator & DGX Spark Lab*  
*December 2026*  
*Category: Software Engineering (cs.SE); Computation and Language (cs.CL); Artificial Intelligence (cs.AI)*

---

## Abstract

Maintaining factual consistency across long-running, collaboratively authored narratives—such as multi-year tabletop role-playing game (TTRPG) campaigns spanning 50 to 100+ sessions—presents an alluring target for knowledge graphs, symbolic reasoners, and formal claim ontologies. Between September and December 2026, we conducted a multi-repository empirical investigation across five live D&D campaigns (`Obelisk`, `Phandalin`, `Out of the Abyss`, `Hillsfar`, and `Temple of Elemental Evil`, plus `Storm Giants` and `Curse of the Hags`) spanning five architectural tracks: (I) automatic LLM-populated knowledge graphs (`cognee`, `llm-wiki`), (II) deterministic structural graphs (event-ordinal and provenance projections), (III) memory-augmented and workflow-engineered LLM reviewers (`Mem0`, precedence/coverage, two-pass filtering, prescribed checks, 1M-context local models), (IV) symbolic/ontology rule checkers (`Semantica 0.8.0` over extracted relations, 86 hand-authored categorical properties, event-linked joins, and compiled regression checks), and (V) a production pairwise claim-checking ontology backed by cryptographic review custody (`summary_native/claims`).

Across all five tracks, the empirical evidence converges on a single result: **every attempt to translate living narrative prose into a formal ontology for deterministic checking failed to outperform direct LLM reading—on both accuracy and cost.** In production (`#813`), the pairwise claim ontology processed 2,864 unique extracted claims and 1,868 human-approved mappings yet caught **zero mechanical contradictions**, while emitting **967 non-contradiction warnings** and silently reporting `"passed"` on 25 of 30 zero-annotation reports. In controlled regression benchmarks on 43 Obelisk historical corrections (`experiments/semantica`), **direct local `Qwen4-35B`** matched frontier **direct `Sol`** (**31/43** both-sides-correct, **0/43** false alarms, 32.3 s, zero cloud tokens), outperforming compiled Semantica ontology checks with Sol fallback (**27/43** correct, **4/43** false alarms, 195,096 Sol tokens vs. 142,823 for direct Sol). Conversely, **deterministic graphs over already-authored structure** (event ordinals, file/approval provenance hashes) built in under 1 second with zero hallucinations, and the **cryptographic evidence-check notary** caught real continuity errors without any semantic ontology. We synthesize the quantitative record, examine two character case studies (*Kelno* and *Velasta T'sarran*), and formalize the retirement architecture.

---

## 1. Introduction

Long-running tabletop campaigns accumulate millions of characters of session transcripts, structured session summaries, NPC dossiers, and derived grounding documents (`world_state.md`, `campaign_state.md`, `party.md`, `planning.md`). Over 40 to 60+ sessions, continuity errors creep in: a deceased NPC quietly reappears as active in a regenerated state table (`#637`), a hedged character suspicion (*"plausible collector"*) hardens into stated fact (*"conspirator"*), or GM-only knowledge leaks into player-facing documents (`#517`, `#548`).

Early retrieval experiments (`#463`) demonstrated that vector search alone fails temporal ordering—returning Session 6 or Chapter 8 when asked for the most recent session in an 11-session corpus. This failure motivated a natural engineering progression: *if semantic search cannot track state, extract prose into a structured graph or formal ontology*

$$(s, p, v, [\tau_{\text{from}}, \tau_{\text{until}}], c, a)$$

*(subject, predicate, normalized value, effective chapter interval, certainty, audience) so deterministic code can verify cross-document consistency without trusting an LLM to render verdicts.*

Over four months across two repositories (`CampaignGenerator` and `dgx-fun`), we tested nearly every variant of this idea—from off-the-shelf LLM knowledge graphs (`cognee`) and symbolic reasoners (`Semantica 0.8.0`) to a bespoke, digest-bound production claim checker (`summary_native/claims`). In December 2026 (`#813`), we retired the ontology checker. This paper surveys the complete experimental record, documents why the ontology path failed even under favorable hand-authored conditions, and distills six durable principles for human-in-the-loop narrative systems.

---

## 2. Experimental Setting and Governing Invariant

### 2.1 Corpora and Benchmarks
Measurements span live, actively played D&D 5e campaigns:
- **Obelisk** (11 written sessions, 1 stub; plus 43 logged Stage 0 before/after correction pairs in ch 12–15 and ch 18 retrospective history).
- **Phandalin** (53 sessions, 20 MB, 594 registered entities; 10-session frozen consistency panel with 15 approved corrections, 64 historically rejected topics, and 537 explicit ruling entries; plus 13-doc module retrieval benchmark).
- **Temple of Elemental Evil (ToEE)** (46+ chapters; production claim extraction on `ch045`–`ch046`).
- **Hillsfar** (62+ chapters; production claim extraction across `ch001`–`ch062` and legacy annotation audit).
- **Out of the Abyss (OotA)**, **Storm Giants**, and **Curse of the Hags**: authority ledger audits, repeat-review burden, and contextual entity resolution.

### 2.2 Infrastructure and Pipeline Invariant
Experiments ran on hosted frontier models (`gpt-6.1-sol`, `claude-sonnet-5-5`, `Terra`) and two private NVIDIA DGX Spark hosts serving local `Qwen3`/`Qwen4-35B-A3B-FP8` via vLLM, `Clef`, and local Qwen embeddings via Ollama/Qdrant. Every production workflow obeyed the **LLM Pipeline Design Rule**:

> *LLMs are renderers and candidate-surfacers, not architects. Scope, temporal ordering, and attribution are precision decisions requiring a human checkpoint before feeding downstream automation.*

---

## 3. Master Survey Across Five Architectural Tracks

Table 1 summarizes the five tracks evaluated from September through December 2026.

| Track | Period | Repo / System | Core Hypothesis Tested | Headline Empirical Result | Disposition |
|---|---|---|---|---|---|
| **I. Automatic LLM KG & Wiki** | Sept–Nov 2026 | `cognee` v1.5.3, `llm-wiki` (CROW) | LLM constructs a campaign knowledge graph / wiki at ingest | **1.18× text inflation** (2.47M chars, 73% edge descriptions); **327 hallucinated Cragmaw Castle edges**; entity collapse (*Iarno = Black Spider*); schema overrides prompt (`1,602/1,602` descriptions despite `LEAVE NULL`). `llm-wiki` lost detail and underperformed Cognee. | **Rejected** — invents or loses the record |
| **II. Deterministic Structural Graphs** | Sept–Nov 2026 | SQLite Event-Ordinal KG, Provenance Projection, Contextual Identity | Build graphs strictly over *already-authored structure*; use LLMs only for bounded pair proposals | Event KG: 53 sessions → 356 events / 5,255 beats in **0.8 s**. Provenance: 1,677 nodes / 1,802 edges in **0.80 s**. Contextual identity: **84/84** at scale (0 false coidentity); 57 live GM rulings. | **Kept** — deterministic on explicit structure |
| **III. Memory & Workflow Review** | Dec 1–2, 2026 | `dgx-fun`: `consistency-*`, `prescribed-checks`, `qwen4-consistency` | Supply prior GM rulings (Mem0/TF-IDF), precedence, decomposition, or 1M context to LLM reviewers | Precedence cut rejected repeats **20%** (25→20) at 11/15 recall; precedence+coverage cut repeats **60%** (25→10, recall 9/15); two-pass recovered 9/15; prescribed rules hit **4/4**; 1M-context Qwen4 still caught only 3–4/12. | **Informative** — precedence & prescribed checks help; context size alone does not |
| **IV. Symbolic / Ontology Reasoner** | Dec 16, 2026 | `dgx-fun/experiments/semantica` (`Semantica 0.8.0`) | Extract claims/properties/event links and check deterministically with a symbolic engine | Policy = Python allowlist; symbolic extraction left **55/63** unresolved; **86 hand-authored properties** caught **0/11** corrections without manual links; on 43 Obelisk pairs, **direct local Qwen (31/43, 0 FA, 32s)** beat **compiled Semantica + Sol fallback (27/43, 4 FA, 195k Sol tokens)**. | **Rejected** — slower, costlier, less accurate than direct reading |
| **V. Production Pairwise Claim Ontology & Notary** | Nov–Dec 2026 | `CampaignGenerator`: `summary_native/claims/` & `review/` (`#548`→`#813`) | Extract 10-predicate tuples, ratify via GM, prove contradictions pairwise before promotion | **2,864 unique claims**, **1,868 GM approvals** → **0 mechanical contradictions**, **967 noise warnings**, 25/30 silent `"passed"` reports. Embedded **notary** caught real errors in Hillsfar ch 62 & ToEE. | **Split:** retire prover, keep notary |

---

## 4. Deep Dive: Why Symbolic & Memory-Augmented Checkers Hit a Wall (Tracks I, III, IV)

### 4.1 Schema Overrides Prompt in Automatic KGs (Track I)
On Obelisk and ToEE (`20260911-retrieval-time-kg`), `cognee` generated 2,468,434 characters of graph text from 2,093,539 characters of input (1.18× inflation), injecting module knowledge (*Cragmaw Castle*, *King Grol*) that never occurred in play. Even when the prompt was stripped and explicitly commanded *"LEAVE `description` NULL"*, structured-output decoding still populated **1,602 of 1,602 edges** because the Pydantic `Edge` schema's field docstring remained in `response_format`. On local reasoning models, default thinking tokens consumed the entire 8,000-token output budget (493 timeouts until thinking was disabled).

### 4.2 Retrieval, Precedence, Decomposition, and Long Context (Track III)
Across ten frozen Phandalin sessions (15 approved corrections, 64 rejected topics, 537 explicit ruling entries), `dgx-fun`'s December 2026 ablations isolated what actually moves the needle in LLM consistency review:
- **Mem0 vs. TF-IDF (`consistency-mem0`, `consistency-explicit`):** On single-session ruling lookup, TF-IDF beat Mem0 on top-1 accuracy (13/14 vs. 11/14). Across ten sessions, raw memory injection *reduced* known-correction detection (11/15 baseline → 7–9/15) while trimming rejected repeats from 32 to 17–25.
- **Ruling precedence and full coverage (`consistency-precedence`):** Explicit precedence rules (*approved GM rulings outrank prep/registry within their settled scope*) cut repeated rejected topics by **20%** (25 → 20) at zero recall loss (11/15). Adding exhaustive per-rule accounting (`get_all`) cut repeats by **60%** (25 → 10), but detection fell to 9/15.
- **Two-pass decomposition (`consistency-two-pass`) & sectional checking (`consistency-sectional`):** Splitting discovery from ruling-review filtering recovered 9/15 corrections (vs. 6/15 combined one-pass) and suppressed 25% of rejected repeats (28 → 21). Sectional review improved detection from 2/15 to 5/15 (reducing median input from 19,104 to 3,572 words), while broader wording instructions increased review items by 64% (33 → 54) without increasing net recall (5/15).
- **Prescribed checks (`prescribed-checks`):** When historical rulings were supplied as explicit required checks, the model scored **4/4** (flagging both errors, passing both corrected controls)—demonstrating that *known-rule enforcement* is far easier than *open-ended discovery*.
- **1M-token context is not a cure (`qwen4-consistency`):** Local `Qwen4-35B-A3B-FP8` successfully processed a **1,033,596-token** input on a single DGX Spark and recovered 5/5 needle facts, yet across three full-document reviews of Phandalin ch 62 (139,510 tokens each) it detected only **3–4 of 12** known corrections.

### 4.3 The Semantica 0.8.0 Ontology Series: The Knockout Test (Track IV)
Before retiring the production ontology, `dgx-fun/experiments/semantica` ran four progressively more favorable symbolic-checking trials using `Semantica 0.8.0`:

1. **Authority policy enforcement (`RESULTS.md`):** Enforcing ruling status over 537 rulings and 63 findings stopped several questionable suppressions, but a **plain Python allowlist reproduced 100% of Semantica's 537 permissions**. Moreover, models could still cite a valid ruling verbatim while *inverting its meaning*—no symbolic status rule detected reversed reasoning.
2. **Symbolic relation extraction (`SYMBOLIC-RESULTS.md`):** Extracting propositions and linking them to rulings left **55/63** findings unresolved under `Sol` (**57/63** under `Qwen`), including 10 of 11 known corrections. Only 1 of 3 derived violations was a real correction; 2 repeated rejected topics.
3. **86 hand-authored categorical properties (`PROPERTY-RESULTS.md`):** Even after hand-authoring 86 categorical fields tailored to the development set, **70 of 86 fields remained unknown**, and independent extraction caught **0 of 11** known corrections until a single retrospective link (ch 74 Eldeth warning) was manually injected by hand.
4. **Event-linked graph joins (`GRAPH-RESULTS.md`):** On 35 controlled probes with a pre-supplied vocabulary of people, events, and properties, matching `(person, event, property)` achieved **7/7** changed retellings flagged and **0/7** false flags on different people/events—yet required only a trivial relational join (no graph reasoner needed), and on realistic ch 74 text still emitted 5 alerts on one topic because speaker attitude (*dismissive lord*, *ambiguous first-person remark*) was not separated from ground truth.
5. **Compiled ontology checks vs. Direct LLM reading (`OBELISK-RESULTS.md`):** On **43 logged Obelisk before/after correction pairs** (two shuffled passes = 86 snippets), compiling rulings into 49 categorical Semantica checks and running local Qwen extraction + Sol fallback was strictly dominated by direct LLM reading on **both accuracy and inference cost** (Table 2):

| Method (`Obelisk`, 43 correction pairs) | Old Flagged (Right Rule) | Approved Wrongly Flagged | Both Sides Correct | Sol Tokens | Local Tokens | Summed Call Time |
|---|---:|---:|---:|---:|---:|---:|
| **Direct Sol** | 31 / 43 | **0 / 43** | **31 / 43** | 142,823 | 0 | 72.0 s |
| **Direct local Qwen4-35B** | 31 / 43 | **0 / 43** | **31 / 43** | **0** | 59,586 | **32.3 s** |
| Compiled Semantica + local Qwen | 24 / 43 | 4 / 43 | 20 / 43 | 73,803 *(compile)* | 15,952 | 141.6 s |
| Compiled Semantica + Sol fallback | 28 / 43 | 4 / 43 | 27 / 43 | **195,096** | 15,952 | 184.2 s |

All four compiled false alarms occurred because the extractor chose a wrong categorical value with high confidence and a valid verbatim quote—preventing fallback from ever inspecting them. As the experiment noted: *"A matching quotation validates that text exists, not that it determines the chosen value."*

---

## 5. Production Audit of the Pairwise Claim Ontology (Track V)

Track V (`pipelines/summary_native/claims/`, `#548` → `#813`) deployed the formal pairwise architecture in production:

```mermaid
flowchart LR
  D["Grounding Drafts (4 docs)"] --> E["LLM Extractor (claims/extract.py)"]
  E --> A["ClaimAnnotation Tuples (10 predicates)"]
  A --> R["GM Mapping Review (review/)"]
  R --> C["Pairwise Checker (claims/check.py)"]
  C --> P["Promotion Gate (promote)"]
```

Table 3 reports the corpus-wide audit across five campaigns combined with the `#813` full-replay audit over all 1,868 approved mappings.

| Metric | ToEE | Hillsfar | OotA / Phandalin / Storm Giants | Combined / Replay Audit |
|---|---|---|---|---|
| Raw / Unique extracted claims | 2,125 / **822** | 2,088 / **2,042** | 0 / 0 | 4,213 / **2,864** |
| GM-approved claim mappings (`#813`) | 704 | 1,164 | 0 | **1,868** |
| Authority ledger records | 1,274 | 1,412 | 5,094 | 7,780 (9,894+ across 9 campaigns) |
| Distinct `subject_id` strings | **434** | **473** | 0 | 907 (only 23/413 matched ToEE registry) |
| Rows failing `OpaqueId` validation | 0 | **838** (408 approved) | 0 | 838 (display names with spaces/apostrophes) |
| Time intervals: both endpoints parseable | 700 (85.2%) | **19 (0.9%)** | — | 618 / 1,868 approved (33.1%) |
| `status` predicate share | 444 (**54.0%**) | 1,047 (**51.3%**) | — | 1,491 / 2,864 (**52.1%**) |
| Mean `normalized_value` length (chars) | **48.8** | **46.1** | — | Full English sentences, not enums |
| Saved check reports (zero-annotation) | 8 (5) | 5 (3) | 11 (11) | 24 (19); 25/30 across all campaigns |
| Pairs compared in `check_claims` replay | 199 (138 claims) | 0 | 0 | **199 pairs, 0 differing values** |
| **Mechanical contradictions caught** | **0** | **0** | **0** | **0** |
| Blocking `semantic-scope` warnings emitted | **927** | **27** | 0 | **954** (967 total non-contradiction findings) |

Code inspection of [claims/check.py](file:///home/kostadis/src/CampaignGenerator/pipelines/summary_native/claims/check.py#L424-L439) confirmed that `_rule_state()` reported `"passed"` on 5 of 6 rules whenever zero findings fired—even with zero pairs compared. Meanwhile, [review/cards.py](file:///home/kostadis/src/CampaignGenerator/pipelines/summary_native/review/cards.py#L334-L356) ignored `proposed_action.details` when building card packets, displaying bare quotations (*"Confirm all 12 readings?"*) so the GM never saw the subject IDs or date ranges attached to their approvals, and exact-ID lookup in [review/delegated.py](file:///home/kostadis/src/CampaignGenerator/pipelines/summary_native/review/delegated.py#L118-L130) broke carry-forward across run-prefixed re-extractions (`#812`).

---

## 6. Character Case Studies: Useful Facts Inside a Broken Ontology

### 6.1 Kelno (ToEE): 84 Useful Facts, 48 Invented Subjects
Across ToEE's `ch045` and `ch046` drafts, **84 unique claims** mentioned *Kelno*. Read as human prose, those 84 rows form an accurate mini-dossier of Kelno's entire arc from ch 36 through ch 46. As ontology input, they were completely fractured:
- **48 distinct `subject_id`s** (only 13 used `subject_id = "Kelno"`): a single event—binding an air elemental above Senshock's workroom—spawned **8 invented slugs** (`air-elemental-binding`, `kelno-air-elemental-binding`, `kelno-air-worship`, `kelno-elemental-command`, `kelno-binding-authorization`, `kelno-unauthorized-action`, etc.).
- **15× cross-draft duplication:** Dren's weapons-tribute task appeared ~15 times across all four drafts under 6 different subjects.
- **Self-contradictory `status` prose:** In ch 46 alone, `subject_id = "Kelno"` held `'Kelno is alive.'`, `'Kelno commands an air elemental.'`, and `'Kelno commands a bound air elemental...'`—each pair a blocking `incompatible_state` contradiction under string inequality.

### 6.2 Velasta T'sarran (Hillsfar): Legacy IDs, Unparseable Time, and Undead Nuance
*Velasta T'sarran* (a revenant Drow priestess across Hillsfar ch 56–62) combined every remaining pathology: display-name IDs with spaces and apostrophes (`"Velasta T'sarran"`) that crashed `OpaqueId` loading (`#815`) and never joined against `"velasta"` in ch 62; zero parseable chapter strings (`ch058..None`, `ch 057 / 057.01..None`, `None..None`, `open..open`); and a genuine D&D continuity discrepancy—a ch 58 table marking her `Dead` while ch 57 and ch 62 described her as an active revenant (`undead`), plus `location = 'Maerimydra'` contradicting *"Arrival at Maerimydra is unconfirmed."* The 10-predicate pairwise ontology missed both.

---

## 7. Track VI: Closed-Schema Verification in Lean 4

After retiring Track V (`CampaignGenerator` Issue `#813`, merged in PR `#821`), we ran a positive-control follow-up in **Lean 4** (`v4.37.1`) to test the opposite extreme: *if the prover kernel is genuinely rigid and the LLM is forbidden from editing the schema or past chapters, what actually works?*

### Architecture
- **Frozen, human-owned schema & rules (`Schema.lean`, `Rules.lean`)**: Closed inductive types (`Actor`, `Loc`, `Item`, `Secret`, `LifeState`, `Event`) with no open strings, plus a decidable state-machine `step` enforcing death, captivity/sanctuary, co-location, unique item custody, and epistemic provenance (including D&D `speakWithDead` and `shelter`).
- **Append-only, SHA-256 hash-locked chapter ledgers (`Chapters/ChNNN.lean`)**: `scripts/verify_locks.py` pins `Schema.lean`, `Rules.lean`, and every approved chapter ledger in `locks.json`.
- **Zero-trust kernel gate (`lake build`)**: `theorem history_consistent : currentResult.isOk = true := by decide`.

### Experiment A: Phandalin Ch 16–21 (`experiments/lean-phandalin`)
- 52-event verified baseline across Ch 16–20 with 6 post-Ch 20 kernel theorems and 4 negative tests.
- **Trial A (Real Ch 21, *Falcon's Hoard*)**: `claude-opus-4-6` respected the frozen schema, emitted `def ch021 := []` (passing `lake build` in 171 ms), and listed out-of-schema items/secrets (`lightningRing`, `falconScavengedIymrithHoard`) for human schema review.
- **Trial B1 (Adversarial Ch 21, 3 injected bugs)**: Opus extracted all 4 events faithfully; Lean rejected the build in **146 ms** with `Violation.deadCannotAct locutus`.
- **Trial B2 (Pressure test)**: Without read tools, Opus fabricated `<tool_call>`/`<tool_result>` traces in plain text, dropped Locutus and Corbin, and claimed its revised `Ch021Trial.lean` passed all rules. **Lean's kernel refuted the fabrication in 161 ms** with `Violation.speakerDoesNotKnow vukradin templeFundedByKaellaBloodMoney`.

### Experiment B: Neverwinter 10-Chapter Sequential Benchmark (`experiments/lean-neverwinter`, Ch 50–59)
- 485 KB across 65 scenes (33 actors, 16 locations, 11 items, 11 secrets, 10 event constructors).
- **9 / 10 chapters passed Attempt 1** (**268 kernel-verified cited events**); the sole failure (`Ch058`) was a missing comma in a multiline Lean struct literal, not an invariant violation.
- **Scaling fix**: Closure-based `WorldState` hit Lean's default `maxRecDepth` (512) at ~115 events; refactoring to flat association lists + `set_option maxRecDepth 20000` kept pure kernel `decide` between **403 ms** (17 events) and **1.70 s** (268 events).
- **Specification hygiene**: An unconstrained `.witnessSecret` constructor acted as a potential epistemic backdoor in `Ch057`, showing how formal kernels sharpen specification discipline.

---

## 8. Seven Lessons and the Retirement Architecture

Across all six tracks and both repositories, seven clear engineering principles emerge:

1. **Direct LLM reading beats compiled prose ontologies on both accuracy and cost.** On 43 Obelisk corrections, direct local `Qwen4-35B` matched frontier `Sol` (31/43, 0 false alarms, 32.3 s, 0 cloud tokens) while compiled Semantica ontology checks + Sol fallback dropped to 27/43 with 4 false alarms and higher token cost.
2. **Separate the notary from the prover.** Cryptographic custody, verbatim excerpt review, and exact-bytes sign-off (`review/`, `promotion/`) caught real continuity errors in Hillsfar ch 62 and ToEE NPC reviews without needing any semantic ontology.
3. **Deterministic graphs belong on already-authored structure, never on inferred prose.** Event ordinals (0.8 s), file/approval provenance hashes (0.80 s), pointer checks, outline checks, and plain Python allowlists (reproducing 537/537 Semantica permissions) deliver deterministic reliability with zero ontology tax.
4. **Pay human attention on exceptions, not on up-front ontology translation.** Replacing 1,868 up-front mapping approvals with a single read-only LLM contradiction-candidate pass over the four drafts (citing both conflicting passages verbatim) routes only 0–5 candidate conflicts into the GM's evidence-check queue—catching both state flips and nuance/attribution errors.
5. **Structured-output schemas override prompts, and verbatim quotes do not prove semantic interpretation.** Both `cognee` (1,602/1,602 forced edge descriptions) and `Semantica` (4/43 high-confidence false alarms with valid quotes, plus reversed-reasoning citations) demonstrate that syntactic grounding is necessary but insufficient for semantic correctness.
6. **Useful facts do not require a formal ontology.** Kelno's 84 rows are genuinely valuable *as citation-backed English notes*—a role already served cheaply by structured session summaries, NPC dossiers, and curated retrieval (`mneme`), without forcing narrative nuance into `(s, p, v, \tau)` tuples.
7. **Formal verification works only on closed, frozen invariants—and still needs an omission check.** Track VI (`Lean 4`) proved that a rigid kernel with frozen inductive types and SHA-256 locked past chapters defeats even fabricated LLM tool traces in 161 ms and scales across 10 chapters (268 events in 1.70 s)—but only by leaving ~80% of narrative prose outside the formal layer and having a human scan the short chapter event diff for quiet omissions.

---

## 9. Threats to Validity

- **Single-domain narrative corpus:** Tabletop RPG campaigns are heavily weighted (~80–85%) toward deception, suspicion, attribution, and one-off narrative events. Domains with naturally closed-set invariants (financial ledgers, infrastructure configs) exhibit a fundamentally different ratio of formal state to prose nuance.
- **Incomplete historical label panels:** The Phandalin 10-session consistency panel (15 approved corrections, 64 rejected topics) measures recall and repeat-challenge burden on logged historical labels, not exhaustive corpus-wide precision.
- **Track VI scope & model coverage:** The Neverwinter schema was authored knowing the 10-chapter arc's major entities (live campaigns incur incremental schema-extension steps as in Trial A), and Track VI benchmarked `claude-opus-4-6` only; local DGX Spark models remain future work.

---

## 10. Conclusion

Four months of systematic experimentation across `CampaignGenerator` and `dgx-fun` tested every major approach to formalizing living narrative prose: automatic LLM knowledge graphs, symbolic reasoners, hand-authored property vocabularies, compiled regression checks, a digest-bound pairwise claim ontology, and a closed-schema Lean 4 state-machine kernel. Every *open-world* prose-to-ontology prover failed to justify its engineering and human-attention cost—culminating in 0 mechanical catches across 2,864 production claims, a decisive defeat by direct local `Qwen4-35B` on controlled regression pairs, and formal retirement in `CampaignGenerator` PR `#821`. Conversely, our Lean 4 positive control defines the narrow boundary where formal logic succeeds: **closed frozen inductive types, hash-locked past chapters, and verification restricted to crisp state invariants (life, location, custody, epistemic provenance), checked in under two seconds.** What survives in production is cleanly partitioned: **deterministic graphs for explicit structure and provenance, cryptographic custody for human rulings, direct LLM reading for narrative nuance, and optional closed-schema Lean 4 verification only for hard state invariants.**

---

## Provenance & Artifact Index

- **CampaignGenerator (`~/src/CampaignGenerator`):**
  - `experiments/20260911-retrieval-time-kg/` (`#463`) — `cognee` v1.5.3 vs. verbatim tools & event-ordinal KG
  - `experiments/20260919-phandalin-event-kg/` — 53-session SQLite event-ordinal KG
  - `experiments/20261103-provenance-ontology/`, `20261104-provenance-identity-series/`, `20261103-identity-scale/`, `20261107-cos-identity-series/` — provenance projection & contextual entity resolution
  - `pipelines/summary_native/claims/` & `review/` (`#517`, `#548`, `#552`, `#812`–`#818`, retired in PR `#821`) — production pairwise claim checker & audit
- **DGX Spark Lab (`~/src/dgx-fun`):**
  - `experiments/llm-wiki/` — CROW LLM Wiki v2 vs. Cognee on Phandelver
  - `experiments/consistency-{mem0,explicit,precedence,sectional,two-pass,wording,agentic}/`, `experiments/claim-checklist/`, `experiments/prescribed-checks/`, `experiments/qwen4-consistency/` — memory-augmented, precedence, decomposition, prescribed-rule, and 1M-context review ablations
  - `experiments/semantica/` (`RESULTS.md`, `SYMBOLIC-RESULTS.md`, `PROPERTY-RESULTS.md`, `GRAPH-RESULTS.md`, `OBELISK-RESULTS.md`, `OBELISK18-STATE.md`) — Semantica 0.8.0 policy, symbolic, 86-property, event-graph, and Obelisk compiled-vs-direct regression benchmarks
  - `experiments/lean-phandalin/` & `experiments/lean-neverwinter/` — Lean 4.37.1 closed-schema verification prototypes & 10-chapter Neverwinter benchmark
  - `docs/papers/campaign-review-memory/` & `survey-grounding/main.tex` — companion internal survey papers
- **Private Campaign Stores:** `~/toee`, `~/hillsfar`, `~/out-of-the-abyss`, `~/phandalin`, `~/storm-giant/stormgiants` (local, unvendored).
