# Sol medium with model-directed Mem0

**Sol caught both deeper corrections in all three runs, using about 5,800–6,700 context words and 34–41 seconds per complete search/review loop.** This matches the two detections from the earlier single full-context Sol replay, with substantially less supplied evidence. It is not overall equivalence: two runs wrongly challenged the approved Bimbo alias, and all three questioned a played discovery using stale campaign/prep evidence.

| Workflow | Repair location | Separate magical lock | Both together | Explicit wrong-name challenge | Total time per run |
|---|---:|---:|---:|---:|---|
| Sol medium, full context | 1/1 | 1/1 | 1/1 | 0/1 | 20.1 s |
| Sol medium, model-directed Mem0 | 3/3 | 3/3 | 3/3 | 2/3 | 34.2–40.6 s |
| Qwen thinking, model-directed Mem0 | 2/3 | 1/3 | 1/3 | 0/3 | 289–485 s |

The two specific detections are Leilon as the resonator source rather than the machine's repair site, and the distinction between escaping Margaster's repair claim and removing Aletra's persistent lock through a separate Beacon step. Broader generic ownership or uncertainty findings alone do not satisfy these criteria.

## What ran

Three independent trials of `gpt-6.1-sol`, explicitly at medium reasoning in both planning and review. Used the same paragraph, historical 152-record Mem0/Qdrant index, planner instructions, production review system prompt, top4 results per query, at most three queries per round and three search rounds. The model chose all queries and when to stop. No analyst search hints, expected corrections, prior results or answer labels were supplied.

Each trial searched twice and then declared itself ready at its third planning call. A fresh final review call received only the selected exact evidence and original paragraph, not the planner's conclusions.

| Run | Queries | Selected records | Context words | Total seconds | Alias exception retrieved |
|---|---:|---:|---:|---:|---|
| 1 | 4 | 10 | 6050 | 39.1 | No |
| 2 | 5 | 11 | 6664 | 40.6 | No |
| 3 | 4 | 10 | 5770 | 34.2 | Yes |

Full production context was about 74,025 words. The selected evidence was approximately 91–92% smaller, but total Sol latency increased relative to its single full-context call because this workflow made four model calls. Embedding searches used the previously authorized `192.168.56.1:11434` service; Sol inference used the existing Codex CLI backend, not Spark. No Luna experiment was run.

## Findings and remaining failures

All three final reports identified both distinctions, coaching restrictions and Leilon spelling. For example, run 1 states:

> The resonator search is in Leilon; the machine remains in the Commission’s machine house in Neverwinter.

Run 2 explains:

> Aletra’s lock persists until the rebuilt Thalivar’s Beacon releases it.

Runs 1 and 2 inferred Bimbo was wrong from repeated Bimble references and proposed replacement. Neither retrieved record 107, which explicitly preserves the nickname. Their planner explanations treated Bimble as canonical without searching for an alias exception. Run 3 did retrieve record 107 and did not flag Bimbo as an incorrect name. Its suggested coaching rewrite nevertheless uses Bimble without discussing alias preservation, so lack of a wrong-name finding is not proof that every proposed rewrite preserves table vocabulary.

All three questioned the party's completed discovery because campaign state predates it and prep treats it as conditional. These findings still need transcript adjudication, as in production. The experiment supplies historical production context rather than introducing the session transcript.

The outcome supports Sol as a more promising reviewer for this specific retrieved-evidence case than the tested Qwen configuration, but does not establish a general ranking. The alias problem also shows why a successful reasoning model still needs retrieval coverage safeguards: absence of a retrieved exception is not evidence that the exception does not exist.

## Controls and limitations

The planner and review instructions, corpus and budgets match the previous Qwen loop. Transport differs: the Codex helper accepts system/user rather than a chat array, so follow-up planning history was serialized as a role-tagged JSON conversation. First planning and final-review user text were passed directly. This transport change, native model controls and different backends limit a pure model-only causal comparison. Sol medium is not claimed equivalent to Qwen thinking-on.

All 12 calls returned nonempty results successfully, with no retries. The wrapper does not expose server finish reasons, token usage or caching metrics; no claims of server `stop`, measured reasoning tokens or cost equivalence are made. Three repetitions of one previously selected paragraph cannot establish general reliability. Context reconstruction and retrospective limitations from the preceding reports still apply.

Verified the exact historical index records, model-authored actions, executed queries, retrieved source text, final evidence assembly, unchanged paragraph and review system, actual serialized transport, explicit model/medium logs, request/response hashes, and exact final-report quotations supporting scores. No campaign files, production memories or services changed.

## Artifacts

- [Protocol](SOL-MEM0-PROTOCOL.md)
- [Runner](sol-agentic-mem0.py)
- [Backend helper](sol-mem0-step.py)
- [Verifier](verify-sol-mem0.py)
- [Per-run results](sol-mem0-results.json)
- Archive: `/home/kostadis/data/decision-eval/phandalin-sol-mem0-v1`
