# Claude controller + trained sub-agent + Mem0: KP trial

The requested loop ran successfully, but it **did not recover KP's actual motivation**. Claude rejected the trained model's invented van Richten connection and declined to make up an answer from incomplete retrieval. The comparison without the trained sub-agent reached essentially the same conclusion. This trial demonstrates a useful check against hallucination, not successful world-state answering or a benefit from the trained sub-agent.

## What Claude actually did

Question: **What is KP's motivation?**

1. Asked the trained six-campaign Qwen3-0.6B SFT model that exact question, with no notes.
2. Received: “KP wants to become a self-described 'interplanar-vampire-killer, trained by the great van Richten.' His frustration with the current system pushes him to prove his own competence through independent work.”
3. Chose the Mem0 query `KP motivation goals wants`.
4. After reading those results, chose `"Coordinating Force" KP purpose chessboard`.
5. Finished with an answer stating that the retrieved evidence did not establish KP's motivation and explicitly discarded the van Richten claim.

Claude was allowed a second sub-agent call with retrieved evidence and a third search, but chose neither. The host enforced a small tool budget and executed only Claude's selected actions. This is a model-driven tool loop with a trained model as one tool, not a separate general-purpose Qwen agent. Native Claude shell/file/web tools were disabled. The controller resolved to `claude-sonnet-5-5`, medium effort, through the authenticated Claude Code account.

Read the [exact final answer](loop/answer.md), [action/tool history](loop/history.json), or [protocol](PROTOCOL.md). These files contain selected actions, evidence and answers, not a requested private reasoning trace.

## Comparison: Claude + Mem0 alone

Without access to the trained model, Claude chose the same initial search and a similar follow-up (`Coordinating Force (KP) purpose chessboard`). It also said the retrieved evidence did not establish KP's motivation. It retrieved seven unique records versus six in the full loop.

The trained sub-agent supplied no useful fact in this run. It added a false claim which Claude then had to reject. This is one question and one trial per condition, so it does not prove the sub-agent can never help.

The memory-only answer ends by suggesting a firm answer would be a GM decision. That wording overreaches: KP's motivation **is already documented elsewhere**. The demonstrated problem is this retrieval context, not an absence of established canon. See [memory-only answer](memory_only/answer.md).

## Why the answer was missing

The existing 152-record Phandalin Mem0 snapshot contains registry, campaign/world-state and selected prep/correction excerpts. It **does not contain `docs/KP.md`**, the detailed dossier that produced the useful notes-assisted answer in the preceding test.

The store does contain two partial Optimization Codex references, in records 8 and 26. Neither run retrieved either record. Thus there are two distinct gaps:

- **Coverage:** the main source of KP's motives is not indexed.
- **Retrieval:** even the available partial Codex references were not selected by these searches.

The first query retrieved records 65, 69, 77 and 68. Both controllers followed the “Coordinating Force” wording in those results, leading into older planning/audit material rather than the relevant Codex material. No hand-picked KP answer was inserted to make the loop succeed.

By contrast, the previous direct-notes probe supplied 2,275 words from `docs/KP.md`, and the small model then correctly described optimizing the multiverse for predictability and control. That comparison establishes what evidence was available in that probe; it is not a matched retrieval benchmark.

## Time and usage

| Measure | Claude → trained model → Mem0 | Claude → Mem0 |
|---|---:|---:|
| Controller calls | 4 | 3 |
| Trained-model calls | 1 | 0 |
| Mem0 searches | 2 | 2 |
| Elapsed time | 75.52 s | 8.73 s |
| Claude estimated list-price cost | $0.1014 | $0.0917 |
| Claude output tokens | 931 | 803 |
| Claude ordinary input tokens | 8 | 8 |
| Claude cache-read input tokens | 3,108 | 10,543 |
| Claude cache-creation input tokens | 22,941 | 20,642 |

The elapsed-time comparison is **confounded by startup and cache warming**. The first run's searches took 46.20 seconds in total; the second run's took 0.25 seconds. The trained-model call took 18.84 seconds including container/model startup and transfer, but generation itself took only 1.33 seconds (70 input / 42 output tokens). Do not interpret the 75.52-vs-8.73 difference as a steady-state architecture benchmark.

Claude costs are CLI-reported list-price estimates, not a claim about subscription billing. They exclude the readiness check, primary Codex work, embeddings, and local compute/electricity. Detailed usage: [summary.json](summary.json).

## Memory and operational controls

Mem0 2.2.1 used a copied local Qdrant store and the existing authorized Ollama query-embedding service at `192.168.56.1:11434`. That endpoint was not identified as either Spark. Only query text went to the embedding service; stored source vectors were reused. Relevant retrieved excerpts and tool answers were sent to Claude's first-party service as requested by its controller role. This run is therefore not entirely local inference.

All inline citations point to retrieved records. The memory-only controller’s declared evidence-ID list differs from its inline citations; both are retained in [verification.json](verification.json).

No model answer was written into Mem0. Collection size remained 152. Campaign sources, original memory snapshot and serving configurations were not modified. Trained-model inference used a finite, network-disabled container on Spark 2, removed on exit.

The restored environment initially lacked the optional Ollama adapter; it was installed and the run restarted before any controller trial. Mem0 also reported missing spaCy and fastembed, so optional BM25 keyword search was disabled. This was semantic retrieval, not a demonstration of a complete hybrid-search configuration. The saved dependency lock and run logs retain those details.

## Next experiment suggested by this result

Populate a separate memory collection with the authoritative KP dossier and its dated rulings, plus realistic distractors, then repeat both conditions with matched warm-up. That would test whether Claude can retrieve and apply the correct state—and whether asking the trained model adds value once retrieval coverage is adequate. This trial does not silently make that memory change.
