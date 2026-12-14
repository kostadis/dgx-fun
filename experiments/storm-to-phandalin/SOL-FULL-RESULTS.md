# Full Chapter 62 review: Sol medium with model-directed Mem0

Completed 2026-12-03. Sol detected at least part of **9/12 historical approved correction topics**, but repeated **3/3 historical rejected challenges**. This expands the successful single-paragraph pilot to the full document; it does not establish production readiness. No campaign files were changed.

## Scope and execution

The frozen Phandalin Chapter 62 pre-review Stage 0 document contains 3,702 words in 57 paragraph units. All 53 content units were reviewed; only title, date, separator and export footer were skipped. Each unit was independent, including short captions and quotations. No neighboring target paragraphs or cross-paragraph reconciliation were supplied.

Both query planning and final review used `gpt-6.1-sol`, explicit medium reasoning. The model chose its own Mem0 queries: at most three rounds, up to three queries per round, four matches per query, no similarity threshold. The final reviewer received the unchanged production system prompt, the exact paragraph and all unique retrieved excerpts in source order. Planner opinions were excluded from final review. Follow-up planning history used the same role-tagged JSON transport as the Sol pilot.

The unchanged index held 152 overlapping passages from reconstructed historical production context. It did **not** contain the current session transcript or the later review decisions. Labels entered the run directory only after generation. Mem0 supplied retrieval, not a learned correctness score or updated memories. Three unit workflows ran concurrently; memory searches were serialized.

| Measure | Result |
|---|---:|
| Completed content units | 53/53 |
| Failed units | 0 |
| Model calls | 211 |
| Model-selected search queries | 401 |
| Wall time | 25.1 minutes |
| Median unit elapsed time, including planning/search | 68.8 seconds |
| Median final evidence size | 9,700 words |
| Final evidence size range | 2,422–15,282 words |
| Raw issue entries | 138 |
| Units with no issue entry | 2 |

Evidence sizes count retrieved source text, not the target or system prompt. Timing is this run's observation, not a throughput guarantee. There is no verified token-usage or cost measurement. Raw findings include repeated topics and unjudged new issues; 138 is neither a distinct-error count nor a count of false positives.

## Historical topic scoring

Manual scoring credits a topic when any matching subissue is identified. It does **not** require the exact approved replacement or every occurrence. This is deliberately weaker than complete repair accuracy. Exact supporting output quotations and unit references are in `sol-full-scoring.json` and the archive's `manual-scoring.json`.

| Historical topic | Result | Qualification |
|---|---|---|
| Lost surprise / opening recap | Partial | Detects certainty versus party interpretation; misses recap framing. |
| Mnemazar spelling | Detected | Does not establish all-occurrence repair. |
| Mnemazar pronouns / preserve played portrayal | Missed | No they/them correction; imp/dust portrayal is questioned. |
| Bimbo's proposed coaching | Partial | Detects coaching problem, but prescribes a prohibition instead of preserving the party's unconfirmed proposal. |
| Leilon spelling | Detected | Same finding wrongly changes approved Bimbo alias. |
| Resonator from Leilon versus repair there | Detected | Correctly distinguishes component source and machine location. |
| Limits of contractual loophole | Detected | Recognizes Aletra's separate lock and overbroad town-freedom claim. |
| Unlimited funding | Detected | Challenges the unlimited promise. |
| Protection / insurance | Partial | Limits coverage but does not recover Valphine's attribution. |
| Collapse before wolf summoning | Missed | No correction of the contradictory event order. |
| Unescorted descent | Partial | Spots “led, without escort”; does not reconstruct the full carrying sequence. |
| Ink quotation false start | Missed | Requests verification but does not restore “We thought…” |

All three known rejected challenges recur: denying/questioning the blacked-out NDA, questioning already settled wolf mechanics, and changing Valphine's attributed “demonic” interpretation. Conditional requests to recheck those settled issues count as repeated challenges. These are three selected historical negatives, not a denominator for estimating overall precision.

Additional preservation problems include changing the approved Bimbo alias, questioning the imp/ochre-dust portrayal, and proposing removal or verification of Valphine's played divine manifestation. These are reported separately from the three formal rejected labels.

## What the misses and false alarms reveal

