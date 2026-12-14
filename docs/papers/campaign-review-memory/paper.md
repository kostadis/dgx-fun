# When Memory Does Not Improve Review: Decision Models, Retrieval, and Scoped Verification in Long-Running Campaign Documents

**DGX Fun experiment series — empirical case study**

**Draft manuscript · 3 December 2026 · Not submitted to arXiv**

## Abstract

Long-running document workflows accumulate both factual context and human decisions about which apparent errors should remain unchanged. We study whether decision models and persistent retrieval can reduce review effort without losing valid corrections or repeatedly challenging settled decisions. The setting is a tabletop role-playing campaign pipeline with transcript spelling review and staged consistency checking. Experiments progress from Gemini Decision 1 and locally served Clef approval scoring, through a small personalized readout fine-tune, to fixed and model-directed Mem0 retrieval, explicit ruling normalization, authority and coverage interventions, section-level verification, prescribed checks, cross-campaign procedure transfer, and model/reasoning comparisons. On 766 historical spelling-card states, stock Clef routed 339 proposals into two bulk-review groups with four historical exceptions; Gemini routed 383 with six. Personalized readout training increased coverage but worsened rare-exception handling. On a ten-document consistency panel, explicit ruling precedence reduced repeated rejected topics from 25 to 20 while retaining 11 of 15 known corrections; combining precedence and exhaustive stored-rule coverage reduced repeats to ten but detections to nine. Local verification and focused wording checks recovered selected errors without establishing broad improvement. A favorable Sol/Mem0 paragraph pilot did not establish full-document superiority: a 53-paragraph replay detected parts of nine of twelve historical correction topics, repeated all three rejected challenges, and required 211 model calls over 25.1 minutes. Approximate submitted text volume was 2.43 million input tokens, excluding hidden reasoning and billing adjustments. The results distinguish retrieval availability, ruling authority, claim coverage, temporal interpretation, and human-review cost. They support decision-assisted review routing and explicit, scoped rule checks as promising components, but do not justify replacing the existing consistency workflow with the tested agentic memory system.

**Keywords:** retrieval-augmented generation; document consistency; persistent memory; human adjudication; decision models; negative results.

## 1. Introduction

A document checker must do more than find plausible contradictions. It must preserve intentional aliases, distinguish a character's belief from an objective assertion, respect events improvised during play, and avoid proposing a correction that a human has already rejected. These requirements become difficult when evidence is spread across transcripts, session summaries, entity registries, preparation notes, mechanical descriptions, and review histories.

The motivating workflow contains two different opportunities. First, spelling review presents many cards whose proposed changes are approved without modification. A decision model might reduce repetitive interaction by grouping likely approvals. Second, consistency review repeatedly raises concerns that earlier human adjudications have already settled. A memory system might make those adjudications available at the moment they matter.

The experiments began with a practical question about Google's decision model and evolved through observed failures. They were not one preregistered benchmark. Prompts, evidence organization, and hypotheses changed as cases were examined. We therefore report experiment families separately, retain unsuccessful and contaminated runs in the audit history, and avoid treating a development sequence as independent confirmatory evidence.

The central finding is that successful retrieval is only one prerequisite for reliable checking. A relevant source may be absent, returned without the applicable exception, subordinated to an incompatible system instruction, or read without detecting the specific erroneous relation. Conversely, shrinking the target can remove the neighboring evidence needed to understand a caption or compare event order. Additional calls can increase both review coverage and review noise.

This paper documents the entire task-directed sequence available in the experiment records: the initial decision-model evaluations, spelling candidate retrieval, review-card design and personalization, decision memory, Stage 0/Stage 1 consistency memory, explicit wording and authority tests, local verification and focused diagnostics, procedure transfer, reasoning and model substitution, and the final full Sol run. Related hardware-serving experiments outside this conversation are not pooled into the evidence.

## 2. Setting, Tasks, and Evaluation

### 2.1 Operational setting

CampaignGenerator processes recorded sessions into downstream documents with human review at stage boundaries. Stage 0 and Stage 1 in this study refer to the saved pre-review and later summary-consistency checkpoints in that pipeline. Production includes context-based issue generation followed by transcript review and human adjudication. Its initial model report is not itself the final approved correction set.

The user maintains six campaigns, but this study does not evaluate six complete campaigns. Most spelling and multi-document consistency experiments use Out of the Abyss records. Portable procedures were derived from Storm Giants chapters 87–91 and applied to one Phandalin Stage 0 document, Chapter 62. Dataset breadth must not be confused with evaluated coverage.

Local model inference used the user's Spark infrastructure where specified. Clef approval scoring ran on Spark 2; the later Qwen paragraph experiments ran on Spark 1. The embedding service used for Mem0 was a separately authorized Ollama endpoint. Sol and Luna generation used the existing Codex CLI backend. These are distinct processing roles: Ollama produced embeddings in the memory experiments, not the final consistency judgments.

### 2.2 Four tasks that must not be conflated

**Candidate generation and selection.** Given a possibly misspelled transcript token, construct plausible canonical names and choose among them, including abstention or leave-as-is options. A selector cannot choose a missing canonical spelling.

**Approval prediction.** Given an exact proposed edit, scope and evidence, predict whether the human will approve it as written without discussion. This predicts review behavior, not objective spelling correctness.

**Known-rule enforcement.** Given an applicable approved ruling and a target passage, determine whether the passage violates that ruling. Supplying the ruling may deliberately supply the answer category.

