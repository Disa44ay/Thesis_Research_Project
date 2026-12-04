---
type: index
status: active
release: "Release 07"
updated: 2026-10-14
related:
  - "[[START_HERE]]"
  - "[[26_implementation_architecture/FOUR_NOTEBOOK_PIPELINE_DECISION]]"
  - "[[28_model_training/MODEL_TRAINING_INDEX]]"
---

# Data Pipeline Execution — Index (Release 07)

Release 06 stopped before N1 ran. This folder records what happened from the
first real N1 run (2026-09-22) to the cleaned 9-match dataset that N3 trained
on (2026-09-30). Read the notes in this order.

## 1. The first track (v1.0 data, `common.py` 0.3.3 → 0.4.0)

1. [[27_data_pipeline_execution/N1_ACQUIRE_VALIDATE_V10_RUN]] — N1 on the
   original release: 8 usable matches, 16 halves, 8,917 windows.
2. [[27_data_pipeline_execution/N2_VISUAL_FEATURES_V10_RUN]] — N2 on A100:
   16 halves of 5 FPS ResNet-18 features.
3. [[27_data_pipeline_execution/BALL_AND_MOT_COMPONENTS]] — two new dataset
   folders found; MOT not used, ball later excluded.

## 2. The dataset changed underneath the project

4. [[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]] — the
   public release was revised twice (v1.1, v1.2) after N2 finished.
5. [[27_data_pipeline_execution/V12_RELEASE_LOCK]] — the response: a pinned,
   hashed, write-once release lock and verified downloads.

## 3. Re-validating on the v1.2 track (`common_v12.py` 0.5.0 → 0.5.1)

6. [[27_data_pipeline_execution/V12_CLOCK_ALIGNMENT_EVIDENCE]] — which clock
   the events are on; follow-ups A, B, C, E.
7. [[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]] — 16 of 16 halves
   reusable by row index; no GPU rerun.
8. [[27_data_pipeline_execution/OFF_PITCH_ROSTER_SPEED_CHECKS]] — Parts J to N.
9. [[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]] — the pre-registered
   test of 132831 and 132877, its result and its rule flaw.
10. [[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]] — new GPU work
    for the one released match.
11. [[27_data_pipeline_execution/D9_PREPROCESSING_RUN]] — the cleaning step
    (N1b/N1c), 9,972 → 9,928 windows, 43 figures.
12. [[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]] — every window and
    event count the project has used, with the stage it belongs to.

## Decisions taken in this stage

- [[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]]
- [[14_decisions/2026-09-22 - N2 Visual Feature Spec Locked]]
- [[14_decisions/2026-09-23 - MOT Boxes Not Used As Input]]
- [[14_decisions/2026-09-24 - D1 Separate v1.2 Track]]
- [[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]]
- [[14_decisions/2026-09-24 - D3 Reuse N2 Features By Row Index]]
- [[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]]
- [[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]]
- [[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]
- [[14_decisions/2026-09-24 - D9 Clean Data Before N3]]
- [[14_decisions/2026-09-29 - Held Matches Option B]]

## Failures found in this stage

See [[30_failures_and_fixes/FAILURES_INDEX]], items marked "pipeline".

## Evidence labels used in this folder

VERIFIED = read from a primary run file (Drive JSON, executed notebook
output). SECONDARY = recorded in a Project document or memory note from
pasted run output; the primary file was not re-opened for this release.
See [[START_HERE]].
