---
type: dataset-analysis
status: decided
release: "Release 07"
date: 2026-09-23
evidence: SECONDARY
sources:
  - "Project memory areas/n2_notebook.md, 'Ball / MOT dataset components'"
  - "claude/RELEASE_07_STAGING_LOG.md §2 (ball track, follow-up A)"
  - "SoccerTrack v2 paper arXiv:2508.01802 and github.com/AtomScott/SoccerTrack-v2 (read 2026-09-23)"
related:
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[14_decisions/2026-09-23 - MOT Boxes Not Used As Input]]"
  - "[[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]]"
  - "[[03_datasets/datasets/SoccerTrack v2]]"
---

# Ball and MOT components — what they are and why neither is a model input

## Context

N1 found two folders that did not exist at the 2026-08-20 pilot: `mot/`
(21 files) and `ball/` (20 files, one `<match>_<half>_ball.npz` per half).
The question was whether either adds information to the game-state branch.

## MOT

- MOTChallenge-format player bounding boxes in 4K pixel space (frame,
  track_id, x, y, w, h, confidence, class, visibility). The Drive mirror holds
  per-match files covering 4-minute clips, not full matches (Drive inventory,
  2026-10-04).
- The dataset paper positions MOT as a standalone tracking benchmark (the
  SoccerTrack Challenge, MMSports 2025), not an input to action models.
- These are the same detections GSR was computed from, before calibration.
  GSR already gives metric pitch positions, which is what the B0–B5 matrix is
  written against.
- Using MOT beyond GSR would mean per-player crops through a CNN, roughly
  22x N2's cost, for no benefit shown in any anchor paper.
- **Decision:** not used. [[14_decisions/2026-09-23 - MOT Boxes Not Used As Input]].

## Ball

- The public docs describe no per-frame ball file. On inspection (follow-up A,
  2026-09-24) the ball track is **interpolated between annotated events**: in
  all 20 halves the strongest direction change sits 0 to 3 frames after a BAS
  event (peak ratio 2.3 to 3.2).
- That means the ball position near the end of an observation window points
  at the next annotated event — future information leaking into the input.
- **Decision:** excluded from all model inputs.
  [[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]].
- Used only as a diagnostic: the ball-to-nearest-player distance curve in
  follow-up B ([[27_data_pipeline_execution/V12_CLOCK_ALIGNMENT_EVIDENCE]]) and
  test T3 of [[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]].

## Open

A possible later ablation outside the main matrix: the last annotated ball
position before the window end plus time since. Not run.