**Open-ended consistency discovery.** Search a document for errors whose identities are not specified in advance. This requires coverage of claims and evidence beyond checking known rules.

Improvements on one task do not establish improvements on another. In particular, Clef's usefulness for card routing is not evidence that Clef can replace a generative consistency checker.

### 2.3 Datasets and label semantics

The initial card replay contains 766 historical states: 643 concrete proposals, of which 627 were approved and 16 had another outcome, plus 123 open or no-change cards. An always-approve prediction is already approximately 97.5% accurate on the concrete proposals. Exceptions, therefore, are more informative than aggregate approval accuracy.

An expanded spelling corpus contains 1,118 cards from 65 sessions. A session-grouped split reserves 306 cards from five newer sessions and uses 812 from 60 sessions for development. The held-out subset has 255 concrete proposals and only four concrete non-approvals. Once reused in the memory follow-up, it is no longer a fresh blind test.

The main consistency panel contains ten Out of the Abyss documents: chapters 36–40, 70, 72–74 and 76. Chapter 71 was excluded for unresolved snapshot provenance. The panel contains 15 approved correction topics, including one editorial DM-to-GM change, and 64 historically rejected topics. These labels are incomplete: unmatched findings remain unadjudicated.

Phandalin Chapter 62 provides a separate panel of twelve approved correction topics and three formal rejected challenges, plus preservation notes outside that denominator. Its frozen pre-review target has 3,702 words and 57 paragraph units.

### 2.4 Metrics and interpretation

For historical consistency labels, detection means that a report identifies at least a matching subissue. It does not require every occurrence, the exact approved replacement, or a completely correct remedy. Repeated rejected-topic counts measure resurfacing of known unwanted challenges. Multiple labels can match one finding; raw finding counts are not distinct error counts.

We therefore report three quantities separately: known corrections detected, known rejected topics repeated, and raw or final review findings. Neither the first nor the second is an unbiased estimate of general recall or precision. A smaller report may be easier to review because it suppresses objections, or worse because it misses errors.

The later focused Phandalin paragraph tests use a narrower rubric: the model must distinguish the resonator's source from the repair location, and contractual freedom from a separate magical lock. Merely mentioning ownership or uncertainty is insufficient. These scores are not interchangeable with broad full-document topic credit.

### 2.5 Integrity controls

Where available, experiments preserved frozen inputs, source and response hashes, explicit model/effort settings, query traces, exact retrieved records, and manual scoring quotations. Later review labels were withheld from generation, except in deliberately prescribed-rule diagnostics. Several scores were initially model-assisted and then manually reviewed; this is not independent blinded human adjudication of every output.

Mechanical validation proves input/output accounting, not semantic correctness. A response can quote the target exactly, account for every paragraph, and still miss the error. Failed exact-quotation checks and omitted paragraph records were retained rather than silently regenerated to select favorable outputs.

## 3. Decision Models and Spelling Review

### 3.1 Initial Gemini comparison

The frozen decision suite covered approval prediction, spelling selection, name-forwarding triage, fact/entity typing, and paired NPC preference changes. The Gemini sweep completed 6,316 scored requests with no failed saved rows. Earlier stalls and retried attempts were not included in successful-row latency accounting. Table 1 summarizes the saved comparison [E1].

| Measure | Gemini Decision 1 | Clef 27B | Jev | Qwen fast |
|---|---:|---:|---:|---:|
| Spelling decision accuracy, 497 items | 82.5% | 66.4% | 69.0% | 76.1% |
| Wrong-name substitutions | 53 | 109 | 28 | 87 |
| Repair-set fact accuracy | 87.8% | 76.8% | 84.2% | 88.3% |
| Residual split entities, repair set | 25 | 29 | 35 | 38 |
| New split entities, control set | 4 | 7 | 9 | 12 |
| Expected NPC preference changes, 12 pairs | 12/12 | 11/12 | 11/12 | 9/12 |

**Table 1.** Historical decision-suite results. Different rows measure different tasks; this is not an aggregate model ranking. Model names reproduce recorded experiment labels.

Gemini's two held-out forwarding folds sent 27% and 29% of examples onward without missing a real name; Clef sent 43% and 49%. Only 84 real names supported this triage test. Approval AUC also depended heavily on representation: Gemini scored 0.476 on upstream prose, 0.684 on raw sources, and 0.742 with wider context; Clef scored 0.549, 0.722 and 0.745. These differences motivated faithful decision inputs rather than simply substituting a model.

Recorded Gemini input usage was 2,891,653 tokens. At the experiment's recorded launch rate, successful saved calls represented approximately $0.289 of input charges, excluding preflight, abandoned attempts and unreported retry usage. This is historical accounting, not a current price quotation.

### 3.2 Candidate retrieval

A paired follow-up held the 497 examples, model and question fixed while changing the offered names. Of these examples, 485 required canonical names; twelve were chatter controls. Four new arms completed 1,988 requests [E1].

| Candidate policy | Correct name offered / 485 | Correct spelling recovered / 485 | Wrong-name substitutions |
|---|---:|---:|---:|
| Original top eight | 385 | 347 | 53 |
| Original plus nearest names, 32 total | 428 | 387 | 49 |
| Sibling/context ranking, eight | 388 | 352 | 49 |
| Sibling/context ranking, 32 | 428 | 389 | 49 |
| Context plus earlier-session corrections, 32 | 442 | 399 | 47 |

