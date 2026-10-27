---
type: experiment-record
status: supportive-not-proof
release: "Release 07"
date: 2026-10-04
evidence: SECONDARY
sources:
  - "claude/NOTEBOOKS_DATA_EFFICIENCY_AND_GSR_OFFSET_2026-10-04.md §2"
  - "claude/DRIVE_INVENTORY_2026-10-04.md, artifacts/gsr_offset_check/"
related:
  - "[[27_data_pipeline_execution/V12_CLOCK_ALIGNMENT_EVIDENCE]]"
  - "[[28_model_training/N3_PREP]]"
  - "[[30_failures_and_fixes/BUG_GSR_CHECK_SEEK_ANCHOR]]"
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
---

# GSR zero-offset pixel check

## Question

Every B2–B5 variant samples game state at `idx = 5 × j` for visual feature row
j, assuming zero offset between the streams. Before this check the assumption
was composed from two validated facts, never checked on pixels. Ranked the
single highest-leverage open item, because the whole game-state side of RQ1
and RQ2 rests on it.

## Method (`GSR_Zero_Offset_Pixel_Verification.ipynb`, CPU)

Decode real frames at the zero-offset frame and at shifts of ±1, ±2 feature
rows; score each by Laplacian variance inside the raw GSR `bbox_image` boxes
(pixel space, no homography), normalised by an empty-pitch background sample.
Halves: 117093 H1 (control) and 132877 H1 (the unexplained Gate E residual).
12 samples per half. Does not test calibration, detection or identity.

## Run 1 — invalid

0 of 24 samples peaked at shift 0; the mean curve rose monotonically. Cause: the
notebook ignored the ~1.0 s first-frame PTS, so every frame was ~25 frames off
target (2.5x the search window). **Do not cite Run 1.** See
[[30_failures_and_fixes/BUG_GSR_CHECK_SEEK_ANCHOR]].

## Run 2 — after the fix

| Shift | 117093 H1 | 132877 H1 |
|---|---|---|
| −2 | 0.706 | 1.012 |
| −1 | 0.716 | 1.076 |
| **0** | **0.726** | **1.104** |
| +1 | 0.691 | 1.054 |
| +2 | 0.660 | 0.983 |

Both halves peak at shift 0 on the mean. Per sample: 8 of 24 peak exactly at 0
(117093 mode −1 at 5/12, 0 at 4/12; 132877 mode 0 at 4/12); 0 is the most
common value pooled.

## How to state it

"A small pixel check supports zero offset; it does not establish it." N = 24,
a heuristic sharpness proxy confoundable by pitch lines, boards and shadows. A
paired test (shift-0 score vs neighbours per sample) would be the right next
statistic. Not run.

## Side finding

`common_v12.load_manifest()` is broken against gdown 5.2.2
([[30_failures_and_fixes/BUG_GDOWN_JSON_LISTING]]); files were fetched by ID
instead (3.3, 2.7, 3.3, 2.7 GB).

Files: Drive `artifacts/gsr_offset_check/` (Run 1 and Run 2 logs and manifests,
`gsr_offset_check_results.json`, shift-curve PNG, 20 overlay JPGs overwritten in
place by Run 2).
