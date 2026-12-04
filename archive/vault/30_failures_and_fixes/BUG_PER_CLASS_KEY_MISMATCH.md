---
type: failure
status: fixed
release: "Release 07"
date: "2026-10-03 (N3, then N4)"
evidence: SECONDARY
sources:
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md, 'What holds up'"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §6"
related:
  - "[[28_model_training/N4_AGGREGATION]]"
  - "[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]]"
---

# Per-class tables keyed inconsistently (hit twice)

- **Root cause:** a dict keyed by class index in one place and class name in
  another (`INDEX_TO_CLASS` keys vs values), plus a JSON round-trip turning an
  integer tolerance key into a string.
- **Occurrences:** first in the training notebook (N3), then independently in
  the aggregation notebook (N4).
- **Fix:** consistent keying in both; per-class tables regenerated.
- **Lesson:** after any JSON round-trip, assume dict keys are strings.