**Table 2.** Candidate availability and actual spelling recovery. Unlike Table 1's decision accuracy, spelling recovery does not count a correct OTHER response as recovery of the missing name.

Simple widening recovered 40 net additional spellings. Context ranking added two more at the same list size, and earlier-session correction variants added ten. The strongest arm gained 63 and lost eleven previously correct spellings, a net gain of 52. History used strictly earlier recording dates, not reconstructed timestamps of when a human had entered a glossary correction. This remains retrospective evidence.

The follow-up recorded 2,529,079 input tokens and approximately $0.253 at the recorded rate. No production spelling rule was changed by this experiment.

### 3.3 Faithful card inputs and the Entémoch's Boon case

An approval request represented the correction from “Entemok's moon” to “Entémoch's Boon” incompletely: it used only the token, omitted cue-only scope, and truncated supporting context. A 36-request ablation evaluated twelve variants three times each. Scores were identical within each variant's repetitions [E2].

Gemini's original score was 78.08%. Restoring the replacement span alone yielded 87.55%; restoring sibling context alone yielded 83.75%. One span-plus-context variant crossed 90%, but the fully faithful edit scored 86.78%. The aim was to represent the real decision, not choose whichever representation produced the highest score. Stock Clef scored the faithful edit at 93.34%.

The difference mattered operationally because the user replaced a single guessed 90% cutoff with two bulk groups: above 90%, and 80% through 90%, each with separate approval. Everything else, including open questions, remained an individual card. Every row could return to individual review even after bulk approval. Model scores never constituted human approval.

### 3.4 Stock Clef versus Gemini and personalized training

Both models scored the same 766 states with the faithful edit correction [E3].

| Review group | Clef cards | Clef exceptions | Gemini cards | Gemini exceptions |
|---|---:|---:|---:|---:|
| Above 90% | 209 | 2 | 210 | 2 |
| 80–90% inclusive | 130 | 2 | 173 | 4 |
| Individual review | 427 | 100 | 383 | 98 |

**Table 3.** Historical approval routing. Individual-card exceptions include open questions, whereas bulk groups contain concrete proposals. Thresholds are operational choices, not verified calibration guarantees.

Clef grouped 339 proposals with four exceptions; Gemini grouped 383 with six. They assigned different tiers to 232 cards. Clef's median request latency was approximately 731 ms in this run. The result supports competitive local routing, not universal equivalence or zero operating cost.

Personalization trained only 1,024 final residual-readout weights; the 27B backbone and remaining head parameters stayed frozen. Session-grouped development folds selected regularization before evaluating the held-out sessions. Stock Clef grouped 182 held-out cards with three exceptions; the tuned head grouped 200 with four. It routed all four concrete non-approvals into bulk review, compared with three for stock. Concrete-proposal log loss improved from 0.324 to 0.198 while held-out AUC fell from 0.528 to 0.306. Better prediction of the many approvals masked worse handling of rare exceptions [E3].

### 3.5 Adding decision memory

The next trial used the 812 development cards as exact-text memories for the already examined 306-card test set. Stock Clef received either the current card alone, three TF-IDF matches, or three Mem0 semantic matches. Retrieved cards included their recorded verdicts; holdout labels were not indexed [E4].

| Condition | Bulk cards at existing thresholds | Exceptions in bulk | Exceptions at matched 182-card coverage |
|---|---:|---:|---:|
| Card alone | 182 | 3 | 3 |
| TF-IDF history | 203 | 3 | 3 |
| Mem0 history | 212 | 3 | 3 |

**Table 4.** Decision-memory follow-up. Semantic memory increased nominal threshold coverage but did not improve exception separation at matched coverage. Only four concrete exceptions were available.

Mem0 concrete AUC was 0.435, compared with 0.528 for baseline and 0.590 for TF-IDF. Improved average loss and more bulk rows do not establish better ranking of hard cases. This trial used Mem0 2.2.1, Qdrant, and 1,024-dimensional Qwen embeddings with `infer=False`; automatic extraction and consolidation were not tested.

## 4. Memory for Cross-Stage Consistency

### 4.1 Retrieval-only and complete checker pilots

The first consistency-memory pilot indexed 21 structured applied rulings from Chapter 76 and queried with fourteen human-written Stage 1 retention summaries. TF-IDF retrieved the correct ruling first in 13/14 cases and in the top three in 13/14; Mem0 achieved 11/14 and 13/14. The queries already expressed correct outcomes, and there were no cross-session distractors. This was a retrieval diagnostic, not error discovery [E5].

A full Stage 1 replay then reconstructed the pre-review target and original thirteen context documents. Seven prior adjudication sections were available as memory. Later Stage 1 labels were used only for scoring [E5].

| Chapter 76 condition | Findings | Campsite garble detected | Repeated rejected topics |
|---|---:|---|---:|
| Historical context only | 10 | Yes | 3 |
| TF-IDF memory | 4 | No | 1 |
| Fixed Mem0 memory | 5 | Yes | 2 |
| All prior ruling sections | 3 | No | 2 |
| Adaptive required search/read | 3 | Yes | 1 |

**Table 5.** Pilot progression. The adaptive row is a subsequent experiment, not an equal-compute fifth arm. The known garbles were “fire rain” and “bedroads,” corresponding to fire ring and bedrolls.

An optional-tool diagnostic returned immediately without searching. The required-search/read version completed four model turns in 46.61 seconds and consulted five records. This tests enforced consultation with adaptive queries, not spontaneous tool-use reliability [E6].

