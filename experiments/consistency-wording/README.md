# Wording-check instruction replay

Experimental replay of all 101 passages from the ten-document sectional comparison, using the exact detailed wording instruction from the Hall of Stone diagnostic. See [protocol](PROTOCOL.md) and [completed results](RESULTS.md).

The user explicitly authorized all 111 GPT-6.1-sol Codex backend calls (101 checks and ten reconciliation calls). No fresh Mem0 search, external scoring calls, campaign edits, or production changes.

- `run.py`: freeze paired requests and execute resumably using saved responses.
- `verify.py`: validate unchanged inputs, call receipts, reconciliation and manual historical-label scoring.
- Working artifacts: `/tmp/consistency-wording-v1`.

Run both scripts using `/tmp/clef-mem0-venv/bin/python`. The experiment reuses helper functions from `experiments/consistency-sectional/run.py` and the existing `experiments/consistency-agentic/model_step.py`. All historical matching is manually reviewed. Unlabelled findings remain unadjudicated.
