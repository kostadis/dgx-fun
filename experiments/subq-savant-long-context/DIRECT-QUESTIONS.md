# What was Iymrith’s goal?

Iymrith wanted to create a fey–dragon hybrid, prove its lethality to her investors by demonstrating Laela, and win recognition as a creator. She described the ambition herself in Chapter 084 and presented the hybrid as a perfect assassin in Chapter 087. Sandesyl connects the giant-world destabilization to getting access to a castle for the experiments in Chapter 070. Thistle’s reconstruction of the Oracle, royal deaths and abduction is a character theory in Chapter 081. Chapter 091 adds the important correction that Iymrith had misidentified Laela as the dragon that burned a caravan.

| Path | Evidence supplied | Input tokens | Time to first visible answer | Total or lookup time |
| --- | --- | ---: | ---: | ---: |
| Savant, full Storm Giants | 91 published summaries | 471,239 | 37.38 s | 64.36 s |
| Savant, chapters selected by local search | 5 published summaries | 35,421 | 34.22 s | 60.99 s |
| Codex, local source lookup | Search and targeted reads on the same published snapshot | — | — | 21.21 s to check the central sources |

Both Savant calls got the central answer right. The full run misread Thistle's theory by saying Serissa was promised the throne. Chapter 081 says the promise was made to her two sisters. The targeted run separates the theory from confirmed events, though it unnecessarily adds unrelated factions and incorrectly groups investors with the dragons that went after the hoard.

This is one uncached API call per scope. The targeted call excludes the time spent choosing its chapters. The local lookup time excludes writing the final answer and does not include comparable Codex token usage. Claude was outside this trial. See the [full receipt](measurements.json) and [targeted receipt](measurements.json).
