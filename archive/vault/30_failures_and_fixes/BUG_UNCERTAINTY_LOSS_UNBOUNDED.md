---
type: failure
status: fixed
release: "Release 07"
date: 2026-10-02
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Uncertainty-weighted loss unbounded below'"
related:
  - "[[14_decisions/2026-10-01 - Early Stopping On Raw Validation Loss]]"
  - "[[14_decisions/2026-10-01 - Matching Costs And Uncertainty Loss Weighting]]"
---

# Uncertainty-weighted loss is unbounded below

- **Symptom:** B1 fold 0 (pre-fix notebook) showed weighted train/val loss going
  negative and still falling at epoch 7 (−0.1009 / −0.0932).
- **Root cause:** Kendall-style weighting `0.5·exp(−s)·L + 0.5·s` per task has
  per-task optimum `0.5·(1 + log L)`, which goes to −∞ as L → 0. A falling or
  negative composite loss says nothing about real learning.
- **Fix:** track raw (unweighted) train/val loss next to the weighted one,
  print both plus `log_vars` each epoch, and use **raw val loss** for early
  stopping and checkpoint selection (`best_val_raw_loss`). Weighted loss still
  drives backprop.
- **Impact:** the old B1 run was stopped and rerun from the fixed notebook; the
  key/mode tags prevent a stale result from being reused.
