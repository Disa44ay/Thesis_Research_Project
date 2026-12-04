---
type: finding
status: resolved-by-new-track
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/V12_TRACK_README.md (2026-09-24)"
  - "claude/RELEASE_07_STAGING_LOG.md §1-2"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §4"
related:
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[27_data_pipeline_execution/V12_RELEASE_LOCK]]"
  - "[[14_decisions/2026-09-24 - D1 Separate v1.2 Track]]"
  - "[[20_system_architecture/CANONICAL_DATASET_REVISION_POLICY]]"
---

# Dataset release drift: v1.0 → v1.1 → v1.2

## Context

N1 and N2 ran against whatever the Drive folder served on 2026-09-22/23. The
v1.0 `common.py` did not pin a commit, so the exact revision it consumed is
**Unknown**. After N2 finished, it became clear the public SoccerTrack v2
release had been revised twice upstream (v1.1 and v1.2).

## What changed upstream

- Frame counts and BAS event positions changed.
- For two matches, calibration and synchronisation changed outright:
  132831 got regenerated calibration files (fisheye RMS 1,260.95 px before,
  18.07 px after; release notes say no pitch position was edited); 132877 got
  re-synchronised positions, ball arrays and events and a regenerated
  `bbox_image`.
- Example used to size the change: 117093 H1 lost 25 frames before the video
  start in v1.1, while its BAS events moved only 40 ms in v1.2.

## Why a patch was not enough

The **meaning** of an index changed. v1.0: GSR frame 0 = `matchTimeStart`,
BAS local time = `position_ms − matchTimeStart`, and video frame j sits at
`first_pts + j/25`. v1.2: annotation frame k = video frame k, and BAS counts
from the first decoded frame of each half. N2 features are reused by array
index, so a silent index shift would misalign features and windows with no
error raised anywhere.

## Response

1. A separate, explicitly versioned track (`common_v12.py`, Drive root
   `Thesis_Project_v12`) — [[14_decisions/2026-09-24 - D1 Separate v1.2 Track]].
2. A pinned, hashed, write-once release lock with verified downloads —
   [[27_data_pipeline_execution/V12_RELEASE_LOCK]].
3. N1 rerun on the v1.2 clock — [[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]].
4. N2 not rerun for the 8 normal matches, after checking that the video files
   are byte-identical — [[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]].

## What this taught

A dataset that is "fixed" by a folder URL is not fixed. The general lesson is
written up without thesis numbers in the Reusable Research OS vault
(`14_implementation_validation/DATASET_RELEASE_PINNING_PRINCIPLE`).
