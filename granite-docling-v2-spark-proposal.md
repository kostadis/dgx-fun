# Proposal to evaluate Granite Docling V2 on DGX Spark

Compare direct PDF text extraction with Granite Docling V2 500M and 2B on Spark 1. Use a mix of digital documents and scans. Look for gains on pages where reading order, table structure, or OCR quality makes the text layer difficult to use.

Granite Docling V2 converts page images to DocLang with element types, reading order, bounding boxes, and table cells. IBM's throughput measurements use an H100 and a different execution mode. Measure processing time and memory on Spark with the local workload. [Technical report](https://arxiv.org/abs/2611.37727)

Render the inputs once at 144 DPI for both models. Compare output validity and use a visual spot check for exact values, table relationships, and reading order. Use the findings to decide whether to add an offline second pass for difficult PDFs. [Pilot results](granite-docling-v2-spark-results.md)
