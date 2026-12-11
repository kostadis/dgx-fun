# Savant 1.4 on long campaign records

Technical brief for Richard Rabbat · December 10, 2026

Savant handled a request with **3,994,443 input tokens** and returned all four expected answers with their supporting record IDs. On a real collection of **563 session summaries**, it answered all 13 questions correctly and provided complete support for 12. The clearest benefit was finding evidence across a collection when we could only guess what to retrieve. The recurring failure was subtler than a wrong answer. Savant could recover the right fact and cite a nearby chapter that never established it. That distinction matters if the output is going into a ledger or an automated audit.

## What we ran

We used streaming Chat Completions with the versioned model ID `subq-savant-1.4`. Most requests used `low` reasoning effort and a 16,384-token completion budget that included reasoning. We recorded provider-reported usage, time to first visible answer content and time to completion. First-visible timing excludes reasoning deltas. The timing includes client, network and provider work, so it cannot isolate context processing or reasoning. The campaign tests injected Markdown summaries into the prompt. The results here concern the Chat Completions endpoint, including when we used it to carry out a search. [SubQ endpoint documentation](https://docs.subq.ai/endpoints/chat-completions-api/) · [Measured request receipts](measurements.json)

The synthetic corpus had dated records, similar names and superseded decisions. Four questions tested exact lookup, choosing the effective decision, joining two records and returning unknown for an unsupported fact. We rotated evidence across early, middle and late placements in the smaller tests. The real corpus held published summaries from ten campaigns, with repeated aliases, evolving theories and explicit distinctions between what happened and what characters believed. For matched local comparisons we sent the same prompt bytes to a Basalt 35B model served on one DGX Spark. Token counts came from each backend’s own tokenizer. This was an exploratory comparison of two deployments with small samples, limited question sets and no Claude timing. [Synthetic runner](run.py) · [Campaign runner](campaign_corpus.py) · [Pinned public corpus](https://github.com/kostadis/campaigns-public/tree/2306d310602a3742d7ea7d9febcb473f7742b99b)

## How far the context went

| Input and test | Answer and evidence result | First visible / total |
| --- | --- | --- |
| About 1.04M synthetic tokens, three placements, low effort | 12/12 answers, 8/12 exact citation sets | 35.23 / 35.67 s median |
| 3,959,695 synthetic tokens | 4/4 answers with exact citations | 151.29 / 151.52 s |
| 3,994,443 synthetic tokens | 4/4 answers with exact citations | 246.35 / 247.07 s |
| 1,252,411 real tokens across 240 summaries | 13/13 answers, 13/13 with complete evidence | 135.90 / 147.92 s |
| 3,104,879 real tokens across 563 summaries | 13/13 answers, 12/13 with complete evidence | 173.18 / 189.22 s |

The calibrated near-limit request reserved 4,096 completion tokens, for a combined budget of 3,998,539 tokens, 1,461 below the documented limit. The API reported zero cached input tokens and 941 generated tokens, including 858 reasoning tokens. The eight target records sat at roughly 37–63% of the text, and we asked the same four short questions in both near-limit calls. This establishes that the service accepted and used an uncached input close to 4M tokens. We still need to test evidence near both ends at that size, more realistic distractors and longer answers. [Synthetic pilot](RESULTS.md) · [Context-limit receipts and design](CONTEXT-LIMIT-RESULTS.md)

The real corpus started with Tyranny of Dragons, Storm King’s Thunder and Out of the Abyss. Expanding to all ten campaigns preserved all 13 answers on one replay. The one incomplete citation paired the correct Out of the Abyss chapter with a Tyranny of Dragons voyage chapter instead of the chapter that established Malfire’s Emerald Enclave connection. The additional material left the answer intact, and an automated consumer following the citations would miss half the support. A single run at each scope gives us an example of citation failure and leaves its frequency open. [Campaign corpus results](CAMPAIGN-CORPUS-RESULTS.md)

## Where broad context earned its cost

We compared full-context reading with lexical retrieval using 12 questions drawn from 63 Phandalin summaries. Retrieval used BM25 over overlapping 256-word passages with a 190-word stride and returned six passages per question. Each backend received the same passages. The retrieved arm used 12 serial calls and the full arm used one call per backend for all 12 questions.

| Evidence supplied | Savant 1.4 | Basalt on one DGX Spark |
| --- | --- | --- |
| Top six passages per question | 9/12 complete and supported, 85.51 s total | 9/12 complete and supported, 14.29 s total |
| All 63 summaries in one call | 12/12 factually correct, 11/12 fully supported, 79.97 s | 12/12 factually correct, 11/12 fully supported, 129.95 s |

The retrieved arms used about 27K prompt tokens per backend across 12 requests. The full arms used about 556K and 558K. With a useful set of passages in hand, the local model answered cheaply in elapsed time. Both models missed the same three facts under top-six retrieval. Reviewing the actual passages confirmed that the missing evidence concerned the transport refusal, Petunia’s stamp and the conditions for overriding Axeholm’s defenses. The full-context arms recovered the three facts. [Retrieval results and run details](RETRIEVAL-RESULTS.md)

Expanding retrieval to 24 passages recovered two misses. For the transport question, a query with the nickname “Shrimpy” surfaced the refusal and lost the evidence tying that nickname to Rob. Combining hits from the original and alternate queries supplied both parts. The successful local requests in a selective replay totaled 20.46 seconds. That figure excludes failed attempts, human choice of which queries to expand and workflow overhead. It shows what an effective routing policy might save. A head-to-head test still needs to include the cost of deciding when the evidence is insufficient. [Retrieval runner](retrieval_followup.py) · [Selective replay](RETRIEVAL-RESULTS.md)

## Reasoning effort helped one failure mode

We replayed three identical one-million-token prompts at `low`, `high` and `max`. Prompt hashes matched and all calls reported zero cache hits. All settings produced 12/12 correct facts. The exact citation score rose from 8/12 at `low` to 12/12 at both higher settings. With `low`, only one of three runs supplied both source records for the join. Exact-set scoring also penalized a relevant superseded record when it appeared as an extra citation. Missing required evidence and citing extra relevant evidence are distinct failure modes for downstream readers. [Reasoning effort results](REASONING-EFFORT-RESULTS.md)

On the fixed 555,972-token Phandalin batch, all three settings gave the same 12/12 answer and 11/12 complete evidence scores. Each named Neverember correctly, then cited only the merchant-route chapter and omitted the chapter that supplied his name. Elapsed time rose from 79.97 to 102.48 to 173.37 seconds, and reasoning tokens rose from 1,539 to 1,942 to 3,433. The synthetic timings went in a different order. Median times were 35.67, 152.76 and 78.76 seconds, with substantial spread across the three prompts at each higher effort. I would treat effort as a quality and budget control. These runs are too sparse to characterize the latency of an effort setting. [Reasoning effort measurements](REASONING-EFFORT-RESULTS.md)

## Savant as a lead generator for Codex

We asked “What was Iymrith’s goal?” over the 91 Storm Giants summaries. Savant took 64.36 seconds with 471,239 input tokens. A repeat over five manually selected chapters reduced input to 35,421 tokens, about 13× smaller. It still took 60.99 seconds and produced a long answer. Both got the core arc about changing form, seeking recognition and working with investors. The full answer misassigned the throne in Thistle’s theory, and the narrower answer conflated some investors and looters. Codex took 21.21 seconds to locate and verify the local evidence. That measurement stops before final prose, and the manual selection time is excluded from the narrow Savant call. We have no matched answer-quality and elapsed-time comparison against Codex or Claude. [Direct question results](DIRECT-QUESTIONS.md)

The better division of work appeared on “When does Thistle learn who Adimond Kroskas is?” Savant surfaced an early alias clue, a later suspicion, the chapter where Thistle witnesses the transformation and the chapter where an authority explicitly links the names. Codex inspected the cited summaries and distinguished **chapter 58**, when Thistle sees the transformation into an ancient blue dragon, from **chapter 69**, when the Imperator explicitly identifies Adimond, Iymrith and Doom as the same person. The Savant call took 122.94 seconds. Its value was narrowing an alias and timeline problem to specific chapters for verification. The handoff has no matched timing baseline. [Direct question and handoff notes](DIRECT-QUESTIONS.md)

## Auditing a ledger

We asked Savant to verify 24 substantive lines in a published Iymrith dossier plus four controls against the 91 Storm Giants summaries. The full audit took 247.19 seconds on 473,092 input tokens and used 9,097 reasoning tokens. All four controls received the expected verdict. The model marked 21 dossier lines supported and three mixed, with at least two false passes in the supported set. One line described Iymrith arriving after the party surfaced. In the chapter, Iymrith is already there when the party surfaces. Another line credited the explanation of her disguise to Thistle. In its explanation Savant acknowledged that Orsik supplied that detail, yet the overall verdict still passed. It also correctly caught an unsupported human-male guise and attributed the Hekaton recruitment theory to the character who proposed it. [Grounding audit](GROUNDING-AUDIT.md)

We split the disputed material into five atomic claims and checked them against the relevant chapter in a 6,835-token prompt. Savant got all five right in 2.45 seconds. Claim granularity and evidence scope both changed, so the replay cannot isolate which change drove the improvement. It did give us a design to test. Require a verdict and source excerpt per clause, then derive the line verdict from those checks. Auditing existing lines tests their support. A ledger also requires coverage of omitted events, explicit rulings, tracked supersessions and human decisions about what becomes canonical. I would use Savant to propose changes and surface disputes, with the reviewed ledger retaining authority. [Grounding audit and atomic replay](GROUNDING-AUDIT.md)

## What I would test next

- **Evidence as an API output.** Return the candidate claim, stable source ID, verbatim supporting span or source offsets, and epistemic status such as observed, reported or inferred. For a join, require a span for each premise. An early evidence stream would let Codex begin verification while Savant still works on the synthesis. I’d like to know which of these fields can be expressed reliably through the current endpoint and whether timing to first usable evidence can be measured separately.
- **Retrieval with a measured fallback.** Compare lexical retrieval, query expansion, full-context Savant and a routed combination on the same held-out questions. Give Codex the same budget and source access. Include unresolved alias chains, superseded facts and genuinely unanswerable questions. Score complete evidence, false passes, abstention, wall time, tokens and manual verification. Repeat runs with cache usage and order recorded.
- **Capacity and timing at the boundary.** Sweep evidence across the first and last few percent of 4M inputs, vary the answer budget and run repeated cold and warm trials. A token-budget preflight and timing split for queueing, context processing, reasoning and first evidence would help identify what was behind the long time to first visible answer in our runs.

The immediate use I see is broad evidence discovery over a corpus that is easy to supply wholesale and hard to query precisely. The next step is to measure how often Savant’s leads survive source verification and how much work they save once the downstream checks are included. [Experiment index and reproduction notes](README.md) · [Machine-readable measurements](measurements.json)
