# Mem0 retrieval versus full context for the Phandalin paragraph

**This first Mem0 retrieval setup reduced context by about 88%, but did not reliably preserve the full-context result.** Qwen with thinking caught the repair-location distinction in 1/3 runs and the separate magical-lock distinction in 2/3, versus 3/3 for each using full context. Without thinking, both evidence conditions missed both specific distinctions in all three samples.

| Evidence / Qwen mode | Repair location | Separate magical lock | Both in same run | Per-run latency |
|---|---:|---:|---:|---|
| Full context, thinking | 3/3 | 3/3 | 3/3 | 361–505 s |
| Mem0, thinking | 1/3 | 2/3 | 1/3 | 223–228 s |
| Full context, no thinking | 0/3 | 0/3 | 0/3 | 67 s cold; 15–19 s warm |
| Mem0, no thinking | 0/3 | 0/3 | 0/3 | 18 s cold; 8–13 s warm |

All six Mem0 responses incorrectly proposed changing the approved Bimbo nickname. None of the three full-context thinking responses treated it as a factual name error. Three samples of one diagnostic paragraph are not a general reliability estimate, and the conditions were not randomized.

## What Mem0 did

Indexed the same historical production context used in the prior replay: 13 source sections, including the rendered entity registry, campaign/world state, party and glossary references, and the historical prep/handout/mechanics selection. No saved Chapter 62 findings, decisions, or expected answers were indexed. Source reconstruction and its historical limitations are documented in [the production replay](PRODUCTION-PARAGRAPH-RESULTS.md).

Split each source into exact 600-word windows, with 100 words of overlap and source/heading metadata: **152 records**. Stored them in an isolated Mem0/Qdrant index using `add(infer=False)`, so there was no LLM extraction, summarization or consolidation. Embeddings used the previously authorized `qwen3-embedding:0.6b` service at `192.168.56.1:11434`, which is distinct from the Spark hosts. Model inference ran on Spark 1.

Searched the paragraph (top 12) and each of its four sentences (top 3 each), threshold 0. Unioned the results and presented them in original source order. This returned **16 records and 8,997 context words**, versus about **74,025 words** in full context. The retrieval policy was fixed before inspecting hits and was not tuned after outputs. All six calls used the identical frozen retrieved evidence.

The log reported that the optional spaCy full model was unavailable; retrieval still completed successfully. This environment's behavior is preserved in the archive rather than treated as equivalent to all possible Mem0 configurations.

The original production system prompt and target paragraph were unchanged. Context packaging now includes source labels and chunk boundaries, so the experiment changes evidence selection and packaging together. It does not isolate Mem0 from other retrieval algorithms, and does not test Mem0's automatic memory extraction/update features.

## Why the misses matter

**The topic evidence was retrieved.** Records 146–147 contain the repair contract, including the Commission machine-house location; record 148 contains the two-step repair/release table and Leilon resonator description, and record 149 explains the surviving Aletra lock and Beacon release. Records 132–133 repeat the separate-lock ruling. Campaign/world excerpts provide the Neverwinter context. The third thinking response successfully constructs the location distinction from this same evidence. The other failures therefore cannot be explained simply as absence of the relevant sources, though reduced redundancy and changed packaging may affect interpretation.

**The alias exception was not retrieved.** Record 107 contains “Keep the mangled Bimbo” but was absent from the selected set. No entity-registry passage was selected. This is a concrete retrieval coverage failure: topic similarity found the repair mechanics but lost an identity exception needed to avoid a bad correction.

The two mechanisms should remain distinct. The first needs investigation of model interpretation and evidence presentation; the second calls for retrieval that reliably includes applicable identity/ruling exceptions. This trial does not prove any particular fix will work.

## Per-run observations

- **Thinking 1:** caught the separate lock, coaching and spelling; missed the repair-location distinction. Proposed normalizing Bimbo and questioned discovery completion based on stale state.
- **Thinking 2:** missed location and the separate lock. It did question broad property-law ownership and town framing, so it found related concerns; these may earn partial credit under a broader historical-topic rubric. They do not demonstrate the specific contractual-versus-magical distinction scored here. It correctly noticed that no authoritative canon section was supplied, but still treated the absent alias as wrong.
- **Thinking 3:** caught both specific distinctions, coaching and spelling. It also proposed changing Bimbo and produced numerous additional unadjudicated concerns, including a literal reading of “buried” and stronger component conditions.
- **No-thinking 1–3:** all caught coaching and Leilon spelling; none caught repair location or the separate lock. All proposed changing Bimbo. Runs 2 and 3 invoked AUTHORITATIVE CANON despite no registry excerpts being supplied. Run 2 additionally asserted Vukradin was the only eligible fitter, rather than merely an obvious candidate.

The production process's later transcript adjudication remains necessary: these prompts use pre-session campaign/prep evidence and can question new events that actually occurred. No proposed edits were applied.

## Size, runtime and controls

Mem0 indexing took **13.4 seconds** and the five searches **0.13 seconds** in this run. These are separate from inference time and do not include all setup overhead. An index could be reused, but this test built one fresh index.

Qwen reported **16,343 prompt tokens with thinking** and **16,307 without**, versus 134,794 and 134,758 respectively for full context. The small on/off difference comes from the native template; source messages are identical across thinking settings. Both use the registry's 32,000-token output allowance, native sampler defaults, sequential calls, no seed pinning, and no retries. All requests finished normally with `stop`.

| Mem0 mode / run | Seconds | Completion tokens | Reasoning tokens | Cached prompt tokens |
|---|---:|---:|---:|---:|
| Thinking 1 | 228.1 | 8651 | 7071 | 0 |
| Thinking 2 | 222.8 | 8771 | 6660 | 16336 |
| Thinking 3 | 225.5 | 9101 | 6708 | 16336 |
| No-thinking 1 | 18.2 | 614 | 0 | 0 |
| No-thinking 2 | 13.4 | 631 | 0 | 16298 |
| No-thinking 3 | 8.2 | 394 | 0 | 16298 |

Median thinking latency decreased from 466.4 to 225.5 seconds, alongside weaker target detection. No-thinking median fell from 18.8 to 13.4 seconds, with neither condition detecting the specific distinctions. Prefix caching, unrandomized run order and uncontrolled external load limit causal timing claims.

Verified that the original system/target stayed identical, thinking-on/off payloads differ only by enable_thinking, all 152 indexed memories match exact source records, retrieval hits match stored records and declared selection, stream reconstruction matches final reports, all hashes/usage receipts agree, and positive scores have exact final-report quotations. Generated citation accuracy is not guaranteed by these artifact checks; unsupported canon references above are explicitly retained as model errors.

## Artifacts

- [Protocol](MEM0-PARAGRAPH-PROTOCOL.md)
- [Mem0 indexing/retrieval script](mem0-paragraph.py)
- [Inference runner](mem0-spark-paragraph.py)
- [Per-run results](mem0-results.json)
- [Full-context Spark comparison](SPARK-PARAGRAPH-RESULTS.md)

Local archives under `/home/kostadis/data/decision-eval/`:

- `phandalin-mem0-paragraph-v1`: source records, queries, Mem0 index, exact hits and frozen request.
- `phandalin-mem0-spark-thinking-v1`: three thinking outputs and scores.
- `phandalin-mem0-spark-nothink-v1`: three no-thinking outputs and scores.

This is evidence for improving retrieval coverage and presentation, not a conclusion that Mem0 cannot help. No campaign documents, production memories, or services were modified.
