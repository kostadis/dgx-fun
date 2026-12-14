# Explicit Eldeth warning rule diagnostic

The same frozen Chapter 74 summary and campaign context were sent to gpt-6.1-sol with medium effort. The prompt supplied this rule directly: “Keep Eldeth’s earlier warning broad. Flag any passage claiming she specifically predicted fungal corruption.” It requested a whole-document audit of that rule only, separate exact quotes for every violation, and compliant examples. No Mem0 retrieval was used in this diagnostic.

Result: both historical violating passages were found, at lines 161 and 201 of the frozen summary. All finding quotes and all three compliant examples matched the target exactly. The proposed replacements broaden the prior warning to dangers in the Underdark. The model correctly left present fungal corruption and nonspecific prior warnings unflagged.

This shows that the model can recognize both occurrences when the rule is explicit and attention is focused. It does not isolate retrieval from reasoning: both evidence clarity and task scope changed from the broad adaptive check. It supports testing atomic, scoped before-and-after rulings with an explicit per-rule coverage pass, rather than concluding that Mem0 alone caused the earlier miss. This was a retrospective targeted diagnostic of a known error, not new blind accuracy evidence.

No campaign files were changed. Private request, response, protocol and exact-match verification: /home/kostadis/data/decision-eval/consistency-rule-diagnostic-v1/.
