# Does the trained model reduce Codex tokens?

In this single matched Neverember question, providing the saved trained-model hypothesis reduced reported Codex input-plus-output tokens by **39.3%**. Both answers explained territorial expansion, commercial control and the use of adventurers. The assisted answer explicitly left unification of the entire North unconfirmed. The direct answer included additional chapter-54 outcomes and distinguished them from earlier prep. Therefore the core answer was comparable, but the answers were not identical in coverage.

| Measure | Direct Codex | Codex with trained suggestion |
| --- | ---: | ---: |
| Reported input tokens | 198,867 | 120,599 |
| Cached input tokens (reported separately) | 0 | 21,888 |
| Output tokens | 538 | 402 |
| Input + output | 199,405 | 121,001 |
| Searches / source reads | 3 / 2 | 2 / 1 |
| Controller calls | 6 | 4 |
| Measured controller-loop wall time | 40.49 s | 23.19 s |

## Method

Same question, system prompt, Codex CLI defaults, schema, Phandalin prep-wing Mneme search, five results per search, three-search/two-read maximum, and 220-word answer limit. Each controller action was a fresh ephemeral Codex CLI invocation with the accumulated history; no prior conversation was supplied. No native model tool calls occurred. The external harness executed bounded retrieval and returned evidence. Direct ran first, assisted second.

Only the assisted arm received the previously generated SFT answer, labeled unverified. Its original usage was 86 input and 51 output tokens locally. It was replayed, not regenerated: this isolates the effect of that exact suggestion. Its historical generation took 1.42 seconds, or 18.68 seconds with container startup and transfer. Adding that cold cost to the assisted loop estimates **41.87 seconds**, versus 40.49 seconds direct. That estimate is not a new measured end-to-end run.

## What changed

Direct first searched generic goals/motives, read consolidated live state, then searched expansionism and read session prep, before verifying later outcomes. Assisted included the small model's unification/dragon-war terms in its first query, found and read history_of_neverwinter.md, then made one follow-up expansionism search. It retrieved the core evidence sooner.

## Limits

One pair on one already selected question cannot establish a reliable benefit. Fewer tokens partly accompany less detailed output. Runs were sequential, so caches and runtime warmup were not counterbalanced. The default model was not explicitly pinned and the JSON event stream did not expose its resolved model identifier; both used the same CLI configuration. The first-call reported input sizes also differ by more than the short suggestion alone, so these receipts include runtime/context overhead that the harness does not fully isolate.

The harness resends accumulated history and repeats Codex instructions on each action; totals are much larger than the question text. These are measured CLI usage totals for this implementation, not an estimate of an optimized persistent-session architecture. Cached input is shown separately; no dollar-cost conclusion is made. This measures inference runs, excluding experiment setup, this parent conversation and human analysis.

## Artifacts

- [Direct answer](direct/answer.md)
- [Assisted answer](assisted/answer.md)
- [Machine-readable summary](summary.json)
- [Protocol and saved suggestion](protocol.json)
- [Runner](run.py)

Each arm preserves exact inputs, actions, evidence, usage events and completion receipt. Assertions checked successful searches, action limits and absence of native tool execution. No campaign source or index configuration was changed.
