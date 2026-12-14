# Adaptive Mem0 consistency pilot

Frozen Chapter 76 inputs and the same gpt-6.1-sol medium model as the fixed-retrieval comparison. The checker receives the entire summary and original campaign context. It chooses claim-specific searches and can read full retrieved ruling records, then search again or finish. This is an adaptive host-brokered tool loop, not fixed 100-word chunks and not unrestricted filesystem access.

Only the seven previously indexed pre-Stage-1 adjudication sections are searchable. Later Stage 1 adjudications are excluded. Search returns three excerpts per query; read returns the exact source record. Maximum eight model turns, with up to three queries per search turn. All actions and results are logged. Each turn is a fresh Codex invocation with the accumulated interaction transcript; runtime therefore includes repeated context processing. Backend errors stop the experiment.

This single-session pilot compares report content, known historical issues, repeated false-positive topics, search behavior and runtime against saved fixed-retrieval results. It cannot establish general superiority or isolate additional reasoning time from retrieval benefits. Inputs and traces are private under /tmp/consistency-agentic until archived. No campaign files or serving configurations are changed.

## Completed pilot results

The optional-tool diagnostic returned a report immediately without searching: seven findings, including the known campsite transcription issue and five historical false-positive topics. That is a failed test of tool use, preserved separately.

The required-search/read condition completed four model turns in 46.61 seconds: three targeted searches; read five source records (0, 2, 3, 4, 6); three follow-up searches; final report. Queries were chosen by the model from suspected inconsistencies, including scabbard naming, affiliations, the amulet, lizard detection and the campsite quotation. No Stage 1 decisions were available to search. This tests a required minimum memory consultation with adaptive queries, not spontaneous tool-use reliability.

| Condition | Findings | Known campsite garbles identified | Historical false-positive topics repeated | Other findings unadjudicated |
| --- | ---: | --- | ---: | ---: |
| Saved baseline | 10 | Yes | 3 | 6 |
| Saved fixed Mem0 retrieval | 5 | Yes | 2 | 2 |
| Adaptive required search/read | 3 | Yes | 1 | 1 |

The adaptive report retained the campsite garbles, the Khalessa trading-affiliation concern, and the Shield Guardian sentience concern. The Khalessa concern is a historically rejected finding. Guardian sentience remains unadjudicated here. The amulet holder/wearer concern raised by fixed Mem0 disappeared. Detecting the campsite issue does not validate the remedy: the adaptive report suggested clarifying or paraphrasing, whereas the historical approved action repaired the transcript and matching quotation. Production quote handling still needs its normal review gate.

The result is promising for targeted memory consultation, but rests on one familiar session and one run per condition. The required-use prompt differs from the optional diagnostic, and additional inference steps confound retrieval-policy effects. No general accuracy, recall, or production-readiness claim is justified. The checker still sees the entire document initially; this is not streaming through 100-word chunks.

Exact prompts, responses, queries, source reads, timing and reports are archived privately at /home/kostadis/data/decision-eval/consistency-agentic-v1/.
