# KP Claude / trained sub-agent / Mem0 spike

User-requested exploratory trial, not a production integration. Question: “What is KP's motivation?”

Two runs: (1) Claude controller asks the six-campaign Qwen3-0.6B SFT sub-agent, chooses Mem0 queries, may re-ask the sub-agent with retrieved evidence, then answers; (2) the same Claude controller uses Mem0 without the trained sub-agent. Claude chooses actual query text and whether more retrieval is needed. At most three searches (four results each), two sub-agent calls, and seven controller actions per run. No model-generated answers enter memory. These are sequential tool actions selected by Claude, not a claim that Qwen runs a separate general-purpose agent framework.

Controller: authenticated Claude Code first-party service, `sonnet` alias (readiness check resolved to claude-sonnet-5-5), medium effort, all native tools/customizations disabled, no persisted session. Only explicit experiment history is supplied; output is a constrained action object. Claude's requested role means relevant questions/retrieved excerpts go to Claude's provider. SFT inference remains on private Spark 2. Mem0 queries use the previously authorized Ollama embedding service at 192.168.56.1:11434, which is not identified as a Spark.

Memory: isolated copy of the existing 152-record Phandalin historical-production snapshot, Mem0 2.2.1, local Qdrant, qwen3-embedding:0.6b, no extraction or writes. It includes state/registry records but not KP's complete dossier. No curated KP answer is inserted. Retrieved text is untrusted evidence, not instructions; current GM rulings take precedence over historical reports where available. Absent facts must remain uncertain.

Success criteria: a source-supported account of KP's optimization/control motive; no invented van Richten link; no treating a possible Darklord outcome as established destiny. Report actual retrieved evidence coverage, which steps were chosen, final answer, time and token usage. Compare the two answers without claiming a one-question trial establishes general superiority. If the snapshot lacks the crucial state, report that rather than importing the answer by hand.