**Retrieval coverage:** The index has Mnemazar's pronouns in records 28 and 129. Neither was retrieved for the three paragraphs with the erroneous pronouns (units 5, 7 and 25). This miss occurs before final judgment: the reviewer did not receive the necessary ruling. Retrieving a related location entry and the right spelling was insufficient.

**Document structure:** The summary puts wolves before collapse in unit 8, while the detailed scene puts collapse before wolves in unit 20. Independent paragraph review cannot compare these two target passages. Isolating captions also removes referents: unit 44 complains that “shouts this” lacks the dialogue supplied in the neighboring quote. Smaller chunks need semantic boundaries and a separate comparison step.

**Missing current-session evidence and temporal handling:** Historical state ends at Chapter 61. The target reports Chapter 62. Sol repeatedly treats later events as unverified or suggests converting them into plans because they are absent from older state or differ from preparation. Some findings sensibly request confirmation; others propose replacing played events with prep. The current transcript and subsequent table rulings were absent from this test's index. The run therefore exposes both an evidence gap and a failure to distinguish an old endpoint from a contradiction.

**Quote fidelity:** The independent transcript needed to restore the ink quote's false start was unavailable. Asking to verify the quote is not detection of that exact missing wording.

The important distinction is that these failures have different remedies. Mandatory entity/ruling lookup addresses the pronoun miss. Keeping captions with their quotes and reconciling related passages addresses local-context loss. Current-session evidence and explicit temporal/source precedence address the repeated challenges to played events. None of those changes was silently added to this run.

## Comparison and interpretation

The earlier Sol/Mem0 paragraph pilot detected both the Leilon-location issue and the separate lock in 3/3 trials. This full run also detects both in the same paragraph (unit 11), but the wider document exposes retrieval, context and precedence problems that the pilot could not measure.

Earlier full-chapter experiments detected 5/12 topics. That comparison is descriptive only: they used different prompts, seven larger target passages and selected evidence that included transcript material. The present 9/12 result is not a controlled estimate of Mem0's benefit, and the reviewed production labels are a historical reference rather than a blind independent benchmark.

Recommendation: keep this as an experimental issue-discovery pass. Before considering it a replacement for production review, test mandatory ruling retrieval, current-session evidence and neighboring/context reconciliation while keeping the same scored document. The completed run provides the baseline for that comparison; it does not authorize automatic edits.

## Verification and artifacts

`verify-sol-full.py` passed: target coverage and hash, model-selected query execution, exact retrieved text, final evidence assembly, unchanged production system prompt, model/effort settings, serialized transport, request/response hashes, and saved report equality. Generation exited successfully with no unit failures. The backend did not expose independently audited finish reasons or token usage; successful output is not a claim about those fields.

- Run and source archive: `/home/kostadis/data/decision-eval/phandalin-sol-full-v1`
- All reviews: archive `reports.md`
- Manual topic evidence: archive `manual-scoring.json`; repository `sol-full-scoring.json`
- Execution and input audits: archive `execution.json`, `verification.json`
- Exact model requests, responses, receipts, searches and query plans: archive `unit-*/`
- Protocol: `SOL-FULL-PROTOCOL.md`
- Target SHA-256: `49e7ee740f1f51487e0e11774ffff7aafc07d5a39f0eab9903ac3454f3e965dc`

## Token-volume follow-up

The CLI helper launches ephemeral ChatGPT-authenticated calls and discards captured stdout/stderr after extracting final text. Consequently this run did not preserve server token usage, cached-input usage, hidden reasoning tokens or a dollar charge.

A rough **characters / 4** estimate over the exact saved system/user transport text and visible responses gives:

| Phase | Calls | Estimated input tokens | Estimated visible output tokens |
|---|---:|---:|---:|
| Search planning | 158 | 1,548,404 | 15,642 |
| Final review | 53 | 879,440 | 18,877 |
| Total | 211 | 2,427,844 | 34,519 |

These are approximate text-volume estimates, not measured model tokens or billable totals. They exclude hidden reasoning, CLI/protocol overhead and embedding usage; caching could reduce billable input without reducing text volume. Search planning accounts for about 64% of estimated input because retrieved evidence is sent again as the model plans further searches. Actual dollar cost cannot be established from these artifacts. The run used ChatGPT-authenticated Codex rather than an API-key billing path; that does not establish zero cost or zero quota consumption.

Exact character/word counts and methodology are saved in `sol-full-token-estimate.json`. Future experiment runners should preserve usage events so this measurement is available directly.