Nine additional usable sessions completed 36 fixed-workflow checks; Chapter 71 was excluded. Raw report totals were 70 without memory, 47 with TF-IDF, 54 with Mem0, and 51 with all rulings. These counts alone did not answer whether checking improved. Adding Chapter 76 produces the ten-document panel used in later reanalysis. A separate inventory identified 37 further candidate sessions, but they were not a completed validation set.

Adaptive checks on chapters 72–74 produced twenty findings versus 25 baseline and 23 fixed-Mem0 findings. Across five approved substantive issues examined in chapters 72 and 74, baseline found four; both memory variants found three. Adaptive checking missed the broad-warning correction previously detected by baseline, and still challenged played attribution decisions [E6].

### 4.2 Explicit wording

A focused Chapter 74 diagnostic directly instructed the reviewer to keep Eldeth's earlier warning broad and flag unsupported fungal specificity. It detected both offending occurrences. The experiment changed both instruction clarity and task scope, so it did not isolate retrieval as the cause of the earlier failure.

The full follow-up normalized 226 original records into 537 scoped entries, preserving administrative and incomplete records rather than inventing missing content. Forty new explicit-rule checks and six missing original adaptive controls were run; existing controls were reused [E7].

| Workflow | Findings | Known corrections / 15 | Rejected-topic repeats |
|---|---:|---:|---:|
| No added memory | 80 | 11 | 32 |
| Original TF-IDF | 51 | 8 | 19 |
| Explicit TF-IDF | 56 | 8 | 17 |
| Original fixed Mem0 | 59 | 9 | 22 |
| Explicit fixed Mem0 | 62 | 7 | 25 |
| Original all-rulings | 54 | 5 | 24 |
| Explicit all-rulings | 60 | 9 | 22 |
| Original adaptive Mem0 | 47 | 10 | 17 |
| Explicit adaptive Mem0 | 53 | 9 | 22 |

**Table 6.** Explicit-wording replay. Normalization also changes retrieval granularity: top three short entries expose different information from top three long sections.

Explicit wording helped when all rules were supplied, but neither Mem0 workflow improved in this comparison. Adaptive queries mentioned Eldeth and broad warnings without retrieving the applicable explicit entry. In another case, the model read a Nomi-preservation ruling and still recommended Naomi because the system prompt declared the registry highest authority. The latter was an observed precedence conflict, not a retrieval miss.

### 4.3 Precedence and coverage

A forty-call, four-condition experiment held explicit wording fixed and varied ruling authority and complete enumeration. Precedence made approved, scoped rulings outrank conflicting registry or preparation material within their actual scope. Coverage used Mem0 `get_all` and required a disposition for every stored entry [E8].

| Condition | Corrections / 15 | Repeats / 64 | Findings |
|---|---:|---:|---:|
| Existing selection and trust policy | 11 | 25 | 63 |
| Add precedence | 11 | 20 | 45 |
| Add complete stored-rule coverage | 8 | 19 | 43 |
| Add both | 9 | 10 | 31 |

**Table 7.** Fresh matched authority/coverage experiment. The control is a new run and differs from reused controls in Table 6.

Precedence alone reduced repeats by 20% with unchanged topic detection. Both interventions reduced repeats by 60%, but lost two detections relative to control. Complete enumeration supplied 537 entries versus ninety in fixed selection; it changed evidence volume as well as accounting. Nomi required both availability and authority. Coverage of stored records did not guarantee that all relevant historical decisions had been ingested or that all document claims were checked.

### 4.4 Discovery followed by ruling review

The two-pass follow-up separated discrepancy discovery from memory-based candidate filtering. The filter could keep, suppress, or mark a candidate uncertain, but could not invent new findings. Uncertain findings remained visible [E9].

| Output | Corrections / 15 | Repeats / 64 | Findings |
|---|---:|---:|---:|
| Fresh combined one-pass control | 6 | 12 | 26 |
| Independent discovery | 9 | 28 | 51 |
| Discovery plus ruling filter | 9 | 21 | 42 |

**Table 8.** The filter removed nine findings and preserved all nine known detections from discovery, but retained more historical objections than the fresh combined control.

Discovery recovered the motivating fear-source and runner-cough corrections, but missed other topics. Filtering cannot recover an error never proposed. The unchanged combined requests had previously scored 9/15 and ten repeats, versus 6/15 and twelve in the fresh run. This variation cautions against reading single-run differences as stable capabilities.

## 5. Local Verification and Prescribed Checks

### 5.1 Whole-document versus section review

The user hypothesized that reviewing small pieces, as in code inspection, would prevent a large document from overwhelming verification. Ten documents were split into 1,468 paragraph units and 101 passages. Whole review received the entire target and pooled evidence; local review received its passage, relevant packet and nearby context. Both used a new verification prompt and subsequent reconciliation [E10].

| Measure | Whole target | Local passages |
|---|---:|---:|
| Known corrections / 15 | 2 | 5 |
| Repeated rejected topics / 64 | 6 | 6 |
| Raw candidates | 25 | 45 |
| Final findings | 17 | 33 |
| Paragraphs accounted for | 1,468 | 1,463 |
| Unresolved paragraph checks | 568 | 712 |
| Median input words per checking call | 19,104 | 3,572 |

**Table 9.** Input size includes sources, rulings and metadata, not just the target passage. The five omitted local checks remain failures.

