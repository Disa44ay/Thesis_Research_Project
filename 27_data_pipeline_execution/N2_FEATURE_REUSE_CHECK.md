---
type: validation-record
status: passed
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/V12_TRACK_README.md, 'Checks Part III result' (real run 2026-09-24)"
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md §E"
related:
  - "[[14_decisions/2026-09-24 - D3 Reuse N2 Features By Row Index]]"
  - "[[27_data_pipeline_execution/N2_VISUAL_FEATURES_V10_RUN]]"
  - "[[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]]"
---

# N2 feature reuse check (Checks Part III)

## Question

Can the v1.0 N2 features (16 halves) be paired with v1.2 windows without a new
GPU run?

## Evidence

- The 30 `.mp4` files have identical size and hash at the `v1.0` tag and at
  the pinned commit (Hub check).
- Every v1.0 array has `ceil(decoded frames / 5)` rows, which equals
  `ceil(v1.2 video frames / 5)` from the v1.2 notes for all 16 halves.
- Part III on the copied features (`Thesis_Project_v12/imports/v1_0/visual_features/`):
  **16 of 16 PASS** — shape equals expected rows, values finite, timestamps
  uniform at 0.2 s, every v1.2 window covered (e.g. 117092 H1: 532 of 532),
  all windows on the sampling grid. Verdict `REUSABLE_INDEX_BASED`.

## Indexing rule (binding for all downstream code)

Feature row j = decoded video frame 5j = v1.2 frame index 5j. Use time
0.2 × j. **Do not use the stored timestamps** in the 10 halves that start at
1.000 s (117092 H2, 117093 H1, 118576 H1/H2, 118577 H2, 118578 H1,
128057 H1/H2, 128058 H1/H2): they carry the old PTS clock.

An earlier note said "annotation frame 5j + 1"; the 5j-vs-5j+1 question was
closed on 2026-09-30 in favour of 5j (re-confirmed for 132877, index-grid
deviation 4.5e-13 s).

## Limits

Part III shows frame counts and grid agree; the Hub file comparison is what
shows the video content is the same. Part IV (v1.0 arrays and windows vs v1.2)
was skipped because those files were not copied.

## Consequence

No GPU rerun for the 8 normal matches. New extraction only for the released
match 132877.
