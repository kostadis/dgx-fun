# Mem0 two-pass review: recovered corrections, more repeat challenges

December 2, 2026. Ten frozen campaign documents; thirty checker calls plus ten scoring calls. No campaign or production changes.

Separating discrepancy discovery from ruling review recovered both corrections that motivated this test: the source of the Dawnbringer fear effect and the runner's pale cough material. The filter preserved both. However, the workflow left more previously rejected challenges than the fresh one-pass comparison, and still missed six known corrections. It is not a clear replacement for the combined checker.

| Output | Known corrections detected / 15 | Repeated rejected topics / 64 | Report findings |
|---|---:|---:|---:|
| Fresh combined one-pass comparison | 6 | 12 | 26 |
| Independent discovery, before filtering | 9 | 28 | 51 |
| Discovery followed by ruling review | **9** | **21** | **42** |

The ruling-review pass removed nine candidate findings, reducing rejected-topic matches from 28 to 21 (25%), while preserving all nine known corrections discovered in pass one. Its decisions were 38 keep, nine suppress and four uncertain. Uncertain candidates remain visible and count in the results; they are not approved corrections.

Against the fresh one-pass comparison, the two-pass workflow found three more known corrections in total but repeated nine more rejected topics. More findings are not automatically better: the historical panel is incomplete, and findings outside it remain unadjudicated.

## How the test worked

We retained the same ten frozen documents, source context, 537 explicit memory entries and model backend (`gpt-6.1-sol`, medium) as the precedence experiment. All stored entries were read through actual Mem0 `get_all` calls and checked against the frozen text. No embedding calls, new rulings or index rebuilds were needed.

1. **Fresh combined comparison:** rerun each previous combined precedence-plus-coverage request unchanged. This supplies all session memories and requires per-rule accounting in one call.
2. **Discovery:** run the precedence-aware checker on the full document and original supporting context, without appended Mem0 entries or the per-rule checklist. The original context can itself contain rulings; this is not a ruling-free input.
3. **Ruling review:** supply every stored session entry, the original context and all discovery candidates. For each candidate, choose keep, suppress or uncertain. Suppression requires exact supporting evidence. Missing memory is not itself grounds for suppression. The filter cannot introduce or rewrite findings; the retained report is an exact subset of first-pass candidates.

This tests a workflow with two model calls against one. It does not hold compute or prompt length equal, and it does not isolate the effect of decomposition from additional inference. It also cannot find an error in pass two that pass one never proposed.

## The two motivating corrections

**Chapter 70 — fear effect:** discovery flagged the incorrect attribution of fear to Dawnbringer itself, and the filter retained it. The fresh combined checker missed it. The report suggested attributing fear to Thorin's strike; it did not establish Menacing Attack explicitly. This counts as detecting the problem, not reproducing the complete approved remedy.

**Chapter 74 — pale material:** discovery correctly distinguished pale material coughed up by the runner from contaminated shaft air. The filter retained it. The fresh combined checker missed it.

But discovery missed **Eldeth's overly specific prior warnings** in Chapter 74, which the fresh combined checker found. A filter cannot recover an absent candidate. Thus the cough improvement came alongside a different miss in the same document.

Relative to the fresh comparison, the final two-pass report added door-condition and fear-source detections in Chapter 70, the gambler's-bone garble in Chapter 72, and the cough correction in Chapter 74; it lost the broad-warning detection in Chapter 74. Net: three more detections.

## What the filter did and did not solve

Successful suppressions included:

- **Nomi, Chapter 39:** rejected the proposed Naomi rename and role rewrite using the explicit Nomi and aide-de-camp rulings; kept all three quotation corrections.
- **Daz's investigation, Chapter 38:** removed the proposed reversal of his corpse-and-trail discovery credit.
- **Owlbears, Chapter 70:** removed the corpse challenge because the memory established two owlbears, one dead.
- **Whisper Chain, Chapter 74:** retained the played two-questions-across-the-campaign terms rather than the prep's per-operation allowance.
- **Chapter 76:** removed the Fancy Scabbard rename and Khalessa affiliation challenge while preserving the campsite garble correction.

Six suppressed findings account for seven rejected-topic labels because the Nomi finding matches two labels. The other three suppressions—Edvaldo's reveal timing, Rhiele pronouns and the retained “traitor” quotation—are outside this historical panel and are not automatically certified correct by these results.

