# Prescribed historical checks: two-case pilot

Both original errors were flagged and both corrected controls passed: **4/4 expected outcomes**. Each case had one call. GPT-6.1-sol medium, original source packets, no new retrieval or campaign edits.

| Case | Required historical check | Original | Corrected |
|---|---|---|---|
| Keeper Prophecy | Preserve descriptive hall of stone and direct-source article | Violation | Pass |
| Philemon | Catalogue specialty is sentient artifacts | Violation | Pass |

The runner assigned the required rule explicitly. The model could not choose another detail to check or omit the rule. The corrected copies changed only “the Hall of Stone” to “a hall of stone” and “catalogued sentient beings” to “catalogued sentient artifacts.” Exact target and evidence quotations and all request/response hashes passed verification. No unrelated findings were requested or returned.

This deliberately supplies the historical answer as an approved rule. It demonstrates known-rule enforcement, **not independent error discovery, broad coverage, or general reliability**. It does not test automatic rule extraction, rule retrieval, or correct scope selection; those were supplied by the runner. Restricting the output to one rule removes unrelated findings by design, so it is not evidence of lower general false-positive rates.

The practical direction is to turn historical adjudications into explicit scoped checks with provenance, applicability and supersession rules. Required checks should be assigned outside the free-form review and tracked to completion. Broader pattern-based checks inferred from those decisions should remain distinguishable from approved exact campaign rules. Novel-error discovery remains a separate task. No production implementation was made.

The preceding claim-checklist pilot is reported in ../claim-checklist/RESULTS.md. Full artifacts are archived locally at /home/kostadis/data/decision-eval/prescribed-checks-v1.
