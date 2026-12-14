# Hall of stone: focused diagnostic results

Completed December 1, 2026. Twelve calls to gpt-6.1-sol, medium reasoning. Two repetitions per condition; no retries or campaign edits. Mem0 retrieval was frozen from the preceding experiment; Clef was not used.

The strongest signal is the review instruction: isolating the paragraph did not fix the miss, while explicitly checking wording did in both evidence settings.

| Condition | Hall wording correction proposed |
|---|---:|
| Original eight-unit packet, original instructions | 0/2 |
| Only the paragraph, original mixed evidence and instructions | 0/2 |
| Only the paragraph and prophecy source, original instructions | 1/2 |
| Only the paragraph, mixed evidence, detailed wording instructions | 2/2 |
| Only the paragraph and prophecy source, detailed wording instructions | 2/2 |
| Corrected paragraph, prophecy source, detailed instructions | 0/2 unnecessary objections |

## What the outputs show

The direct prophecy says **“a hall of stone.”** Two summaries say **“a Hall of Stone.”** The target says **“the Hall of Stone.”** These combine a capitalization difference with a change from an unspecified place to an apparently specific named destination.

Both repetitions of the original packet called the prophecy a match “in substance.” Both paragraph-only repetitions with mixed evidence also accepted it. In one of those, the model quoted the entire target—including the problematic wording—and still marked it supported. This is consistent with accepting broad semantic agreement rather than requiring detailed wording fidelity; it is not proof of an internal attention mechanism.

Removing other sources did not reliably solve the problem: one original-instruction trial caught it and one missed it even with a user payload of only 207 words. Mixed evidence is therefore not a necessary condition for failure.

Adding the same generic wording-comparison instruction produced corrections in all four uncorrected trials. The two mixed-evidence outputs explicitly distinguished the summaries' conflicting capitalization from their shared indefinite article. They proposed restoring the direct prophecy wording while leaving final authority with the GM.

The corrected controls produced no issues. One marked the paragraph unresolved because the minimal source did not independently establish the Alaundo/DM attribution; the other marked it supported while noting the same limitation. Neither objected to the corrected hall wording.

## Instruction tested

> Before assigning a paragraph status, compare each individual claim and each quoted phrase with the supplied evidence. Check whether articles, capitalization, names, modifiers, attribution or certainty change the meaning. Distinguish harmless typography from unsupported specificity or proper-name status. When sources disagree, report the uncertainty rather than silently treating them as equivalent. Do not assume a difference requires a correction; preserve supported wording.

This instruction does not supply the desired replacement or name the hall. It does explicitly cue the relevant classes of difference, making this a targeted diagnostic rather than an independent generalization test. It also changes several instructions together; this experiment does not isolate which clause matters most.

## Limits and practical implication

Two repetitions per condition are too few to establish a reliable success rate. The source-only comparison changes context volume and source conflict together. The corrected control was tested only with the single prophecy source. We did not test the detailed instruction on the full eight-unit packet, the whole document, or a fresh corpus.

The evidence supports testing a separate wording-fidelity check alongside factual consistency. Simply shortening passages was insufficient here. A broader test must measure both recovered corrections and unnecessary wording objections; these results alone do not justify deploying the instruction universally.

All twelve requests and responses are retained in requests/ and responses/. Receipt hashes, paragraph accounting, cited source IDs, and exact target/evidence quotations passed validation. Every issue was manually inspected; all concern this hall wording. Results are summarized in results.json. The original historical response remains separate from the two new baseline trials.
