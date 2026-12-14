# Mem0 precedence and coverage experiment

Four fresh conditions on the ten frozen explicit-ruling sessions: control, precedence only, coverage only, both. See [PROTOCOL.md](PROTOCOL.md).

Completed results: [RESULTS.md](RESULTS.md) and [results.json](results.json). Precedence alone retained 11/15 correction detections and reduced repeated rejected topics from 25 to 20; both changes reduced them to 10 but detected 9/15 corrections.

`run.py` reads and verifies all existing session-scoped Mem0 entries, prepares paired prompts, and executes one full-document model call per condition. The two fixed-retrieval arms reuse the saved semantic selection IDs (90 entries across the ten sessions). Coverage arms enumerate all 537 entries and require a complete per-rule disposition. No new embedding or index rebuild is needed. Model calls use the already authorized Codex backend, gpt-6.1-sol medium. The current embedding endpoint configuration remains 192.168.56.1:11434.

This is a factorial test of fixed Mem0 selection versus exhaustive coverage, not an adaptive-loop benchmark. Coverage combines additional evidence with an accounting requirement. Precedence changes the trust policy, including explicit scope/approval/temporal safeguards. The test does not separate the components inside those two interventions.

`score.py` consumes the frozen panel from the previous experiment only after reports exist. It matches each report against 15 approved corrections and 64 rejected topics, validates exact report quotations, and saves the complete four-arm matrix. Manual reviews are stored separately as `score-reviewed.json`. Labels are incomplete; unmatched findings remain unadjudicated, and detection is not necessarily a correct remedy.

`verify.py` checks all 40 receipts, paired user payloads, unchanged targets and rule text, Mem0 read-back equality, coverage partitions, exact target quotes for reported rule violations, unchanged scoring labels, and reviewed scoring quotations. A complete partition is evidence of accounting, not proof of correct reasoning. `status.py` displays saved progress.

Working artifacts: `/tmp/consistency-precedence-v1`. Final evidence archive: `/home/kostadis/data/decision-eval/consistency-precedence-v1`. No campaign documents, production prompts, services, or stored rule text are changed. Rulings missing from the previous memory index remain missing, to keep the experiment controlled.

The scripts use the original local experiment paths, including `/tmp/consistency-explicit-v1`; restore that prior archive to its expected path before reproducing input verification. `run.py` additionally requires the existing Mem0 environment and local Qdrant collections, while generation/scoring uses the existing `experiments/consistency-agentic/model_step.py` backend. An existing completion receipt skips a run; do not overwrite archived evidence to conduct new trials.
