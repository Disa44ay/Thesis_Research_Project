---
type: validation-record
status: supported-not-proven
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/V12_TRACK_README.md, follow-up sections (2026-09-24)"
  - "claude/RELEASE_07_STAGING_LOG.md §2 (follow-ups B, C, E)"
related:
  - "[[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]]"
  - "[[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]]"
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
  - "[[14_decisions/2026-08-20 - Timestamp Based RGB GSR Alignment Rule]]"
---

# v1.2 clock: which timeline the events and game state are on

## Problem

In the 14 halves whose video stream starts at 1.000 s, v1.2 places each BAS
event about 25 frames later on the old GSR timeline than v1.0 did (net shift
880 to 1,000 ms in the census). Either v1.0 labels were ~1 s early or v1.2
labels were ~1 s late. 10 of those 14 halves belong to the 8 usable matches.

## Checks run (all CPU, real data, 2026-09-24)

| Check | Question | Result | Reading |
|---|---|---|---|
| Follow-up A | Ball direction change vs annotated events | Peak 0–3 frames after the event in all 20 halves (ratio 2.3–3.2); ~1 at ±25 | Ball and BAS share one clock in v1.2. Says nothing about video or players (ball is interpolated from events). |
| Follow-up B | Nearest-player distance to ball at the event frame, lags −60..+60 | Same curve in halves that dropped ≥20 frames and ≤5: floor 1.25 m from −5 to +10 frames; 2.50 m at −25 (the v1.0 placement) | v1.2 events line up with game state within about ±5 frames; v1.0 placement does not. Grid is 1.05 × 0.68 m, so resolution is ~3 frames. |
| Follow-up C | Video motion vs game-state motion | Peak r 0.047–0.074, best lags scattered | **Inconclusive.** |
| Follow-up E | Pixel change inside GSR `bbox_image` boxes vs lag | 117093 H1 (25 dropped) and 118575 H2 (1 dropped), 2 segments each: best lag −1, +2, −1, −1; lag 0 within 1 % of peak in all four; old numbering (+25) scores about half | GSR index = video index in these two halves, to within ~±2 frames. |

## Assumptions not verified

- GSR index = video index everywhere (direct evidence in 2 halves; release
  notes for the rest).
- Ball anchors independent of player positions (lag-0 distance 1.05–1.4 m, not
  ~0, which argues against copying, but does not prove it).
- Follow-up E says nothing about BAS against video; follow-up B covers BAS
  against GSR.

## Decision taken

Use the v1.2 clock — [[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]].

## Later evidence

The GSR zero-offset pixel check of 2026-10-04 added a supportive, non-proof
result on two halves:
[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]].

## Two early checks that were wrong

The first checks notebook used a corner-origin coordinate bound (data is
centre-origin, ±52.5 × ±34 m), producing 20 false WARNs, and a ±5-frame ball
timing test that could not have failed on synthetic data. Both were replaced.
See [[30_failures_and_fixes/BUG_EARLY_CHECKS_FALSE_ALARMS]].