The 131 completed calls comprised 101 local checks, ten whole checks and twenty reconciliations. Local review recovered Philemon's specialty, the runner's cough source, and campsite garbles beyond the whole-target detections. It still missed most known topics. The comparison changes evidence organization and compute, not only context length.

### 5.2 Why “Hall of Stone” kept failing

The source prophecy described “a hall of stone,” whereas the target described “the Hall of Stone.” The difference introduces specificity and apparent proper-name status. A twelve-call diagnostic used two repetitions per condition [E11].

| Condition | Target wording error detected |
|---|---:|
| Original multi-unit packet and instructions | 0/2 |
| Isolated paragraph, original mixed evidence/instructions | 0/2 |
| Isolated paragraph, prophecy source only | 1/2 |
| Isolated paragraph, mixed evidence, detailed wording check | 2/2 |
| Isolated paragraph, prophecy only, detailed wording check | 2/2 |
| Corrected paragraph, prophecy only, detailed check | 0/2 unnecessary objections |

**Table 10.** Smaller target size alone did not solve the problem. The instruction explicitly cued articles, capitalization, attribution, certainty and unsupported specificity without naming the desired hall correction.

One original-instruction failure occurred with only 207 user-payload words. This undermines a purely context-size explanation. The model accepted semantic agreement without requiring the relevant wording distinction. The outputs support that behavioral description; they do not reveal an internal attention mechanism.

A broader replay reused all 101 target/evidence packets with the added wording instruction and ten reconciliation calls. Detection remained 5/15, repeats fell from six to five, and final findings grew from 33 to 54. Hall of Stone was recovered, but Philemon's “sentient beings” versus “sentient artifacts” distinction was lost. Excluding the development case, detection fell from 5/14 to 4/14 [E12].

### 5.3 Explicit claim accounting and assigned rules

A two-stage claim-checklist pilot extracted claims before verifying them. Two repetitions each on Hall and Philemon required eight calls. Both target errors were represented and detected in both repetitions. Lists were redundant, sometimes included inferred presuppositions, and generated additional unadjudicated concerns. One response had four inexact citation occurrences. Complete ID accounting did not prove exhaustive semantic coverage [E13].

The next pilot assigned a specific historical rule to each original paragraph and its corrected control. All four expected outcomes occurred: two violations detected and two corrected versions passed. This intentionally supplied the known rule. It demonstrates enforcement under assigned applicability, not independent discovery or automatic retrieval of the right rule [E14].

## 6. Cross-Campaign Transfer and Reasoning Effort

Ten portable procedures were abstracted from Storm Giants decisions: verify names, actors, quotations, proposed versus completed actions, reversals, event order, quantities, attribution, exact relations, and played evidence over contradictory preparation. They were applied directly to seven Phandalin Chapter 62 passages, without Mem0 retrieval of the procedures [E15].

An initial fourteen-call pilot exposed later-review leakage through a current party reference. It was retained but excluded. Both arms were rerun after removing that reference and identified later-review markers. Current corrected transcripts and other current references remained, so cleanup was not a complete historical reconstruction.

| Review | Effort | Corrections / 12 | Formal repeats / 3 | Raw findings | Median call seconds |
|---|---|---:|---:|---:|---:|
| Ordinary | Medium | 5 | 0 | 27 | 27.8 |
| Portable checklist | Medium | 5 | 0 | 29 | 61.3 |
| Ordinary | High | 5 | 0 | 23 | 49.4 |
| Portable checklist | High | 5 | 0 | 30 | 111.3 |

**Table 11.** Higher effort used the same saved requests, schemas and evidence. It increased latency without recovering any additional historical topic in this document [E16].

All arms detected the same five topics. Neither higher reasoning nor generalized procedures recovered the repair-location and separate-lock distinctions. Missing funding and sequence evidence also constrained local packets. Both methods questioned a played object preserved by an additional historical note, despite zero repeats among the three formal negative labels. The formal panel therefore understated preservation concerns.

## 7. Full Context, Model Substitution, and Adaptive Retrieval

### 7.1 Recovering the production comparison

The original production invocation was reconstructed from pre-review Git sources. Its system-plus-context size, 471,399 characters, exactly matched saved telemetry, and preparation-file lengths matched the manifest. No original rendered-request hash was available, so byte identity cannot be asserted [E17].

A 94-word paragraph replaced the full target while approximately 74,025 words of production context remained. Sol medium detected both repair location and the separate lock in one 20.1-second call. This shows that a small target can work with full context and the production prompt; it does not isolate prompt, evidence, authority policy, output format or sampling as the cause of improvement. The response still challenged a newly played discovery using stale state.

### 7.2 Qwen thinking and fixed retrieval

The same prompt, full context and paragraph were tested on Spark 1's recorded `qwen3.8-flash-next-ninfer` endpoint. Three thinking-enabled runs detected both distinctions; three thinking-disabled runs detected neither. Thinking took 361–505 seconds; no-thinking took 67 seconds cold and 15–19 seconds warm. Server accounting recorded approximately 134,794 input tokens in thinking mode, with substantial cache reuse in repeats [E18].

The historical context was then split into 152 exact 600-word windows with 100-word overlaps. Mem0 stored them with `infer=False`. Fixed retrieval queried the paragraph for twelve hits and its four sentences for three each, producing sixteen unique records and 8,997 context words. Indexing took 13.4 seconds and five searches 0.13 seconds in that run; inference dominated [E19].

