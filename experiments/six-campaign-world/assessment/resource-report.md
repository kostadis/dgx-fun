## Time, memory and token cost

| Arm | Training time | Peak training GPU allocation | Evaluation generation time | Capped answers / 222 |
|---|---:|---:|---:|---:|
| baseline | — | — | 3.77 min | 32 |
| cpt | 35.94 min | 17.99 GiB | 3.37 min | 15 |
| sft | 11.00 min | 11.90 GiB | 4.50 min | 2 |
| cpt-sft | 10.91 min | 11.90 GiB | 4.36 min | 0 |

CPT+SFT time in the table is its **additional SFT stage**. Its end-to-end recipe also requires the 35.94-minute CPT stage, which was shared in this experiment rather than computed twice. The three training stages total 57.85 minutes. Training timing includes checkpoint writes inside those stages; initial loading/tokenization and data preparation are excluded. Evaluation times sum per-answer generation time, not all orchestration overhead.

CPT processed 7,069,155 real tokens including repeated labels (7,394,816 padded positions; 7,054,712 next-token loss targets). Each supervised arm processed 921,039 input tokens over three epochs, with loss on 255,024 answer tokens including EOS. Across all model evaluations: 174,168 input tokens and 51,466 output tokens.

| Local API preparation/assessment | Recorded requests | Input tokens | Output tokens |
|---|---:|---:|---:|
| generation | 260 | 757,679 | 437,298 |
| source_critique | 121 | 333,468 | 67,894 |
| grading | 114 | 185,992 | 96,420 |
| Total | 495 | 1,277,139 | 601,612 |

These local API calls total **1,878,751 tokens**, including retained retries and superseded preparation attempts, with duplicate archived responses counted once. No paid per-token API was used for them. This excludes primary Codex-agent tokens, electricity/hardware cost, and any failed request without a saved response; it is not a total dollar-cost estimate. [Detailed accounting](assessment/local-api-usage.json).

Integrity checks found all 888 expected unique outputs, zero inference errors, finite training losses, correct model-parent lineage, and unchanged frozen-input/base hashes. Both training containers exited 0 without OOM and have restart disabled. Clef remained healthy. Checkpoint hashes and final host receipts are under `results/provenance/`. The review HTML was checked for all 111 cases/888 outputs and valid JavaScript syntax; no browser-rendering claim is made.
