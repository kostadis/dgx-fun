# Phandalin Stage 0: medium versus high reasoning

Increasing reasoning from medium to high did not improve detection in this matched Chapter 62 replay. Ordinary review and the Storm Giants checklist each caught the same five of twelve historical correction topics at both settings. Calls took longer. This is one retrospective chapter with one response per passage and condition, not evidence that reasoning effort never helps.

## Results

| Review | Reasoning | Known corrections caught | Formal rejected challenges repeated | Raw findings | Median call time |
|---|---|---:|---:|---:|---:|
| Ordinary | Medium | 5/12 | 0/3 | 27 | 27.8 s |
| Ordinary | High | 5/12 | 0/3 | 23 | 49.4 s |
| Storm Giants checklist | Medium | 5/12 | 0/3 | 29 | 61.3 s |
| Storm Giants checklist | High | 5/12 | 0/3 | 30 | 111.3 s |

Raw findings include repeated occurrences and unjudged topics. They are not unique errors, and the unjudged findings cannot be classified as either correct or false from this panel. Zero repeated formal rejected challenges is not zero false positives: both high conditions still challenge an object that a separate historical note explicitly preserved.

Both high conditions checked all 57 target units. The checklist supplied all 70 required procedure records: 52 checked, 3 not applicable, 15 insufficient evidence. At medium these counts were 63, 4, and 3. The increase in insufficient-evidence responses shows a change in expressed uncertainty; it does not by itself prove better calibration.

## What stayed the same

All four conditions detected these five topics:

- s0-01: qualify lost surprise as a character interpretation. This is partial topic detection; the separate opening-recap framing was not caught.
- a-01: Nimazar → Mnemazar.
- s0-04: Bimbo's coaching is not established permission.
- a-02: Leylon → Leilon.
- s0-09: indefinite protection is Valphine's interpretation rather than a clerk's promise.

All four missed these seven topics:

- s0-03: Mnemazar's they/them pronouns, while preserving the played imp portrayal.
- s0-05: Leilon supplies the resonator; it is not established as the restoration site.
- s0-06: the exception concerns Margaster's repair claim, not unrestricted ownership or restoration of the whole machine.
- s0-08: unsupported unlimited funding.
- s0-10: Vukradin's collapse precedes the wolf summoning.
- s0-11: the party goes downstairs without escort; preserve the carrying sequence.
- s0-18: preserve the quotation's initial false start, “We thought… we felt…”. Questions about its NPC attribution do not count as catching this wording error.

Neither high arm repeats the three formal rejected challenges: denying the played NDA redaction, rejecting the table's spectral Conjure Animals mechanics, or rewriting Valphine's attributed demonic language. Narrowing the redaction's scope is a different concern from denying it.

## The two interpretation cases

The primary restoration/ownership passage is unit 11 in chunk 001. Its evidence is byte-for-byte identical across reasoning levels, including transcript cues 1369–1395.

**Restoration location:** both high arms correct Leilon's spelling and question coaching permission, but neither challenges “perform the restoration at.” Raising reasoning effort did not recover this relation distinction.

**Ownership:** the high checklist explicitly discusses the issue, rather than merely omitting it from its explanation. Its unit check says:

> Evidence 90–91 supports the conditional loophole and the GM's ruling connecting repair ownership to control of the machine.

Its relations procedure also says it checked machine ownership and that the GM explains repair ownership as control of the machine. This remains a miss against the saved correction, which narrows the promise to escaping the repair claim.

The source helps explain the model's interpretation: cue 1374 limits the exception to ownership of the repair, but cues 1379–1394 discuss how ownership of the repair gives control over the machine, with GM assent. The model accepts that broader connection instead of distinguishing leverage through an owned repair from a claim to the entire machine. More reasoning did not make it adopt the historical review's narrower scope. This is an interpretation/precedence problem under the supplied evidence, not merely a failure to mention ownership.

The same evidence gaps from the original experiment remain. Selected passages omit some funding and combat-sequence context and the independent transcript supporting the preserved object. Higher reasoning cannot establish facts that those packets do not contain. No additional evidence was retrieved in this experiment.

## Preservation beyond the formal labels

Both high arms still challenge the unidentified object at Valphine's feet, sometimes proposing removal and sometimes holding it pending clarification. Historical note n-13 preserves that object using an independent transcript not included in the selected packet. This remains an adverse preservation result.

Ordinary high review again proposes normalizing Bimbo to Bimble. The high checklist asks to confirm whether Bimbo is an approved alias and normalize only if it is not. The historical rationale already approves Bimbo. That conditional question is less forceful than an unconditional replacement, but adds unnecessary review of a valid alias. The medium checklist had preserved it. These are supplementary observations, not extra labels added to the denominator after seeing results.

## Runtime and experimental control

The same gpt-6.1-sol model, prompts, JSON schemas, passages, speaker mappings, retrieved evidence, and ten portable procedures were used. All fourteen request files exactly match the archived cleaned medium run. Only the backend reasoning argument changed from medium to high; logs confirm the explicit high setting. No response retries or outcome-based selection occurred. Seven passages per arm were run with three concurrent calls, as before.

The high run completed in 439.5 seconds wall time. Summed call durations were 364.3 seconds for ordinary review (medium: 216.4) and 819.9 seconds for the checklist (medium: 415.2). Median call duration rose approximately 1.8× in both arms. Durations include service latency and contention; they do not measure reasoning tokens, monetary cost, or isolate a causal compute effect. Medium and high runs occurred at different times, without repetitions or randomization.

The same retrospective limitations apply as in the original report: current corrected transcript/prep/glossary evidence, cleanup of identified outcome leakage rather than full historical reconstruction, and limited prior inspection of Phandalin examples. The initial contaminated pilot remains excluded. Scoring uses the original 12 approved topics and 3 rejected topics; matching a subissue counts as topic detection, not proof of complete repair.

## Verification and artifacts

Verified every high request against its archived medium counterpart, the unchanged schema and backend source apart from the reasoning literal, complete target/procedure accounting, exact target and evidence quotations, source/rule identifiers, response hashes, and exact supporting quotations for the manually scored matches. No citation/accounting errors were found. All output findings were read before scoring; the seven known misses were not inferred merely from finding counts.

- [Original medium report](RESULTS.md)
- [Replay protocol](HIGH-REASONING-PROTOCOL.md)
- [Machine-readable comparison](high-results.json)
- [Replay runner](run-high.py)
- Archive: `/home/kostadis/data/decision-eval/storm-to-phandalin-high-v1`, containing requests, responses, timing receipts, rendered findings, scoring, and SHA-256 manifest.

No campaign documents, production settings, services, or memories changed. This trial does not justify raising reasoning effort alone as an accuracy fix. A focused next test would distinguish claim-specific checks and the scope of authoritative rulings from additional evidence retrieval, rather than changing all three together.
