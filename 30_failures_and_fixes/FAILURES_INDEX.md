---
type: index
status: active
release: "Release 07"
updated: 2026-10-14
related:
  - "[[START_HERE]]"
  - "[[22_feasibility/ERROR_LOG]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
---

# Failures and Fixes — Index (Release 07)

Failed approaches are kept as knowledge. Each note gives symptom, root cause,
how it was caught, the fix, and what it did or did not change in a result.
Most were caught by reading real output against its own stated expectation, not
by a crash. The earlier feasibility-stage errors are in
[[22_feasibility/ERROR_LOG]].

## Pipeline (N1, N2, v1.2 track, preprocessing)

| Note | One line | Affected a reported result? |
|---|---|---|
| [[30_failures_and_fixes/BUG_N1_COMMON_PY_FIXES]] | four `common.py` bugs during the first N1 build | no |
| [[30_failures_and_fixes/BUG_EARLY_CHECKS_FALSE_ALARMS]] | corner-origin bound and a ball test that could not fail | no |
| [[30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE]] | pre-registered rule also failed an accepted control | yes — led to a post hoc correction, disclosed |
| [[30_failures_and_fixes/BUG_N2_V12_MISSING_PROBES_AND_LOCK]] | three gaps on the first 132877 N2 run | no |
| [[30_failures_and_fixes/BUG_FIG_CLASS_CENSUS_SHAPE]] | figure crash, fixed at runtime then at source | no |
| [[30_failures_and_fixes/BUG_BAS_CENSUS_DUPLICATE]] | one exact-duplicate event overcounted | no (caught before training) |
| [[30_failures_and_fixes/BUG_GDOWN_JSON_LISTING]] | `load_manifest()` broken by a gdown update | no |

## Training and evaluation (N3_Train, N4)

| Note | One line | Affected a reported result? |
|---|---|---|
| [[30_failures_and_fixes/BUG_TIME_TARGET_FIELD]] | wrong time field clamped targets to 0/1 | yes — first B0 numbers discarded, all retrained |
| [[30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS]] | NaN at absent slots crashed B2/B3 | no (crashed, retrained) |
| [[30_failures_and_fixes/BUG_AP_SCORE_THRESHOLD]] | AP sweep truncated at score 0.5 | fixed before final numbers |
| [[30_failures_and_fixes/BUG_QUERY_BUDGET_TRAIN_ONLY]] | possible silent recall ceiling | guarded by assert |
| [[30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED]] | weighted loss went negative | stopping criterion changed |
| [[30_failures_and_fixes/BUG_FOLD_PAIRING_BY_POSITION]] | folds paired by list index | fixed before final tests |
| [[30_failures_and_fixes/BUG_PER_CLASS_KEY_MISMATCH]] | int vs string keys, hit in N3 and N4 | fixed before final tables |
| [[30_failures_and_fixes/BUG_N4_MATCH_ID_TYPE]] | type mismatch caught in review | no |

## Checks and records

| Note | One line | Affected a reported result? |
|---|---|---|
| [[30_failures_and_fixes/BUG_GSR_CHECK_SEEK_ANCHOR]] | pixel check ignored the 1 s PTS start | Run 1 invalidated |
| [[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]] | stale status lines and a wrong parameter count carried across documents | corrected in documents |

## B2–B5 retrain, 2026-11-01 (Release 09)

| Note | One line | Affected a reported result? |
|---|---|---|
| [[30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE]] | state/relation inputs had no normalization at all, causing fusion scale-dominance | yes — fixed, outcome under diagnosis |
| [[30_failures_and_fixes/BUG_COLAB_DRIVE_FUSE_WRITE_VERIFICATION]] | one fold's files silently lost on Drive sync mid-run | no (caught, fold re-run before completion) |

## Pattern

Three times a run "succeeded" while being wrong: B0 with the wrong time field,
GSR check Run 1, and the T4b rule. The defence that worked each time was
comparing output with what the code itself said to expect. Generalised in the
Reusable Research OS vault
(`14_implementation_validation/CLEAN_RUN_IS_NOT_CORRECT_RUN`).