| Reviewer/evidence | Location | Separate lock | Both | Wrong alias challenge |
|---|---:|---:|---:|---:|
| Sol medium, full context | 1/1 | 1/1 | 1/1 | 0/1 |
| Qwen thinking, full context | 3/3 | 3/3 | 3/3 | 0/3 |
| Qwen no-thinking, full context | 0/3 | 0/3 | 0/3 | 2/3 |
| Qwen thinking, fixed Mem0 | 1/3 | 2/3 | 1/3 | 3/3 |
| Qwen no-thinking, fixed Mem0 | 0/3 | 0/3 | 0/3 | 3/3 |
| Qwen thinking, adaptive Mem0 | 2/3 | 1/3 | 1/3 | 0/3 |
| Sol medium, adaptive Mem0 | 3/3 | 3/3 | 3/3 | 2/3 |
| Luna medium, adaptive Mem0 | 0/3 | 2/3 | 0/3 | 2/3 |

**Table 12.** Selected-paragraph diagnostics, not a representative model leaderboard. “Wrong alias” means explicitly treating the approved Bimbo nickname as incorrect, not every use of Bimble in a suggested rewrite. Model/backend controls differ.

Fixed retrieval reduced Qwen thinking input to 16,343 reported tokens and median latency from 466.4 to 225.5 seconds, but weakened detection. The repair and lock evidence was present: those misses cannot be attributed simply to absent topic sources. The Bimbo exception was absent, producing a separate, concrete retrieval-coverage failure.

### 7.3 Model-directed Mem0 loop

The model-directed workflow implemented the user's proposal: read a paragraph, ask memory for data, then review. A planner generated up to three queries per round for up to three rounds. The harness executed Mem0 searches, returned four exact hits per query, deduplicated records, and assembled evidence in source order. A fresh final review received the target and evidence, excluding planner opinions. This was executed JSON action planning rather than unrestricted filesystem agency [E20–E22].

Qwen recovered the Bimbo exception in all three runs, but detected both target distinctions together in only one, the same as fixed retrieval. Its median total workflow time was 479.2 seconds. A model declaring itself ready did not establish complete verification; one run omitted a lock distinction despite having retrieved the relevant source.

Sol medium detected both distinctions in all three runs with approximately 5,770–6,664 context words and 34.2–40.6 seconds total per loop. This reduced final evidence by roughly 91–92% relative to full context, but took longer than the earlier single full-context Sol call. Two runs missed the alias exception and proposed a bad rename. All three questioned completed discovery using pre-session state.

Luna medium took 28.4–36.4 seconds but never detected repair location and detected the separate lock twice. One run retrieved the alias ruling yet invented a dialogue-only limitation that the ruling did not contain. This is interpretation failure despite availability. No Luna full-context baseline was run.

## 8. Full Sol/Mem0 Run and Resource Accounting

The final run applied the Sol medium planner/reviewer workflow to every content paragraph of the frozen Phandalin document. It skipped only title, date, separator and export footer: 53 content units from 57 total. Unlike the earlier section experiment, it supplied no neighboring target paragraph and performed no cross-paragraph reconciliation. The same historical 152-record index remained unchanged, without the current session transcript [E23].

| Measure | Full Sol/Mem0 result |
|---|---:|
| Content units completed | 53/53 |
| Failed units | 0 |
| Model calls | 211 |
| Model-authored search queries | 401 |
| Wall time, three concurrent unit workflows | 25.1 minutes |
| Median final evidence words | 9,700 |
| Final evidence range | 2,422–15,282 words |
| Raw issue entries | 138 |
| Known topic detections | 9/12 |
| Repeated formal rejected challenges | 3/3 |

**Table 13.** Operational completion did not imply production-equivalent quality. All model actions, exact retrieved text, final assembly and saved response hashes passed the audit.

Four detections were explicitly partial: lost-surprise certainty without recap framing, coaching restrictions without preserving the exact unconfirmed-proposal framing, limited insurance without recovering Valphine's attribution, and unescorted-descent ambiguity without the carrying sequence. Other detections included names, component location, contractual scope and unlimited funding.

The three misses localized different limitations. Mnemazar's they/them rulings were present in records 28 and 129 but neither was retrieved for the three relevant paragraphs. The collapse-before-wolves correction required comparing target units 8 and 20 or consulting current-session evidence. The ink quotation's missing false start required an independent transcript absent from the index.

The run repeated all three formal rejected challenges: blacked-out NDA text, settled wolf mechanics, and Valphine's attributed demonic wording. It also questioned preserved events and aliases outside that panel. Isolated captions lost their referents; one complained that “shouts this” lacked dialogue present in the neighboring quote. Many findings treated Chapter 61's endpoint as a reason to doubt Chapter 62 events.

### 8.1 Token volume and cost

The Codex helper saved final text but discarded captured CLI usage output and used ephemeral sessions. Exact billed input, cached input, hidden reasoning tokens and dollar charges cannot be recovered from the saved run artifacts. A character-count estimate over actual serialized system/user text gives Table 14 [E24].

| Phase | Calls | Approximate input tokens | Approximate visible output tokens |
|---|---:|---:|---:|
| Search planning | 158 | 1,548,404 | 15,642 |
| Final review | 53 | 879,440 | 18,877 |
| Total | 211 | 2,427,844 | 34,519 |

**Table 14.** Estimates use characters divided by four, not a model tokenizer or server usage. They exclude hidden reasoning, protocol overhead, embedding usage and cache billing adjustments.

