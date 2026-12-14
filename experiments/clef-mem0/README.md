# Clef decision memory experiment

Retrospective comparison on the previously examined 306-card holdout (five sessions), using only the 812 development cards from earlier sessions as memory. This is not a fresh blind test. No holdout decisions enter memory.

Three arms: current card alone; top three TF-IDF word/bigram matches; top three Mem0 semantic matches. Both retrieval arms present exact historical card text plus its recorded verdict using the same wrapper. Mem0 uses infer=False, a local Qdrant collection and the existing local Qwen embedding endpoint. No LLM extraction or memory consolidation is tested. All arms use stock Clef and the same approval question. Open questions always remain individual cards.

Primary reporting: exceptions and coverage at the existing 80% and 90% thresholds, plus exceptions at matched baseline coverage (descriptive ranking comparison, not a newly selected deployment threshold). Hyperparameters are fixed before execution. Persist requests, retrieved IDs and responses outside the repository; report aggregate results here. The historical labels do not contain revised replacement text, so memories must not invent it. Session dates establish transcript chronology, not verified timestamps of when reviews were performed; cross-session repeated phrases are legitimate retrieval targets but retrospective provenance remains a limitation.
