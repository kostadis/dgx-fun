# KP motivation: campaign-scoped Mneme experiment

The Claude-controlled loop recovered a supported but incomplete answer: **KP wants to optimize and correct the multiverse**, which he sees as a disorderly library. It retrieved this from *KP Biography - CounterForce and Multiversal Optimization.md* in Phandalin's `prep` wing. The earlier Mem0 snapshot experiment lacked that dossier and abstained.

This is evidence that relevant material is retrievable through Mneme, not proof that Mneme or the trained sub-agent is generally better. The underlying corpora, indexing and retrieval differ from the Mem0 experiment.

## Campaign coverage

The same diagnostic query, `KP motivation goals wants`, was run independently against each working copy using `mneme mp search CAMPAIGN QUERY --dir WORKSPACE --results 5`.

| Campaign | Result |
| --- | --- |
| Phandalin | Searchable; broad results dominated by generated review/plan JSON |
| Drow Empire | Searchable; historical KP interest in knowledge, spells and investment |
| Out of the Abyss | Searchable; largely irrelevant results for this question |
| TODQ | Missing Mneme authority file at the tested working copy |
| Stormgiants | Missing Mneme authority file at the tested working copy |
| Curse of Strahd | Missing Mneme authority file at the tested working copy |

See [exact commands and receipts](search-summary.json). Historical Drow Empire characterization was kept separate from Phandalin's later characterization. No index was bootstrapped, refreshed or pruned.

## Agent-controlled trials

Claude Sonnet (`claude-sonnet-5-5`) controlled bounded tool actions. The child was the existing campaign SFT Qwen3-0.6B, running on Spark 2. Claude chose queries, campaign and optional wing. Both trials chose only Phandalin; the six-campaign diagnostic above was a separate operation.

| Trial | Searches | Child calls | Elapsed | Controller list-price estimate | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| Claude + SFT + Mneme | 3 | 1 | 38.98 s | $0.1511 | Supported broad motivation; incomplete |
| Claude + Mneme | 2 | 0 | 11.31 s | $0.0757 | Missed biography; abstained |

These are single runs with unequal chosen search paths and cache/startup effects. Costs are Claude's reported list-price estimates, not invoices; they exclude local compute. Full token/cache accounting is in [summary.json](summary.json).

The full loop first asked the child “What is KP's motivation?” without notes. It repeated the false van Richten vampire-killer claim. Claude then searched:

1. `KP motivation`, all wings.
2. `KP van Richten vampire killer wants`, all wings.
3. `KP interplanar vampire killer van Richten`, `prep` wing.

The third search retrieved the biography, including “a vast disorderly library whose shelves need to be corrected.” Claude used that evidence and explicitly marked the child's vampire-killer claim unverified. The child's false answer contaminated the queries; this run does not establish that the child helped reliably. The final answer did not recover the full Codex/prison and contingent future arc.

The control searched `KP motivation`, then `KP Kaelen Vukradin Axeholm manual wants goal` in `prep`. It followed distracting names and abstained. See [full-loop answer](loop/answer.md), [control answer](memory_only/answer.md), and their saved action/search records.

An earlier **manually seeded diagnostic**, `KP motivation Optimization Codex`, found artifact notes ([output](phandalin-search.txt)). That query was not selected by Claude, and those results were not injected into either trial.

## Retrieval limitations

[Mneme status](mneme-status.txt) reports Phandalin's index/render as stale, with corpus discrepancies. Broad search visibly includes generated JSON. These are separate observations; this run does not prove staleness caused the ranking failure. Search also warns that stored embedder identity is absent and assumes the declared `qwen3-embedding:0.6b`; the dimension check reports 1024 and conformant. We did not alter metadata to suppress that warning.

A useful next experiment would consistently start NPC questions in `prep`, then fetch fuller source evidence. Separately, reviewing corpus exclusions and missing campaign authority files would improve coverage. Neither repair was performed here.

## Verification and scope

Saved controller actions, search receipts and answers were checked for completion and valid evidence IDs. All five agent-selected searches exited successfully; three of six diagnostic searches correctly refused missing authority files. Spark 2 had no temporary child container remaining at the final check; its existing `clef-card-train` container remained running. Campaign sources and production service configuration were not changed.
