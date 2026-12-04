---
type: failure
status: fixed-before-run
release: "Release 07"
date: 2026-10-03
evidence: SECONDARY
sources:
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md"
related:
  - "[[28_model_training/N4_AGGREGATION]]"
---

# `match_id` type mismatch in the N4 fold-diagnostic cell

Match ids appear as strings in some tables and integers in others. The
diagnostic cell would have failed to join them. Caught during QA review before
the cell ran; no crash, no wrong output. The resulting file stores held-out
match ids as strings (`fold_diagnostic_n4.json`).
