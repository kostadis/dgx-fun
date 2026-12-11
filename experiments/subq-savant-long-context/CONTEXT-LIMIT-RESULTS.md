# SubQ Savant near the 4M context limit

Savant completed a streaming Chat Completions request with **3,994,443 input tokens** and a **4,096-token completion allowance**. The input plus requested allowance was **3,998,539 tokens**, 1,461 short of 4 million. It answered all four questions and cited all the expected records.

## Method

Use the same generated ledger and four questions as the million-token pilot. The prompts contain synthetic records only. The eight target records sit between approximately 37% and 63% of the user text, with the questions at the end. Use low reasoning effort and measure visible time to first answer, complete response time, reported token usage, and exact answer and citation scores.

The 4M limit is shared between input and completion. The first request used a local estimate of 3,820,259 user-text tokens and reserved 16,384 tokens for reasoning plus the visible answer. The provider reported 3,959,695 input tokens, including framing. The follow-up used the observed tokenizer ratio to target a smaller gap to the boundary, with a 4,096-token completion allowance. [SubQ token limits](https://docs.subq.ai/endpoints/chat-completions-api/#token-limits)

This checks capacity and evidence recovery for a small set of synthetic questions with known answers. It does not establish accuracy across a four-million-token campaign corpus.

## Measured results

| Request | Reported input | Completion allowance | Completion used | First visible answer | Total | Exact answers | Exact citations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Initial | 3,959,695 | 16,384 | 817 | 151.29 s | 151.52 s | 4/4 | 4/4 |
| Calibrated | 3,994,443 | 4,096 | 941 | 246.35 s | 247.07 s | 4/4 | 4/4 |

Both requests ended normally with `stop` and reported zero cached input tokens. The calibrated request used 858 reasoning tokens out of 941 completion tokens, giving 3,995,384 total tokens used. Almost all elapsed time preceded the first visible answer.

The two [request receipts](measurements.json) include prompt hashes, token usage, and scores. Replay with [run.py](run.py) using `savant --lengths 3853500 --rotations 1 --effort low --max-tokens 4096` and a receipt path supplied by `--out`. The lengths passed to the script are local tokenizer estimates. Use the provider's usage field for the actual counts.
