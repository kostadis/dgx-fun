# Qwen: full historical context and full document

The missing baseline was attempted on 3 December 2026, but **no final review was produced**. The first call spent the entire 32,000-token output allowance in reasoning, terminated with `finish_reason=length`, and triggered the runner's incomplete-generation assertion. The planned second and third trials were not started. This is one incomplete attempt, not three failed reviews and not a zero-accuracy score.

## Question and controlled input

The goal is to preserve decision quality while using a simpler/local model, with full context retained. This baseline removes retrieval reduction from the request. It does not test Mem0.

Used the same `qwen3.8-flash-next-ninfer` service on Spark 1 as the previous successful full-context paragraph tests. Thinking was enabled. The original production system prompt, exact historical context, source order, sampler configuration and 32,000-token output allowance were unchanged. The only input change was replacing the 94-word target paragraph with the complete frozen 3,702-word Chapter 62 pre-review document. The combined user input contained 77,732 whitespace-delimited words.

The live endpoint advertised 262,144 context tokens. The 139,533 prompt tokens plus 32,000 allowed output tokens fit within that limit. This was an output-budget termination, not an input-context overflow. Server accounting does not prove attention to every input fact.

## Observed result

| Measure | Trial 1 |
|---|---:|
| Wall time | 875.995 seconds (14.6 minutes) |
| First streamed token | 5.57 seconds |
| Prompt tokens | 139,533 |
| Cached prompt tokens (included above) | 123,414 |
| Completion tokens | 32,000 |
| Reported reasoning tokens (included in completion) | 32,000 |
| Visible final report | Empty |
| Finish reason | length |
| Planned / attempted trials | 3 / 1 |

No correction detection, rejected-topic repetition, or remedy quality score is available. Intermediate reasoning was preserved for audit but is not a substitute for the requested final report. The checker was not rerun with a changed prompt, smaller target, disabled thinking, or a larger allowance. The incomplete trial and error log were retained.

## What this establishes and leaves open

The previously successful paragraph configuration did not finish this full-document attempt within its existing output budget. We still do not know whether the model would produce comparable decisions with full context and the full document if permitted a larger budget. Nor does this establish why earlier reduced-context workflows degraded.

A follow-up can increase only the output allowance while preserving this failed attempt as the 32,000-token condition. That would measure whether additional generation budget enables completion, while recording the extra latency and reasoning tokens. It would not be evidence that model simplification saves resources unless quality and resource use are compared against an appropriate reference. No dollar cost or electricity estimate is inferred from these local token counts.

The historical context still predates the target session and omits its transcript, as in the original production generation step; production ordinarily adjudicates proposed findings against that transcript afterward. A successful first-pass report would not by itself establish equivalence to that complete workflow.

## Integrity and artifacts

The offline verifier confirmed exact historical context and system-prompt equality with the archived paragraph test, identical non-target request settings, the complete target and its known hash, SSE reconstruction of reasoning and empty final output, receipt/response hashes, usage equality, and fit within the advertised context limit. Integrity verification passed; generation completion did not.

- Protocol: `SPARK-FULL-PROTOCOL.md`
- Runner: `spark-full.py`
- Verifier: `verify-spark-full.py`
- Machine-readable usage and status: `spark-full-results.json`
- Archive: `/home/kostadis/data/decision-eval/phandalin-spark-full-v1`

No campaign documents, production prompts, model settings or services were changed. The research paper's previous statement that this baseline was never attempted now requires this qualification: it was attempted, but full-document decision quality remains unmeasured.
