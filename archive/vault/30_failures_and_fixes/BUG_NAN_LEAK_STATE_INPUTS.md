---
type: failure
status: fixed
release: "Release 07"
date: 2026-10-03
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'B1 complete + B2/B3 NaN crash fixed'"
related:
  - "[[28_model_training/N3_PREP]]"
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
---

# NaN at absent-player slots crashed B2 and B3

- **Symptom:** B2 and B3 crashed on all 5 folds at epoch 0 with scipy's
  "matrix contains invalid numeric entries" inside Hungarian matching.
- **Root cause:** `positions_m` / `velocity` store NaN (not 0) where a player
  is absent. The zeroing convention had only been applied to B4's relation
  vector. Masking by multiplication does not help: NaN × 0 = NaN. NaN reached
  `time_pred` and the cost matrix. B1 never reads these arrays, so it was
  unaffected; B5 would have hit the same bug.
- **Fix:** `np.nan_to_num` (nan/±inf → 0) on positions and velocity inside
  `BAAWindowDataset.__getitem__`, before any model code. Plus a check in
  `compute_loss` that names the non-finite tensor.
- **Impact:** none on results — crashes were isolated per fold (10 crash
  stubs, zero epochs lost) and all folds retrained.
- **Confirmed:** B2 then ran 5/5 folds with no crash, and B3 (both inputs)
  likewise.
