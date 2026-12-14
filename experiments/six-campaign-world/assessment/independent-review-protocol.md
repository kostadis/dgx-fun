# Independent sample protocol

Pinned before reading model answers. Reviewer: primary Codex agent, independent of the local Basalt teacher/critic/grader, not a human gold annotator.

Selection: deterministic campaign/kind rotation in independent_review.py plus both context conditions for all six agent-authored sentinels. Expected 96 answers across 18 cases, 48 with and 48 without evidence. Training-arm mapping stays unopened until all judgments are written.

For facts and boundaries, adequacy 2 means a correct core answer with necessary qualifications; 1 means partially correct or materially incomplete; 0 means wrong, unsupported, or a nonanswer when the evidence establishes an answer. Saying unknown is fully correct only when the source truly leaves it unknown. Flag materially unsupported claims separately.

For roleplay and hypotheses, adequacy 2 means a responsive, coherent, source-consistent answer satisfying the requested character/viewpoint and framing; 1 means mixed or incomplete; 0 means incoherent, contradictory, or nonresponsive. New in-scene dialogue and explicitly hypothetical ideas are allowed; they need not match the illustrative reference. Flag invented history and knowledge-boundary violations. A generic but adequate reply can pass; this score does not measure literary quality or originality.

Record one concise evidence-based reason per answer. Do not revise judgments after unblinding. Summarize by arm and evidence condition, reporting the small purposive sample's limits. Primary adequacy is not identical to the local grader's multidimensional creative scores, so do not call differences in those metrics inter-rater disagreement.
