---
type: reference
status: active
release: "Release 07"
updated: 2026-10-14
evidence: SECONDARY
sources:
  - "Project memory areas/n1_notebook.md, areas/v12_track.md"
  - "claude/RELEASE_07_STAGING_LOG.md §2"
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md"
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md"
related:
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[28_model_training/N3_PREFLIGHT]]"
  - "[[03_datasets/DATASET_DOCUMENTATION]]"
---

# Dataset counts ledger — which number belongs to which stage

Several window and event counts appear across the project. They are all real;
they belong to different stages. **The trained-on dataset is the last row.**

## Windows (30 s observation, 5 s anticipation, 5 s stride, 10 classes)

| Stage | Matches / halves | Windows | Usable | Source |
|---|---|---|---|---|
| Release 05 pilot, 117093 only | 1 / 2 | 1,092 | — | [[22_feasibility/BAA_BENCHMARK_CONSTRUCTION]] |
| N1 v1.0 (2026-09-22) | 8 / 16 | 8,917 | 8,897 | [[27_data_pipeline_execution/N1_ACQUIRE_VALIDATE_V10_RUN]] |
| N1 v1.2, all 10 matches (2026-09-24) | 10 / 20 | 11,050 | 8,891 usable_core in 8 normal matches | V12_TRACK_README |
| N1 v1.2, 8 normal matches | 8 / 16 | — | 8,890 (1065, 1091, 1149, 1152, 1146, 1117, 1090, 1080) | staging log §2 |
| After 132877 released (2026-09-29) | 9 / 18 | — | 9,972 (+1,082 from 132877) | N1c-v2 refresh_holds |
| **After D9 cleaning — trained on** | **9 / 18** | — | **9,928** | [[27_data_pipeline_execution/D9_PREPROCESSING_RUN]] |

132831 (1,076 windows) stays EXCLUDE: 0 usable.

## Events (10 BAA classes, exact duplicates removed)

| Set | Total | HEADER | Note |
|---|---|---|---|
| 8 usable matches, v1.2 | 16,545 | 23 | DRIVE 6,415 (not 6,416 — see [[30_failures_and_fixes/BUG_BAS_CENSUS_DUPLICATE]]) |
| 9 matches, v1.2 | 18,806 | 27 | HEADER present in all 9 matches (min 1) |

GOAL (36 in the 8-match set) and FREE KICK (128) are outside the 10 classes.

## Window targets on the trained-on set (9,928 windows)

| Class | Targets |
|---|---|
| PASS | 8,097 |
| DRIVE | 7,208 |
| HIGH PASS | 998 |
| OUT | 673 |
| CROSS | 365 |
| THROW IN | 325 |
| BALL PLAYER BLOCK | 313 |
| PLAYER SUCCESSFUL TACKLE | 278 |
| SHOT | 230 |
| HEADER | 27 |

Cross-checked against `preprocess_summary.json` `class_targets_after`, class by
class, in the pre-flight notebook.

## Per-match usable windows after D9

117092 1,052 · 117093 1,091 · 118575 1,143 · 118576 1,152 · 118577 1,133 ·
118578 1,117 · 128057 1,090 · 128058 1,080 · 132877 1,070 (= 9,928).
Derived from the 8,890 per-match list, +1,082 for 132877, minus the D9 drops.

## Stale figures still found in older notes

Parts J–N percentages and the 8,890 / 16,545 figures were computed on the
8-match set and were not recomputed for 9 matches. Cite them as 8-match
figures only.