The remaining problems include incomplete or insufficiently scoped memories. Chapter 72 has only two stored entries; all eleven discovery candidates survived, including five historically rejected-topic matches. In Chapter 74, the filter retained the generic “Vanguard veteran” challenge because it interpreted the troop-name ruling as requiring the expanded name there too. Our historical adjudication specifically allowed that shorthand. Suppression needs the exact applicable decision, not just a related topic.

The filter also retained three historically rejected concerns as uncertain: the Chapter 36 pun, Chapter 37 casualty, and Chapter 70 ring. They remain review work, rather than being counted as successful removals. The fourth uncertainty concerns Chapter 74's deferred movement count, outside the panel.

## Remaining missed corrections

All six misses happened at discovery, not through filtering:

- Chapter 38: Senni's civilian/non-mining leadership; editorial DM-to-GM terminology.
- Chapter 70: “hall of stone” capitalization; qualification of Vecna authorship.
- Chapter 72: Philemon's specialty in sentient artifacts.
- Chapter 74: keeping Eldeth's prior warnings broad.

No known correction detected in discovery was lost in the filter. This localizes failure for this trial; it does not prove a future filter will never remove a valid correction.

## Per-session results

Each cell is **known corrections detected / repeated rejected-topic matches**.

| Chapter | Fresh combined | Discovery | Filtered |
|---|---:|---:|---:|
| 36 | 0 / 0 | 0 / 3 | 0 / 3 |
| 37 | 0 / 1 | 0 / 3 | 0 / 3 |
| 38 | 0 / 2 | 0 / 3 | 0 / 2 |
| 39 | 3 / 0 | 3 / 2 | 3 / 0 |
| 40 | 0 / 2 | 0 / 4 | 0 / 4 |
| 70 | 0 / 2 | 2 / 3 | 2 / 2 |
| 72 | 1 / 4 | 2 / 5 | 2 / 5 |
| 73 | 0 / 0 | 0 / 0 | 0 / 0 |
| 74 | 1 / 1 | 1 / 3 | 1 / 2 |
| 76 | 1 / 0 | 1 / 2 | 1 / 0 |

## Interpretation and limitations

Separating the jobs made the review auditable: we can see which errors were never proposed and which candidates the memories removed. It recovered the two motivating errors, but did not achieve the hoped-for combination of high detection and few repeated challenges.

The previous combined run scored **9/15 corrections and 10 rejected-topic matches**; this fresh run of the exact same requests scored **6/15 and 12**. That variation cautions against treating one run as a stable capability estimate. The two-pass result also has 9/15 detections, but a different set of misses and more rejected challenges than either combined run.

The next priority is to audit memory ingestion and supersession against the actual approved decisions, then repeat matched trials. Merely adding another filtering call does not supply missing decisions or reliably interpret narrow exceptions. Neither that audit nor additional trials were performed here.

These are ten previously studied development documents, not held-out validation. Chapter 71 remains excluded for snapshot provenance. Labels measure detection of known issues, not remedy correctness, overall precision or prose quality. For example, the Chapter 74 discovery report contains repetitive Rhiele identity evidence. No automatic edits or deployment followed this experiment.

## Verification and artifacts

All thirty checker outputs and ten scoring matrices were reviewed. The frozen historical answer key was introduced only after generation. Its 237 arm/label matches have exact report evidence. Manual review corrected two matcher decisions: the Chapter 70 priest-role match and the narrower scope of Chapter 37's cube-count label.

`verify.py` checks frozen input hashes, all Mem0 entries, exact fresh-comparison requests, discovery inputs, call receipts, coverage accounting, exact evidence quotations, complete candidate decisions, deterministic retained reports, and reviewed scoring. It also verifies that filtering cannot add a detection absent from discovery.

One validator bug interrupted execution: a quote from original context was rejected when the same decision also cited memory IDs. The prompt allowed both sources. Validation was corrected, original responses were preserved, and the remaining sessions resumed without regenerating any completed model response. The original failure log is archived.

- [Protocol](PROTOCOL.md)
- [Machine-readable results](results.json)
- [Runner and reproduction notes](README.md)
- Private evidence archive: `/home/kostadis/data/decision-eval/consistency-two-pass-v1`
