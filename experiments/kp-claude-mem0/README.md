# KP Claude / sub-agent / Mem0 experiment

Completed two one-question trials. [Results](RESULTS.md), [protocol](PROTOCOL.md), [loop answer](loop/answer.md), [memory-only answer](memory_only/answer.md), [metrics](summary.json), [verification](verification.json).

Claude chose tool calls through a bounded action protocol. The historical memory copy was not expanded or updated with model output. Both runs declined to infer KP’s motivation from the retrieved excerpts; the trained sub-agent added an unsupported claim that Claude rejected. This is an exploratory spike, not a production integration.
