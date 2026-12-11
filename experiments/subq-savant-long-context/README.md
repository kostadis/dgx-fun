# SubQ Savant 1.4 long-context pilot

Does a larger context let Savant answer questions about an entire document collection while keeping evidence accurate and response times usable? Test that with a synthetic campaign-style ledger. Build the ledger from scratch with dated entries, similar names, superseded decisions, and plausible alternatives. Every question has a gold answer and source IDs. Prompts consist entirely of generated text.

## Comparison

| Condition | Approximate input size | What it checks |
| --- | ---: | --- |
| Relevant records | Under 2K tokens | Whether each model can solve the task when given the gold evidence |
| Shared window | 16K, 64K, 256K | How accuracy and latency change for Savant and the current Spark baseline |
| Extended window | 1M | Whether Savant retains accuracy above the shared test range |

Discover the currently served Spark model and check its configured context and output allowance before running the shared conditions. Run on the smallest shared set first. Hold the facts and questions fixed as the corpus grows. Rotate evidence placement across the beginning, middle, and end using fixed seeds. Score exact retrieval, reconciling superseded records, joining facts across records, and abstaining when evidence is missing. Include tests where the correct outcome is explicitly unknown. Report whether cited record IDs exist and actually support each answer.

Start with one short request to verify the API key has access to `subq-savant-1.4`. Use its versioned ID and Chat Completions. Omit temperature, set `reasoning_effort` to `low`, and reserve 16,384 completion tokens for both reasoning and the visible answer. Record a length-limited response separately. Measure time to first visible content, total latency, reported input tokens, cached input tokens, completion and reasoning tokens, and any rate or request-size errors. Use the provider's actual token counts when presenting the run. For the Spark comparison, record the served model, reasoning controls, and output limit. [Chat Completions API](https://docs.subq.ai/endpoints/chat-completions-api/) · [Model and context limits](https://docs.subq.ai/using-the-api/models/)

Advance to 1M after the shared trials return scorable answers. Focus the decision on evidence-grounded accuracy versus the relevant-records control, with the latency and token cost of providing the larger context. A top-line needle score alone misses errors caused by older records and contradictory evidence.

## Execution status

Completed on December 10, 2026. See the [results](RESULTS.md) and [runner](run.py). Live Savant calls use the local `.subqapi` credential. [SubQ quickstart](https://docs.subq.ai/)

## Follow-up

[Whole corpus versus retrieved evidence](RETRIEVAL-RESULTS.md) compares both readers on the 63 published Phandalin summaries and checks which retrieval misses a local follow-up can repair.

[Reasoning effort comparison](REASONING-EFFORT-RESULTS.md) replays the million-token prompts and the full Phandalin batch with `high` and `max`.

[4M context limit probe](CONTEXT-LIMIT-RESULTS.md) measures answer and citation recovery with 3,994,443 provider-reported input tokens.

[Published campaign corpus trial](CAMPAIGN-CORPUS-RESULTS.md) compares the ToDQ, Storm Giants, and Out of the Abyss summaries with all 563 published summaries.

## Technical brief and reproduction

- [Technical brief for Richard Rabbat](TECHNICAL-BRIEF.md)
- [Direct question comparison](DIRECT-QUESTIONS.md) and [grounding audit](GROUNDING-AUDIT.md)
- [Measured request receipts](measurements.json) contain usage, timing, prompt hashes, and machine-verifiable scores where available. Full prompts and response bodies are omitted.

Install `tiktoken` in a Python environment. Supply a Savant preview key via `SUBQ_API_KEY` or a local `.subqapi` file. For the local comparison, set `SPARK_CHAT_URL` to the full chat completions URL of your deployment. Campaign runners load tracked summaries from a checkout of [campaigns-public](https://github.com/kostadis/campaigns-public) at the pinned revision recorded in their code.
