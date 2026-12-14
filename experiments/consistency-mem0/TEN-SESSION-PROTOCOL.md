# Ten additional Stage 1 sessions

Status: checker batch launched; results are not yet adjudicated.

Selected chapters: 36, 37, 38, 39, 40, 70, 71, 72, 73, 74. Selection was based on availability of a pre-review summary, prior Stage 0 manifest, and explicit historical context list, not on model outcomes. Chapter 76 is excluded as the pilot. Renamed sessions and sessions lacking reconstructable provenance were skipped.

Each snapshot is the parent of the first commit adding its Stage 1 sources manifest. This is a pre-manifest checkpoint, not proof that every file exactly matches the original checker invocation. All snapshots have valid campaign config and registry and every listed context file. Later Stage 1 adjudications are reserved for scoring.

Four arms use the same snapshot, target and historical context: baseline, TF-IDF retrieval, Mem0 retrieval, all prior ruling records. Current CampaignGenerator checker; Codex subscription backend; gpt-6.1-sol; medium effort. No fallback providers. One run per arm/session. Unlike the pilot's coarse Markdown sections, structured YAML rulings are separated into individual entries to avoid retrieving entire manifests in one hit; this limits direct comparison of retrieval coverage against the pilot.

Queries come from target-summary sections (first 6,000 characters each). Retrieval takes the union of top three results per query. TF-IDF uses word/bigram features; Mem0 stores exact records with infer=False and uses local Qwen embeddings. Only pre-snapshot Stage 0 adjudication fields and existing enhancement adjudication text enter memory. Sources and scopes accompany the records. No Stage 1 findings or decisions enter retrieval.

Scoring must distinguish known true issues, repeated historical false-positive topics, and new/unadjudicated findings. Fewer findings alone is not an improvement. Report per-session and pooled comparisons, missing labels, failures, retrieval coverage and input-size differences. No production or campaign edits are authorized by a model finding.

Runner: run_ten.py. Preparation: prepare_ten.py. Private run directory: /tmp/consistency-ten; selection.json records snapshots, context paths, preflight and target hashes. Each arm saves its exact command, log, report and completion receipt. Full interpretation remains pending until the checks and adjudication finish.
