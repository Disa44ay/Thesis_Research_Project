---
type: experiment-record
status: supportive-not-proof
release: "Release 07"
date: 2026-10-04
evidence: SECONDARY
sources:
  - "claude/NOTEBOOKS_DATA_EFFICIENCY_AND_GSR_OFFSET_2026-10-04.md §2"
  - "claude/DRIVE_INVENTORY_2026-10-04.md, artifacts/gsr_offset_check/"
  - "Drive RESEARCH_TRACKER (Google Sheet, file id 1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0), sheet Open_Items, read 2026-10-28"
  - "Drive artifacts/n3_train/gsr_box_spatial_audit_r30/checkpoint.json (file id 1fWppvx0nwxRXY5fHb4vm117RQsSLTrVX), gsr_box_yolo_audit_18half/checkpoint.json (file id 1n1l-dmLWnOysAQkO6jCsg4e11ePwXZk1) and 132877_H1_yolo_check.json (file id 1q1UJOE0YEWzXVSyBb0Pu2DHZfAfeSEr6), read 2026-10-28"
  - "Drive docs/images/thesis/05_alignment/ (direct listing, 18 halves confirmed present), read 2026-10-28"
  - "drive:claude_sync/CURRENT_STATE.md §8 (claude.ai Desktop Project bridge), as_of 2026-10-28T07:40:00Z"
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

## Update 2026-10-28 (Phase 3 vault reconciliation) — extended per-half crosscheck (N11, partial)

Discovered during a Drive inventory pass: a follow-up extended this check to
more match-halves (2026-10-19/20, Drive folders `gsr_offset_verification_extended/`
and `gsr_box_spatial_audit*`, not captured in any processed chat log). Per
RESEARCH_TRACKER (Google Sheet, file id
`1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0`, sheet Open_Items, read
2026-10-28), status is **partially resolved, not independently re-derived
here**:

- 117093_half1's own `score_shift` statistic agrees with a separately-known
  visual misalignment for that half (argmax shift −1, not 0).
- 117092_half2's statistic does **not** detect that same kind of visual
  misalignment (argmax shift exactly 0) — i.e. the statistic has a
  demonstrated blind spot; a half passing it is not sufficient evidence of
  real alignment on its own.
- 15 of 18 halves still need the visual-overlay half of the check (Part B),
  scaffolded but not run as of 2026-10-20. **Stale as of 2026-10-28 — see
  correction below: all 18 overlay images now exist on Drive.**

This is reported as SECONDARY (tracker-stated) because the per-half sample
CSVs and the exact `score_shift` definition were not pulled into this
reconciliation pass — unlike the Run 1/Run 2 pixel check above, which this
vault has independently verified end to end. Treat the "supports zero offset,
does not establish it" verdict above as still the vault's primary claim; this
update only flags that the statistic behind it has at least one known blind
spot.

**Correction found 2026-10-28:** the tracker's "15 of 18 halves still need
inspection, Part B not yet run" (as of 2026-10-20) is now stale. Two further
audits exist on Drive, dated **after** that tracker snapshot and run to
completion on all 18 halves:

- `gsr_box_spatial_audit_r30/` (2026-10-23, `checkpoint.json` file id
  `1fWppvx0nwxRXY5fHb4vm117RQsSLTrVX` lists all 18 half-keys as `"status":
  "OK"`) — pixel/box spatial audit, per-half JSON + a 4 MB
  `all_18_halves_summary.json`, not pulled in full here.
- `gsr_box_yolo_audit_18half/` (2026-10-24, `checkpoint.json` file id
  `1n1l-dmLWnOysAQkO6jCsg4e11ePwXZk1` lists all 18 `[match, half]` pairs as
  done) — an independent YOLO-detector-vs-GSR-box IoU matching audit, one
  JSON per half.

**Visual-overlay checkpoint read in full, 2026-10-28** (`n11_overlay_checkpoint.json`,
file id `1KO61Cm1-Rv9pftn4UUIkUfWqFaUsxd2-`, dated 2026-10-21): 9 halves
(118577_H2, 118578_H1, 118578_H2, 128057_H1, 128057_H2, 128058_H1, 128058_H2,
132877_H1, 132877_H2) have a completed box-overlay figure — GSR player boxes
drawn on decoded video frames at three PASS events per half, plus the same
frames 25 frames later. Every one of the 9 records the same qualitative
finding: **"boxes sit on the players at the same index and drift off after a
1 s shift"** — i.e. visually confirms zero offset and a visible misalignment
at a 1-second shift, consistent with (and reinforcing) the Run 2 pixel-
sharpness check above. 3 more halves (118576_H1, 118576_H2, 118577_H1) are
marked `SKIPPED_ALREADY_DONE` (figure already existed, not regenerated, no
"supports" text recorded here). The remaining 6 of 18 halves are not in this
checkpoint file.

**Correction 2026-10-28 (direct Drive check, folder `docs/images/thesis/05_alignment/`):**
all 18 halves (117092, 117093, 118575, 118576, 118577, 118578, 128057, 128058,
132877 — each H1 and H2) now have a rendered overlay figure (.png + .pdf),
created between 2026-09-29 and 2026-10-26. The "6 of 18 not in this checkpoint
file" gap above is a gap in `n11_overlay_checkpoint.json`'s structured
"supports" log, not a gap in the images themselves — the images exist for
every half; only 12 of 18 have been logged with a qualitative read-out.

**New information via the `claude_sync/` Desktop bridge (2026-10-28, REPORTED
not independently re-derived by this vault):** the claude.ai Project side
independently reports that **two specific night halves — 117092_half2 and
117093_half1 — show GSR box overlays landing on empty pitch beside the
players on direct visual inspection (2026-10-20)**, i.e. a real, visible
misalignment, not just a blind spot in the `score_shift` statistic as framed
above. Neither half is among the 9 with a logged "supports zero offset" read
in `n11_overlay_checkpoint.json`, and neither is in the 2026-09-24
Run-1/Run-2 pixel check above (that check used 117093_H1 and 132877_H1 as its
two test halves, not 117092 or 117093_half1 specifically — half numbering
should be double-checked against the original check before treating these as
the same halves). **This is a real, specific counter-example to the
"supports zero offset" reading and should be weighed accordingly** — whether
it generalizes to other halves (day/night status for the other 7 matches is
UNKNOWN per the Desktop side) is unresolved.

**Spot-checked one half for the independent YOLO-IoU audit, 132877_H1**
(file id `1q1UJOE0YEWzXVSyBb0Pu2DHZfAfeSEr6`,
read 2026-10-28): across 40 sampled frames, GSR's given player boxes are
matched by an independent YOLO detection (by IoU) in a **mean 41% of cases**
(range 14%–68% per frame), mean IoU of matched pairs ≈0.26. This is a
noticeably weaker alignment signal than either the pixel-sharpness check or
the visual-overlay checkpoint above, and is a single half out of 18, not a
representative aggregate — **17 of 18 halves in the YOLO audit, and the
other 17 of 18 in the spatial pixel audit, were not pulled into this pass.**
Taken together: the pixel check (Run 2) and the 9-half visual overlay both
qualitatively support zero offset; this one YOLO-IoU half is more skeptical.
None of this overturns the vault's existing "supports, does not establish"
verdict; it is flagged as a concrete open item — specifically, reconciling
why the YOLO-IoU match rate is only ~41% when the overlay and pixel checks
look clean — for the next reconciliation pass.

## Decisions that cite this note

- [[14_decisions/2026-11-08 - Final Title And Research Questions]]
