# Granite Docling V2 pilot on Spark 1

Keep direct PyMuPDF extraction for clean text-layer PDFs. Granite Docling V2 is viable on Spark 1 as a second pass when a page needs OCR or structured extraction. Both checkpoints produced structured output on every pilot page. The visual spot check found uneven fidelity, so the pilot supports retaining the original page image for review before reuse.

| Mode | Completed model outputs | Warm pages/min | Peak PyTorch allocation |
| --- | ---: | ---: | ---: |
| 500M BF16, serial with density routing | 24/24 | 4.84 | 1.51 GiB |
| 2B BF16, batches of six | 24/24 | 3.56 | 9.22 GiB |

Both checkpoints reached end of sequence and produced well-formed DocLang with Markdown and JSON exports for every page. In the spot checks, the 2B recovered some text and table structure that the 500M missed. The 500M also produced stronger structure in some cases. A single score would obscure those differences. The spot check did not measure a corpus-wide error rate or human correction time.

The 500M rate covers 22 pages. Two timings overlapped another pilot worker. The 2B rate covers 24 pages in four batches. Each rate includes separately timed PDF rendering and excludes checkpoint load and warmup. Comparison across these rates reflects the tested execution modes. The original Spark 1 chat container stayed up.

[Experiment protocol and aggregate measurements](experiments/granite-docling-v2/README.md)
