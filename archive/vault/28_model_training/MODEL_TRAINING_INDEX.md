---
type: index
status: active
release: "Release 07"
updated: 2026-10-14
related:
  - "[[START_HERE]]"
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]"
---

# Model Training — Index (Release 07)

From the first timing pilot (2026-09-25) to all six variants trained on five
folds and aggregated (2026-10-03). The Release 06 plan called the training
stage "N3 Game-State Features" and "N4 Fusion & Baselines"; in practice the
stage was split into three N3 notebooks plus an N4 aggregation notebook:

| Notebook | Runs on | Purpose | Note |
|---|---|---|---|
| (pilot cell) | A100-80GB, borrowed | timing only | [[28_model_training/N3_TIMING_PILOT]] |
| `N3_PreFlight.ipynb` | CPU | census, class weights, fold assignment, cost | [[28_model_training/N3_PREFLIGHT]] |
| `N3_Prep.ipynb` | CPU | derived game state, relation features, fold ids | [[28_model_training/N3_PREP]] |
| `N3_Train.ipynb` | GPU | train and evaluate B0–B5, 5 folds | [[28_model_training/B0_B5_ARCHITECTURE]], [[28_model_training/TRAINING_INFRASTRUCTURE]] |
| N4 aggregation | CPU | official scorer, pairwise tests, per-class, fold diagnostic, figures | [[28_model_training/N4_AGGREGATION]] |

Evaluation is described in [[28_model_training/EVALUATION_PROTOCOL]].

## Decisions taken in this stage

- [[14_decisions/2026-09-30 - All Six Variants Required]]
- [[14_decisions/2026-09-30 - Five Fold Grouped Cross Validation]]
- [[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]]
- [[14_decisions/2026-10-01 - One Config Driven Model Class]]
- [[14_decisions/2026-10-01 - Keep Model Capacity Small]]
- [[14_decisions/2026-10-01 - Early Stopping On Raw Validation Loss]]
- [[14_decisions/2026-10-01 - Build Order Follows RQ Dependency]]
- [[14_decisions/2026-10-01 - Thesis Scope Cuts]]
- [[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]]
- [[14_decisions/2026-10-01 - Matching Costs And Uncertainty Loss Weighting]]
- [[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]]

## Bugs found while training

Eight training-side defects were caught from real output, each fixed before
the affected result was trusted. See [[30_failures_and_fixes/FAILURES_INDEX]].