Planning accounts for about 64% of estimated input volume because evidence is repeatedly presented while selecting further queries. A smaller final evidence packet therefore does not imply lower total workflow input. The run used ChatGPT-authenticated Codex, not an API-key billing path; this establishes neither a per-run dollar charge nor zero cost or quota consumption.

The user's practical conclusion was that the workflow took substantial time without demonstrating better review and might cost more. The evidence supports withholding deployment, but not a measured claim that it is slower or more expensive than an otherwise matched complete production run. That comparison was not performed. The earlier 5/12 and current 9/12 scores use different prompts, evidence and grouping; the latter is not a causal estimate of Mem0's benefit.

## 9. Failure Taxonomy and Design Implications

The sequence reveals six separable failure modes.

**Incomplete ingestion.** Historical records sometimes store only an ID, verdict or vague description. Chapter 72 had only two indexed entries. Rewriting or enumerating those entries cannot recover decisions absent from the corpus.

**Retrieval omission.** A semantic search can retrieve the main topic while omitting a low-frequency exception. Bimbo alias preservation and Mnemazar pronouns are examples. Similarity is not a guarantee of applicable-rule coverage.

**Authority conflict.** The Nomi case demonstrates that supplying a ruling is insufficient when the system instruction requires a conflicting registry to win. Precedence must be scoped by topic, entity and time rather than implemented as an unconditional source ranking.

**Interpretation despite availability.** Fixed-retrieval Qwen had lock evidence but often did not report the distinction. Luna read an alias exception but narrowed it without support. These failures are downstream of retrieval.

**Insufficient claim coverage.** A paragraph can be marked supported while one phrase or relation is wrong. Hall of Stone and Philemon show that paragraph accounting is weaker than claim accounting. Explicit assigned checks worked on corrected controls, but their applicability was supplied externally.

**Temporal and structural context loss.** Preparation is not a transcript of what occurred, and an old state snapshot cannot disprove a new event. Independent paragraph review can also sever quotes from captions and prevent comparisons between summary and scene chronology.

These observations motivate, but do not validate, a workflow with deterministic applicable-rule selection, explicit precedence, bounded local evidence, preserved candidate findings, and a separate cross-document reconciliation stage. Known-rule compliance and novel-error discovery should remain distinguishable, since the former can suppress valid discovery when treated as an exhaustive definition of correctness.

## 10. Related Work

Retrieval-augmented generation combines parametric models with external evidence rather than relying solely on model weights [1]. Our experiments concern retrieval and review of private, evolving adjudications, where a relevant fact is not necessarily the governing exception and sources can have conflicting authority.

Long-context evaluation has shown sensitivity to the position of relevant information [2]. Our local-verification tests are motivated by that general problem, but do not demonstrate the same mechanism: context size, organization and instructions changed, and the Hall error sometimes persisted in a very short input. We therefore avoid attributing misses to attention position without a position-controlled experiment.

Mem0 proposes extraction, consolidation and retrieval of long-term conversational memory [3]. The configuration here primarily stores exact supplied records with `infer=False`, sometimes enumerating all records. These results are not a reproduction or refutation of its published benchmark and do not test its full automatic-memory architecture. Google's Decisions API motivated the initial low-latency classification experiments [4]; our results remain task- and dataset-specific rather than validation of general calibration claims.

## 11. Limitations, Reproducibility, and Research Integrity

This is a single-user, retrospective development series with small negative classes, incomplete labels, repeated use of known examples, and predominantly one run per condition. The three-run paragraph comparisons estimate neither broad reliability nor statistical significance. Different models, backends, native thinking controls, caches and service loads prevent clean hardware or model-size attribution from latency alone.

The fifteen-topic and twelve-topic panels are distinct. Neither is an independently sampled exhaustive error set. A detected topic may have an inappropriate suggested remedy. Historical rejections are scoped decisions, not universal prohibitions. New findings were not all adjudicated, so precision, end-to-end edit accuracy, and human time saved remain unknown.

Evidence chronology also varies. Some fixtures reconstruct historical Git sources; others use pre-manifest checkpoints or cleaned current references. The contaminated Phandalin pilot is excluded, and its cleanup is not claimed to eliminate every possible temporal leak. Reusing a held-out set for later experiments turns it into development material. Session recording dates are not proven decision-entry dates.

Operational integrity checks preserved failures. In the section study, inexact quotations and five omitted paragraph checks remained in the results. A validator defect in the two-pass study was repaired without regenerating completed model outputs. An external scoring restart was unavailable for part of the section study; final scoring for all ten documents was manually reviewed from saved reports and labels. None of these procedures establishes independent replication.

No experimental consistency finding was automatically applied to campaign files. Review prototypes retained explicit human approval. The Clef trial served the experimental readout separately while keeping stock as the default. This paper is a private draft, not an arXiv submission; authorship and any public release of private transcripts or review records remain separate decisions.

Appendix A maps results to local evidence. The manuscript directory includes a machine-readable source manifest with hashes and a preserved copy of the decision-memory aggregate recovered from its working directory. Private row-level artifacts are not publicly released. A reproducible public benchmark would require release rights, a sanitized fixture set, complete usage telemetry, independently adjudicated outputs, and held-out sessions evaluated under matched budgets.

## 12. Conclusion

Decision-assisted card routing showed practical promise: stock local Clef was competitive with Gemini on the historical approval-filter task, while candidate-list widening improved actual spelling recovery. Fine-tuning and semantic decision memory did not establish better rare-exception handling.

