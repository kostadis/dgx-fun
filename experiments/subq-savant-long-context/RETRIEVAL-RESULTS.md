# Whole corpus versus retrieved evidence

**Full context recovered three partial answers from the first retrieval pass. Spark recovered those same three with a wider search and one focused follow-up.** For this sample, keep retrieval as the default and retry when a question still has an unsupported part. Savant was the faster full-corpus option and remains useful when a focused search is hard to formulate.

## Setup

The corpus was all 63 published Phandalin summaries at commit `2306d310602a3742d7ea7d9febcb473f7742b99b`. Only files from the published `Phandalin/summaries/` tree were sent to Savant. Twelve questions were written against the public chapters before running either model. Each response was judged on whether it answered all requested parts and whether its citations supported those parts in the supplied text. The fact score does not count incidental embellishments as requested facts. [Published corpus](https://github.com/kostadis/campaigns-public/tree/2306d310602a3742d7ea7d9febcb473f7742b99b/Phandalin/summaries)

Both models answered the same 12 questions in one request for the full-context arm. In each retrieval arm, they received the same top six passages in a separate request for each question. BM25 ranked overlapping 256-word passages with a stride of 190 words. Savant used low reasoning effort and Spark Qwen4 used its service defaults. Hashes verified that the user prompts matched between models within each arm.

| Reader and evidence | Complete requested answers | Complete with supporting citations | Input tokens across requests | Summed request time |
| --- | ---: | ---: | ---: | ---: |
| Spark Qwen4, top six | 9/12 | 9/12 | 26,943 | 14.29 s |
| Savant, top six | 9/12 | 9/12 | 27,020 | 85.51 s |
| Spark Qwen4, full corpus | 12/12 | 11/12 | 557,518 | 129.95 s |
| Savant, full corpus | 12/12 | 11/12 | 555,972 | 79.97 s |

The full requests were uncached. Times are client-side measurements from this run, with one full-corpus observation per model. The retrieved requests were sequential and median time per question was 1.21 seconds for Spark and 5.71 seconds for Savant. Full-context timing covers the 12-question bundle. Savant's first visible content arrived at 67.68 seconds and Spark's at 117.70 seconds.

## Where retrieval fell short

The automatic audit flagged six questions because a literal evidence anchor was absent from the top six. Manual inspection located equivalent supporting passages for three of those. Both models answered all nine questions for which the retrieved passages had enough evidence. Both left the same three answers incomplete.

| Missing answer part | Full-context result | Local retrieval recovery |
| --- | --- | --- |
| Who refused to transport the orc to Neverwinter | Both named Tibor and cited the right chapters | Top 24 still missed the refusal. A second search using the retrieved nickname found the refusal, and merging those hits with the original hits preserved the orc’s real name. |
| How Petunia was identified | Both gave the stamp. Savant cited the chapter containing it. | Top 24 found the stamp in Chapter 018. |
| Who supplied the Axeholm override and on what conditions | Both named the Chief Accountant, identified both conditions, and cited the right chapters | Top 24 found the negotiation in Chapter 030. |

The alias search alone recovered the refusal but replaced the orc’s real name with his nickname. The **union of original and follow-up passages** answered and cited both parts in 1.23 seconds. Replaying the 12 top-six requests with the successful recovery calls sums to about **20.5 seconds of model request time**. That is a selective replay using manually chosen follow-ups. It excludes orchestration, failed attempts, and human review. It demonstrates recoverability, without establishing the performance of an automatic retry policy.

The full-context responses also had citation gaps outside retrieval. Savant named the official responsible for the shipping closure but cited the chapter about the alternate supply route. Spark named the cow's stamp but cited chapters that described the cheese trade. Spark also added an unsupported claim that killing the treant was required for the ritual. Full context gave the models access to the missing evidence, while checking the cited chapters remained necessary.

## Reproducing the comparison

Use [retrieval_followup.py](retrieval_followup.py) with a local checkout containing the pinned public commit. Passing only the checkout and `--out` saves the retrieval audit. Use `--backend spark` or `--backend savant` with `--arm full` or `--arm retrieved` for the main comparison. Use `--top-k 24 --cases Q01 Q04 Q05 Q06 Q09 Q10` for the wider local control. The focused Q01 search used the query `Shrimpy refused to take or transport him to Neverwinter` and deduplicated its six results against the original six by chapter and word offset. Logs and [run receipts](measurements.json) are stored locally.

This experiment measures one fixed BM25 baseline on one public campaign and twelve questions. It leaves open how often the same problem occurs in the existing Cognee or hybrid retrieval workflows.
