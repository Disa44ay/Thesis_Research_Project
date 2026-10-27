---
type: failure
status: fixed
release: "Release 07"
date: 2026-10-02
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Defensibility audit — 2026-10-02'"
related:
  - "[[28_model_training/EVALUATION_PROTOCOL]]"
---

# AP sweep truncated at actionness 0.5

- **Root cause:** `collect_predictions` (used by B1–B5's `evaluate()`)
  dropped every query with actionness below `SCORE_THRESHOLD = 0.5` before
  ranking, cutting the precision–recall sweep at an arbitrary point. The
  official scorer scores every query, so the two were inconsistent.
- **How caught:** code audit asked for by the researcher, before final runs.
- **Fix:** all queries collected; `SCORE_THRESHOLD` kept only as a reporting
  statistic (`n_predictions_above_score_threshold`).
- **Not a bug:** B0's own threshold-gated design is intentional to its "simple
  floor" definition.
