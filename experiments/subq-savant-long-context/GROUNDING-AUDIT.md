# Savant grounding audit pilot

We audited 24 substantive lines from the identity, motivations, and early history sections of the published Iymrith dossier, alongside four known controls. Savant received all 91 published Storm Giants summaries as separate evidence, using snapshot `2306d310602a3742d7ea7d9febcb473f7742b99b`. The private Storm Giants world state stayed local. [Published dossier](https://github.com/kostadis/campaigns-public/blob/2306d310602a3742d7ea7d9febcb473f7742b99b/stormgiants/npcs/iymrith.md)

The line-level pass took **247.19 seconds** and checked all 28 inputs. It assigned the expected label to all four controls. On the 24 dossier lines, it reported 21 supported and three mixed. These counts are model verdicts. A review of Chapter 69 found at least two false passes.

| Dossier line | Savant's verdict | Chapter 69 check |
| --- | --- | --- |
| 35 | Supported | The party surfaced in the throne room. Iymrith was already there. |
| 37 | Supported | Thistle identified the Cult connection. Orsik named Adimond and explained the disguise. Savant's own explanation recognized the difference, but the verdict accepted the line. |

Savant correctly flagged the unsupported human-male disguise detail in line 19 and distinguished Thistle's theory about recruiting Hekaton from an established event in line 24. [Chapter 69](https://github.com/kostadis/campaigns-public/blob/2306d310602a3742d7ea7d9febcb473f7742b99b/stormgiants/summaries/069-session-confronting-adimond-and-a-lot-of-exposition.md)

The follow-up split the two false passes into five single claims and supplied only Chapter 69. Savant classified **all five correctly in 2.45 seconds**, including both wrong attributions. Both the granularity and the context changed in that follow-up, so it shows the recovery is possible in those conditions. It does not isolate which change caused it.

A practical audit should split factual prose into claims, check each claim against its cited scene or chapter, and flag a line if any clause fails. Treat unverified claims as review items and preserve attributed theories and unresolved events. Use a wider corpus if the cited source is incomplete or a later chapter may supersede it.

[Line-level audit](measurements.json) · [Focused claim check](measurements.json)
