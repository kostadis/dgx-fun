# High-reasoning matched replay

User authorized rerunning both arms at high reasoning on 2026-12-02. Compare against the archived clean medium run; retain the same model (gpt-6.1-sol), exact request bytes, schema, target units, evidence, procedure instructions, and 12 approved / 3 rejected historical labels. Seven passage requests per arm, one response per request, three concurrent calls. The sole intended generation change is reasoning_effort medium → high. No new retrieval, memories, or campaign edits.

Score topic detection with the previous rule: a matching subissue counts, without implying complete repair. Retain the separate preservation audit of the unidentified object and Bimbo alias. Report raw findings, coverage/citation defects, per-call runtime, and failures. Inspect ownership and restoration location specifically, without adding hints to the requests. Do not equate all unlabelled findings with false positives. One sample per cell cannot establish a reliable causal effect or generalization to other chapters; the historical evidence cleanup limitations of the original report still apply. Wall time includes service latency and contention, and is not a reasoning-token measure.

Run: `python experiments/storm-to-phandalin/run-high.py`.
Audit: `/tmp/clef-mem0-venv/bin/python experiments/storm-to-phandalin/verify.py /tmp/storm-to-phandalin-high-v1`.
Frozen source: `/home/kostadis/data/decision-eval/storm-to-phandalin-clean-v1`.
Output: `/tmp/storm-to-phandalin-high-v1`, archived after scoring under `/home/kostadis/data/decision-eval/storm-to-phandalin-high-v1`.