Consistency checking proved more difficult. Explicit precedence reduced repeated objections in a matched experiment, but exhaustive memory coverage, local review, additional wording instructions and adaptive searches did not consistently preserve known corrections. Focused successes repeatedly failed to generalize into a better full-document workflow. The final Sol/Mem0 run completed reliably but produced substantial review work and unmeasured financial cost without establishing superiority to production.

The actionable result is a decomposition of the problem: preserve the right historical decisions, retrieve their full scope, assign the right authority, check each relevant claim, and reconcile across passages without treating stale state as current truth. The tested memory system solved parts of that chain, not the chain as a whole.

## References

[1] Patrick Lewis et al. 2020. *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401).

[2] Nelson F. Liu et al. 2023. *Lost in the Middle: How Language Models Use Long Contexts*. [arXiv:2307.03172](https://arxiv.org/abs/2307.03172).

[3] Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. 2025. *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory*. [arXiv:2504.19413](https://arxiv.org/abs/2504.19413).

[4] Google. *Gemini Decisions API: Fast, calibrated multimodal decisions*. [Official announcement](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/). Consulted 3 December 2026; historical experiment prices are taken from saved run records.

## Appendix A. Experiment Evidence Index

Paths below are relative to the DGX Fun repository unless marked private. These are experiment records, not independently peer-reviewed publications. Each source's historical “next step” or “not yet run” wording describes its own checkpoint; subsequent experiments in this manuscript supersede those status statements.

| ID | Experiment/source | Primary record |
|---|---|---|
| E1 | Initial decision suite and candidate retrieval | `clef/eval/README.md`; Gemini score/run JSON files |
| E2 | Faithful card-input ablation | Private `card-input-ablation-v1/summary.json` |
| E3 | Card routing and readout training | `clef-spelling-review-experiment.md`; `clef/eval/clef-readout-training-v1.json` |
| E4 | Clef decision memory | `experiments/clef-mem0/README.md`; preserved aggregate in this paper's `evidence/` |
| E5 | Ruling retrieval and Stage 1 replay | `experiments/consistency-mem0/README.md`, `FULL-REPLAY.md`, `ten-session-counts.json` |
| E6 | Adaptive pilot and three further sessions | `experiments/consistency-agentic/README.md`, `THREE-MORE.md`, `EXPLICIT-RULE-DIAGNOSTIC.md` |
| E7 | Explicit ruling normalization | `experiments/consistency-explicit/RESULTS.md` |
| E8 | Precedence and coverage | `experiments/consistency-precedence/RESULTS.md` |
| E9 | Discovery/filter decomposition | `experiments/consistency-two-pass/RESULTS.md` |
| E10 | Whole versus local verification | `experiments/consistency-sectional/RESULTS.md` |
| E11 | Hall of Stone diagnostic | `experiments/hall-of-stone/RESULTS.md` |
| E12 | Broader wording replay | `experiments/consistency-wording/RESULTS.md` |
| E13 | Claim checklist | `experiments/claim-checklist/RESULTS.md` |
| E14 | Prescribed rules and corrected controls | `experiments/prescribed-checks/RESULTS.md` |
| E15 | Cross-campaign transfer | `experiments/storm-to-phandalin/RESULTS.md` |
| E16 | Medium versus high effort | `experiments/storm-to-phandalin/HIGH-REASONING-RESULTS.md` |
| E17 | Reconstructed production paragraph | `experiments/storm-to-phandalin/PRODUCTION-PARAGRAPH-RESULTS.md` |
| E18 | Spark thinking/no-thinking | `experiments/storm-to-phandalin/SPARK-PARAGRAPH-RESULTS.md` |
| E19 | Fixed Mem0 paragraph retrieval | `experiments/storm-to-phandalin/MEM0-PARAGRAPH-RESULTS.md` |
| E20 | Qwen model-directed retrieval | `experiments/storm-to-phandalin/AGENTIC-MEM0-RESULTS.md` |
| E21 | Sol model-directed retrieval | `experiments/storm-to-phandalin/SOL-MEM0-RESULTS.md` |
| E22 | Luna model-directed retrieval | `experiments/storm-to-phandalin/LUNA-MEM0-RESULTS.md` |
| E23 | Full Sol replay | `experiments/storm-to-phandalin/SOL-FULL-RESULTS.md`; `sol-full-scoring.json` |
| E24 | Token-volume estimate | `experiments/storm-to-phandalin/sol-full-token-estimate.json` |

The private archive root is `/home/kostadis/data/decision-eval/`. Named per-experiment directories are recorded in the source reports and source manifest. The Clef memory aggregate was recovered from `/tmp/clef-mem0-trial/report.json`; its earlier archive contained protocol material but not this aggregate. The manuscript preserves that distinction rather than implying a complete original archive.

## Appendix B. What Was Discussed but Not Established

Mneme was raised as an alternative, but this task's recovered records contain no matched Mneme-versus-Mem0 result. The mention must not be promoted into a completed comparison. Likewise, this sequence did not run a six-campaign full benchmark, a Luna full-document replay, a Luna full-context baseline, or a controlled public cost comparison of the final agentic workflow against production. Inventorying more candidate sessions was preparation, not evaluation. Separate repository work on other memory systems is outside this paper's task scope.

No result establishes that Mem0 is generally ineffective, that small models cannot perform consistency review, or that more reasoning never helps. The results establish narrower failures and tradeoffs for the frozen inputs, configurations and scoring rules reported here.
