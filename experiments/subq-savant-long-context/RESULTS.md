# SubQ Savant 1.4 long-context results

**Savant got all 12 answers right at 1.04M input tokens. It gave the complete, minimal citation set for 8 of those 12.** Two placements lost one half of the evidence for a two-record join, even though the final answer was correct. For a workflow that needs to verify a ruling, check the source IDs as well as the answer.

## Run on December 10, 2026

The hosted model was `subq-savant-1.4` at low reasoning effort. The local baseline was Spark 1's `qwen4-35b-a3b-basalt` with the server's default sampling and thinking settings. Both received byte-identical synthetic user prompts at the shared sizes, verified by SHA-256. The three long trials per size moved the target records through the beginning, middle, and end of the ledger. The relevant-records control ran once for each model. Each request answered four questions.

All 23 scored requests returned parseable output with finish reason `stop`. The request runner streamed results and measured time to first visible answer content, excluding reasoning deltas. These times include the client/network path. The two model tokenizers counted the same input differently.

| Model | Input tier | Median reported input tokens | Median first answer | Median total | Exact answers | Exact citation sets |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Savant | Relevant records | 375 | 4.47 s | 6.11 s | 4/4 | 4/4 |
| Savant | 16K estimate | 16,976 | 2.17 s | 2.41 s | 12/12 | 10/12 |
| Savant | 64K estimate | 66,733 | 9.78 s | 10.92 s | 12/12 | 12/12 |
| Savant | 256K estimate | 265,711 | 8.78 s | 8.78 s | 12/12 | 12/12 |
| Savant | 1M estimate | 1,036,855 | 35.23 s | 35.67 s | 12/12 | 8/12 |
| Spark Qwen4 | Relevant records | 409 | 0.26 s | 1.88 s | 0/4 | 2/4 |
| Spark Qwen4 | 16K estimate | 22,658 | 3.23 s | 4.95 s | 4/12 | 6/12 |
| Spark Qwen4 | 64K estimate | 89,371 | 13.00 s | 14.65 s | 4/12 | 7/12 |
| Spark Qwen4 | 256K estimate | 356,125 | 65.15 s | 67.13 s | 2/12 | 6/12 |

One Savant 256K trial was retried after the client process was interrupted, and SubQ reported 265,600 cached input tokens on that retry. The two uncached 256K trials took 8.78 and 19.77 seconds total. The three uncached million-token requests took 27.15 to 58.74 seconds. These small samples and the difference in input token counts limit throughput comparisons. The observed settings do establish that Savant was faster on the largest shared prompts used here.

## Quality and implications

- **Different answer styles.** Exact scoring measures the specified literal answer and citation contract. Spark wrapped its JSON in code fences, often used sentences in answer fields, and still found the requested code, destination, and locker in all ten prompts. The substantive Spark error was uncertainty handling. Four answers asserted that the survey never activated when the ledger only established that the activation date was unknown.
- **Evidence coverage at a million tokens.** Two Savant answers cited the locker assignment without also citing the custodian link. In the same two placements, the destination answer included an extra, relevant superseded record. Those are different failures under exact citation-set scoring. A missing link weakens verification. A relevant extra citation mainly affects precision.
- **When to use the larger window.** Savant was correct on all four questions when given only the relevant records. The million-token run shows that it can recover the same answers from a much larger synthetic ledger. It leaves open whether full-context search is better than retrieval on a representative workload. This pilot reused the same four questions at each length and did not test the advertised 4M limit.

See the [protocol](README.md) and [runner](run.py). The [Savant receipts](measurements.json) and [Spark receipts](measurements.json) include latency, model-reported usage, and exact scores. Inputs were generated for this test and contain no campaign data.
