# Additional consistency replay candidates

A broader read-only inventory of ~/out-of-the-abyss found 30 additional sessions with a summary and Stage 0 manifest in the Git checkpoint preceding their first Stage 1 manifest. These are candidates, not fully validated replay fixtures.

Beyond the running ten-session sample, candidate chapters are 10–32, 34, 35, 41, 43, 46, 54 and 55. Exact chapter list: 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 41, 43, 46, 54, 55.

Chapters 34 and 35 are strong next candidates: their Stage 1 manifests explicitly preserve applied corrections, false positives, rejected findings, adjudication notes and prior-stage rulings. Chapters 21–30 also preserve applied corrections and false positives. Older chapters 10–20 contain saved verdicts and corrections, with different schemas that require normalization.

Chapters 41, 43 and 46 have Stage 1 manifests that fail YAML parsing. Do not treat those as absent evidence or silently repair campaign files; recover their review decisions from original artifacts and history. Chapters 54 and 55 use older context/prep conventions and require manual reconstruction of the context list.

All candidates still require context and registry preflight, confirmation that the target matches the intended review checkpoint, and separation of later decisions from model inputs. Selection should span different chapters and error types rather than select for a favorable Mem0 outcome. The existing ten-session batch remains the current experiment; this inventory does not launch additional model runs.

Following file renames through Git recovered seven further candidates: chapters 42, 44, 45, 47, 48, 49 and 77. Their old directories had different dates (chapter 77 even used 2016 instead of 2026). This brings the additional candidate count to 37. Their historical paths and first-review commits are recorded in /tmp/consistency-extra-candidates.json. Chapter 77 is especially useful as a more recent candidate; none of these seven has completed context and label validation yet.
