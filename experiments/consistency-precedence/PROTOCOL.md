# Mem0 ruling precedence and coverage experiment

User requested the follow-up on December 2, 2026. Experimental only; no production, campaign, service, or index mutations.

Use the same ten frozen documents and unchanged 537 explicit entries from the completed explicit-ruling experiment. Chapter 71 stays excluded. Four fresh runs per document:

1. control: original checker trust policy + saved fixed Mem0 selections;
2. precedence: scoped approved GM ruling precedence + identical selections;
3. coverage: original trust policy + complete session-scoped Mem0 enumeration and per-rule accounting;
4. both: changed precedence + complete enumeration and accounting.

This is a 2×2 test on fixed Mem0, not a rerun of the adaptive search loop. It isolates precedence and the coverage workflow without varying model-chosen queries. Coverage intentionally includes additional rules and a checklist; it is not a claim that semantic retrieval has improved. All four arms use the same JSON output format and one gpt-6.1-sol medium call, with no fallback. Actual output length and inference time can differ. No adaptive-loop comparison will be presented as a matched control.

Mem0 get_all reads the existing per-session collection with filters user_id=replay; verify returned IDs/text against every frozen explicit entry. Control and precedence use the prior saved Mem0 selection IDs; coverage and both use all entries. Preserve all original target/context input exactly. Do not use later historical labels to construct any checker prompt.

Replace only the trust-tiering system section for precedence arms. Approved GM rulings and explicit played adjudications outrank conflicting registry/prep within their actual temporal/entity/topic scope. Proposed, deferred, administrative, or ambiguous records cannot override canon. Preserve quoted speech and distinguish character claims from objective facts. Unresolved conflicts remain unresolved; do not rewrite entire registry identities from a local utterance.

Coverage arms must partition every provided record ID into compliant, violated, not_applicable or uncertain; every violated record must cite an exact target substring. This checks accounting and quotation integrity, not proof that the model reasoned correctly. Real violations must appear in the report; unrelated errors must still be sought throughout the document. No hidden labels, targeted Eldeth prompt, or rule normalization changes.

Reuse the frozen historical panel (15 approved corrections, 64 rejected topics) only after generation. Model-assisted matching with exact report evidence, followed by manual review. Report all 40 outcomes, missing labels, unmatched findings, per-arm detection and repeated rejected-topic matches. Label counts are not distinct finding counts; detection is not necessarily correct remedy. One run per condition is exploratory, not a statistical result. Chapter 74 and Nomi are known development examples.
