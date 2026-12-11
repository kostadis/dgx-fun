# SubQ Savant 1.4 reasoning effort

More reasoning fixed the missing citations on the synthetic million-token test. It left the same citation gap on the published Phandalin summaries. For this campaign workload, the extra wait did not buy better evidence coverage.

## Method

Replayed the three original million-token synthetic prompts and the original 12-question Phandalin prompt with `reasoning_effort: high` and `max`. Compared them with the recorded `low` runs. All requests used streaming Chat Completions and the same 16,384-token completion cap. Prompt hashes and provider-reported input counts matched across settings. Every request reported zero cached input tokens and ended with `stop`. The hosted endpoint samples at temperature 1 and these are small samples from separate runs. Timing includes provider queueing and streaming. [SubQ reasoning settings](https://docs.subq.ai/endpoints/chat-completions-api/#reasoning-effort)

## Synthetic ledger at about 1.04 million input tokens

Each setting answered four questions at three different evidence placements. Exact citation-set scoring rejects extra records as well as missing ones.

| Effort | Exact answers | Exact citation sets | Both records cited for the two-record join | Median total | Median reasoning tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Low | 12/12 | 8/12 | 1/3 | 35.67 s | 230 |
| High | 12/12 | 12/12 | 3/3 | 152.76 s | 629 |
| Max | 12/12 | 12/12 | 3/3 | 78.76 s | 625 |

High and max both supplied the missing custodian record in the two placements where low had cited only the locker assignment. They also omitted the extra superseded record that low had included twice. The observed max median was below high's in this sample. Individual times varied widely, from 43.27 to 160.08 seconds on high and from 46.01 to 127.77 seconds on max.

## Published Phandalin summaries at 555,972 input tokens

Each setting answered the same 12 questions in one request. The citation score checks whether the cited chapters support all requested facts, allowing extra relevant citations.

| Effort | Complete requested answers | Complete with supporting citations | Total | Reasoning tokens |
| --- | ---: | ---: | ---: | ---: |
| Low | 12/12 | 11/12 | 79.97 s | 1,539 |
| High | 12/12 | 11/12 | 102.48 s | 1,942 |
| Max | 12/12 | 11/12 | 173.37 s | 3,433 |

All three settings correctly named the official who ordered the shipping closure and explained why a merchant's prices held. Each cited Chapter 053, which supports the prices explanation, while omitting Chapter 051, which establishes the order. The repeated citation gap matters more for this workflow than the increase in reasoning tokens.

See the [synthetic baseline](RESULTS.md), the [full-corpus comparison](RETRIEVAL-RESULTS.md), and the [new request receipts](measurements.json). The two benchmark runners accept `--effort low|high|max`.
