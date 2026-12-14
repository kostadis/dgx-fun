# Soma–Adabra: direct versus assisted Codex

The small-model suggestion did not reduce retrieval work or reported Codex tokens on this question. Both runs found and read the same adjudication record with **one search and one source read**. The source-read text is byte-for-byte identical. Both explained the interventionist-versus-naturalist disagreement correctly and kept later Tiamat recruitment separate from the hearing's cause.

| Measure | Direct | Assisted |
| --- | ---: | ---: |
| Input tokens | 76,738 | 79,356 |
| Output tokens | 341 | 316 |
| Input + output tokens | 77,079 | 79,672 |
| Cached input tokens | 0 | 0 |
| Searches / reads | 1 / 1 | 1 / 1 |
| Codex loop seconds | 21.62 | 18.51 |

Assisted used **3.4% more** reported Codex tokens. Its controller loop happened to finish 3.11 seconds sooner, but a single sequential pair cannot attribute that timing difference to the suggestion. The local model added 80 input and 37 output tokens, 1.21 seconds generation, and 18.31 seconds including cold startup/transfer. The assisted component times sum to 36.82 seconds, compared with 21.62 direct.

## Exact queries

- Direct: `Soma Adabra why turned against Adabra betrayal motive Phandalin`
- Assisted: `Soma Adabra turned against betrayal motive Queen Cult of the Dragon`

Both next read `adjudication_outcome.md` and finished. The small model's unsupported Queen/Cult story entered the assisted query but was rejected in the answer. Mneme could find the relevant evidence from the character names and question alone in this case.

## Method and limitations

The direct run used the same runner, question, retrieval tools, Phandalin prep scope, limits and CLI defaults as the prior assisted run, with the suggestion omitted from every controller input. No prior conversation or assisted result was supplied to direct Codex. The assisted run occurred first; order was not randomized. The default model was not explicitly pinned and its resolved identifier is absent from the JSON usage events. Each action starts a fresh ephemeral CLI call and resends accumulated evidence; totals include repeated runtime instructions and history. These are harness usage totals, not unique document tokens or dollar costs. Only one pair was measured. Runtime overhead is not fully isolated.

The earlier Neverember pair favored the suggestion. This pair does not: the benefit appears question-dependent and needs repeated, broader testing before a general claim.

## Saved evidence

- [Direct answer](direct/answer.md)
- [Assisted answer](assisted/answer.md)
- [Small-model answer and usage](subagent-1-response.json)
- [Comparison metrics](comparison.json)
- [Direct runner](run_direct.py)

Action, input, evidence and usage files are preserved in each arm. Both runs completed successfully and used the same source-read text. No campaign source or index configuration was changed.
