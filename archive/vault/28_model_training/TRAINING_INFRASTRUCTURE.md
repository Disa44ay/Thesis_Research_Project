---
type: architecture
status: as-used
release: "Release 07"
date: "2026-10-01 to 2026-10-03"
evidence: SECONDARY
sources:
  - "Project memory overview.md: N3_Train fixes, robustness section, bug sections (2026-10-01 to 10-03)"
  - "claude/DRIVE_INVENTORY_2026-10-04.md, artifacts/n3_train/"
related:
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
  - "[[14_decisions/2026-10-01 - Early Stopping On Raw Validation Loss]]"
  - "[[14_decisions/2026-10-01 - Matching Costs And Uncertainty Loss Weighting]]"
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
---

# N3_Train infrastructure

`N3_Train.ipynb`, 56 cells at its last recorded version, GPU. Results on Drive
at `Thesis_Project_v12/artifacts/n3_train/`.

## Training loop

- Loss: actionness + class (class-weighted, 10x cap) + time, combined with
  learned homoscedastic uncertainty weights (Kendall, Gal & Cipolla 2018;
  `model.log_vars`, 3 scalars).
- The weighted loss drives backprop only. Early stopping and checkpoint
  selection use the **raw** (unweighted) validation loss, because the weighted
  objective is unbounded below
  ([[30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED]]).
- Time target: the pre-computed `normalized_time` field. A hard check asserts
  > 95 % of 2,000 sampled event times fall in [0, 1]; the real run gave
  100.00 % of 4,952 events ([[30_failures_and_fixes/BUG_TIME_TARGET_FIELD]]).
- Inputs sanitised at the dataset: `np.nan_to_num` on positions and velocity
  ([[30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS]]).
- A `NumericalInstabilityError` names the tensor and epoch/batch if any loss
  term goes non-finite.

## Robustness and provenance (added 2026-10-02)

- `print()` tee to a flushed, fsync'd Drive log.
- Per-fold resume: a fold whose result JSON exists is skipped.
- Per-fold crash isolation: one fold's failure goes to `errors.jsonl` with the
  traceback; the run continues. Partial history and checkpoint go to
  `crashes/`.
- Every result carries `target_time_key` / mode tags; a stored result with a
  different tag is treated as stale and retrained automatically. This retired
  the pre-fix B0 results with no manual cleanup.
- Run manifest: torch / CUDA / GPU / Python versions, `common_v12.py` hash
  plus a copied snapshot, class-weight and fold-file hashes.
- Paired comparisons match folds by explicit fold id, not list position
  ([[30_failures_and_fixes/BUG_FOLD_PAIRING_BY_POSITION]]).
- Figures saved to Drive: mAP by variant, paired contrasts, per-class AP
  heatmap, per-fold training curves.

Known limit: the notebook cannot back up its own `.ipynb`; Colab autosave of a
Drive-opened notebook covers it.

## How it held up

All 10 crash events (B2 × 5, B3 × 5 from the NaN leak) were isolated per fold
with zero epochs lost. Drive holds 30 result JSONs (B0–B5 × 5 folds), 25
checkpoints (no B0), 9 superseded crash stubs, one aborted empty run folder
(`runs/20261003_142330/`) and one completed run (`runs/20261003_142823/`).

## Hardware for the main training run

Colab GPU on the borrowed account that owns the `n3_train/` folder. The exact
GPU type for the B0–B5 runs is **not recorded** in the sources read for this
release.
