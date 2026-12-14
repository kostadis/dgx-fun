# Explicit claim-checklist pilot

Two repetitions each for the Hall of Stone and Philemon paragraphs, with target-only extraction followed by evidence checking: eight calls to gpt-6.1-sol medium.

Both known errors were extracted, explicitly checked and flagged in both repetitions. Hall produced 29 and 32 claims plus one quotation check; Philemon produced 21 and 22 claims plus four quotation checks. Every extracted ID received a judgment. Manual inspection found every sentence represented and both critical details explicitly represented, but the lists are redundant and include inferred presuppositions; this is not proof of exhaustive semantic coverage.

Each response produced two issues: the known correction plus an additional concern. Hall additionally questioned the DM reciter attribution; Philemon additionally questioned scrolls/rolls and dawn-rites wording. Those additional concerns remain unadjudicated. The first Philemon response had four inexact citation occurrences; all other exact-quotation checks passed. All request/response hashes and ID accounting passed. No response was regenerated.

This pilot changes prompt, schema and number of calls together. Two known paragraphs, two trials and no corrected controls do not establish broad improvement. The more prescriptive follow-up supplies approved historical rules and tests corrected controls; see ../prescribed-checks/RESULTS.md.

Full artifacts are archived locally at /home/kostadis/data/decision-eval/claim-checklist-v1.
