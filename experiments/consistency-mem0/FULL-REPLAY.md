# Stage 1 consistency checker comparison

## Result

In one retrospective Chapter 76 replay, Mem0-assisted checking retained the known genuine transcription issue while producing fewer findings than the baseline. Simple retrieval and supplying all available ruling sections omitted that issue. This is a single run per condition, not evidence of a reliable performance difference.

| Condition | Total findings | Known transcription issue found | Repeated historical false-positive topics | Other findings requiring adjudication |
| --- | ---: | --- | ---: | ---: |
| Historical context only | 10 | Yes | 3 | 6 |
| TF-IDF retrieved rulings | 4 | No | 1 | 3 |
| Mem0 retrieved rulings | 5 | Yes | 2 | 2 |
| All prior ruling sections | 3 | No | 2 | 1 |

The historical true issue is the campsite quotation's `fire rain` and `bedroads`, corrected to `fire ring` and `bedrolls`. Finding it does not automatically validate every proposed remedy: a transcript correction must preserve the pipeline's quote and cue-scope rules.

The baseline repeats historically rejected findings about Fancy Scabbard 2000, the farewell gift grouping, and Sigrun's affiliation. TF-IDF repeats the Khalessa trading-association finding. Mem0 and all-rulings repeat both Khalessa and the amulet holder/wearer finding. These classifications use the later Stage 1 adjudication only after the reports were generated. Other findings remain unadjudicated; they are not counted as errors or credited as discoveries. Consequently, this table is not overall precision or recall.

## Reconstruction and controls

The source is campaign Git commit `a265cb7d3`, before Stage 1 review. The target SHA-256 is `76960d9651a5f61cff9b387459a81eea1dc42821199d887cda6ba5e6f782719a`, matching the original Stage 1 manifest. Campaign config, docs, prep and session artifacts were extracted together into an isolated temporary snapshot. All conditions used the original command's 13 context documents, including the reviewed Stage 0 source, and the current CampaignGenerator checker with `codex-cli`, `gpt-6.1-sol`, medium reasoning. This compares current checker executions on historical inputs, not bit-for-bit reproduction of the old checker.

Memory contained seven sections from the pre-Stage-1 Stage 0 and enhancement adjudication documents. The summary was split into seven heading-based queries, each capped at 6,000 characters. Each retrieval arm selected the union of its top three sections per query: TF-IDF supplied four sections, Mem0 five, and all-rulings seven. The differing amounts of context are part of this system comparison; retrieval quality and context volume are not separately isolated.

Mem0 used exact-text storage (`infer=False`), Qwen embeddings through the explicitly approved private Ollama endpoint, and local Qdrant. Automatic memory extraction/consolidation was not tested. No Stage 1 reports, retention summaries or decisions were indexed or used as queries. No campaign document was edited.

## Interpretation and limits

Memory appears useful for reducing repeated review work in this example. Mem0 offered the best observed balance of fewer findings and retaining the one known genuine issue, but it still raised two historically rejected topics. There were no repeated runs, and all-rulings' failure to flag the issue illustrates why fewer findings alone is not success. The broader Stage 0 checker, summary generation, and prevention of error reintroduction were not tested. This completes a full Stage 1 checker comparison, not a full multi-session Stage 0/1 validation.

Private archive: `/home/kostadis/data/decision-eval/consistency-full-replay-v1/`. It contains each report, command and log, retrieved sections and query traces, and hashes of the frozen inputs. Reproduction entry point: `full_replay.py`; the baseline uses the recorded historical command with the archived campaign root and isolated output path.
