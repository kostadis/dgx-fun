# Consistency ruling retrieval pilot

The completed pilot used 21 structured applied rulings from Chapter 76 and 14 human-written Stage 1 retention summaries as queries, with explicit Stage 0 IDs removed. The loader found no compatible structured applied records from other sessions, so this is a single-session test without cross-session distractors.

| Method | Correct ruling first | Correct ruling in top three |
| --- | ---: | ---: |
| TF-IDF word/bigram retrieval | 13/14 | 13/14 |
| Mem0 semantic retrieval | 11/14 | 13/14 |

Loading all 21 same-session rulings supplies all 14 required rulings. This small favorable retrieval test provides no evidence that Mem0 improves on simple retrieval. Queries already contain correct outcomes, so these numbers do not measure detecting inconsistencies, avoiding repeated questions, or preventing summary errors. The full checker comparison remains unperformed.

Mem0 used infer=False, local Qdrant and the explicitly authorized Ollama embedding service. Campaign files were read only. The process exited successfully after writing results, with a Qdrant interpreter-shutdown cleanup warning. Exact inputs and retrieved IDs are preserved in the private archive.
