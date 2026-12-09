# Granite Docling V2 experiment protocol

The December 9, 2026 pilot ran on the NVIDIA GB10 in Spark 1. It used a 24-page mix of scans and digital PDFs, with direct PyMuPDF `get_text()` as the baseline. Both models received the same RGB PNG pages rendered at 144 DPI.

1. Load each checkpoint locally in BF16. Use the default `<doclang>` prompt, greedy decoding, and a 16,384-token cap. Preserve special tokens during decode.
2. Process the 500M one page at a time and let its density router select the fine route. Run a three-page 2B serial smoke test before the full batch run. Use left padding and batches of six for 2B. The batch order uses lengths observed in the 500M run to reduce padding, which gives this pilot information a production pipeline would need to estimate.
3. Check for EOS, parse the DocLang XML, and export JSON and Markdown. Spot-check selected output against the source image. Compare relationships and exact text as well as reading order.
4. Sum warm rendering, preprocessing, decode, validation, and export times. Divide the completed page count by total minutes. Measure peak PyTorch CUDA allocation separately from post-batch available host memory.

The runtime used Torch 2.14.0+cu132, Transformers 5.24.1, docling-core 2.110.0, and doclang 0.11.0. Follow the model cards for the appropriate processor setup and density routing. [500M model card](https://huggingface.co/ibm-granite/granite-docling-v2-500m#quick-start) · [2B model card](https://huggingface.co/ibm-granite/granite-docling-v2-2b#quick-start)

[Aggregate measurements](measurements.json) support the [pilot results](../../granite-docling-v2-spark-results.md). The sample documents and page-level outputs stay in the local experiment workspace.
