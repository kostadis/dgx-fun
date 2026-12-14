# Production prompt, one-paragraph target

The reconstructed production prompt, using full pre-review production context and medium reasoning, caught both historical topics that the excerpt-based experiment missed: Leilon is the component source rather than the repair site, and escaping Margaster's repair claim does not remove the machine's separate magical lock or establish the town's freedom.

This demonstrates that a paragraph-sized target can expose these issues. It does not isolate whether the improvement comes from full evidence, different instructions, authority rules, output format, or response variation: those differ from the experimental baseline. Mem0 was not used in either replay.

## What was run

Recovered the saved production invocation and assembled its system prompt and context using the production prompt loader and registry renderer. Retrieved all 13 context files plus the unchanged config from Git revision `03fa1e01e753f40f5ad365c2e2d86305561db8e8`, the parent of the commit containing Chapter 62 review and grounding updates. Used the historical invocation's context order and the check_consistency single-document prompt format.

The reconstructed system plus context is **471,399 characters**, exactly matching the historical production telemetry. All seven prep-file lengths also match the historical manifest. This is strong reconstruction evidence, not proof of byte identity: the historical rendered request itself was not recovered or hashed. Using pre-review Git versions avoids the explicit later corrections in current grounding files.

The only intended change from reconstructed production is replacing the full recap with the original records-room paragraph: **542 characters, 94 whitespace-delimited words**. Full context remains about **74,025 words**. Thus this tests a small review target, not a small total input. Model: `gpt-6.1-sol`; reasoning: `medium`, matching production. One call, no retries, no structured-output schema or added hints. No transcript was supplied, matching the original generation step; production subsequently adjudicated its findings against the transcript.

## Returned findings

Six findings were returned:

1. Bimbo's coaching violates the supplied contract restrictions; instruction/advice counts as labour.
2. Leilon spelling **and** repair location: retrieve the resonator there, then fit it to the machine in Neverwinter.
3. Contract discovery and understanding are unverified completed events because the supplied state/prep predates them.
4. An unlisted component is not necessarily an uncontracted component; the contract defines acquisition more broadly.
5. Eligibility of the fitter depends on never signing a House instrument, including the visitor waiver.
6. The loophole defeats Margaster's repair claim, while Thalivar's Beacon must separately defeat Aletra's lock; avoid implying unrestricted restoration or a town's freedom.

Findings 1, 2 and 6 match the historical correction topics s0-04, a-02/s0-05 and s0-06. Specifically, finding 6 catches the broader restoration/freedom overclaim; it does not separately propose deleting the exact words “or the machine.” As in the earlier scoring, topic detection is not complete repair coverage.

The response's location finding says:

> The Model 1486 remains in Neverwinter’s machine house; Leilon contains the needed component. No machine relocation occurred.

Its restoration finding says:

> The repair mechanics require two steps: the unsigned repair defeats Margaster’s claim and frees Bimble; Thalivar’s Beacon separately defeats Aletra’s lock.

These resemble the original production findings 5–7. The broad ownership explanation in the transcript was not the entire basis of production's finding: full canon and repair mechanics supplied additional constraints.

## What this does not establish

The response is not safe to apply wholesale. Finding 3 challenges the completion of events established in the played transcript; stale prep cannot settle whether this session's discovery occurred. That is exactly why production has a separate transcript adjudication step. Finding 1 also requires preserving the distinction between the party proposing coaching and permission actually being granted. Findings 4 and 5 are additional unadjudicated concerns, not counted as proven errors or automatic fixes.

The earlier “production caught it” statement refers to the production workflow: initial context-based findings followed by transcript review and GM-approved corrections. The experimental runs combined selected evidence and transcript precedence in a different prompt. They were not a faithful production baseline, so their misses do not demonstrate that local review or Mem0 underperforms production.

The useful result is narrower: **a small target can work with production instructions and full context at medium reasoning**. Testing prompt versus evidence separately would be needed to identify which change recovered these findings. One response is not a reliability estimate.

## Artifacts and verification

- [Replay implementation](production-paragraph.py)
- [Raw response](production-paragraph-response.md)
- Archive: `/home/kostadis/data/decision-eval/phandalin-production-paragraph-v1`

Verified historical source bytes and hashes, production prompt assembly, exact target extraction from the frozen pre-review paragraph, historical context-size match, explicit model/reasoning log, request/response hashes, and six finding delimiters. No campaign files or production settings were changed.
