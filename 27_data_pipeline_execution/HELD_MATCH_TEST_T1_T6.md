---
type: experiment-record
status: complete-decided
release: "Release 07"
date: "2026-09-25 (design and run); decision 2026-09-29"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §9-10"
  - "claude/GOVERNANCE_CONFLICT_RESOLUTION_2026-09-28.md item 3"
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md §1"
  - "Drive Thesis_Project_v12/research_state/decisions/hold_decisions.jsonl (per Drive inventory 2026-10-04)"
related:
  - "[[14_decisions/2026-09-29 - Held Matches Option B]]"
  - "[[30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE]]"
  - "[[22_feasibility/MATCH_132831_CALIBRATION_DEFECT]]"
  - "[[26_implementation_architecture/QUARANTINE_MECHANISM_DESIGN]]"
---

# Held-match test T1–T6 (132831, 132877)

## Context

Both matches were held on the v1.2 track because v1.2 changed them
(132831: regenerated calibration; 132877: re-synchronised positions, events and
boxes) and the effect on shipped coordinates was not established. No mismatch
had actually been shown. The researcher asked for one notebook that settles it.

## Design (rules fixed before any real number)

`V12_test_held_matches_132831_132877.ipynb` + `held_test_v12.py`. Rules saved
to `artifacts/diagnostics/held_test_v12/rules_<stamp>.json` before computing.
Compared against the 16 usable halves and controls 117093 H1, 118575 H2.

| Test | Measures |
|---|---|
| T1 integrity | share of frames with 22 present; team-frames ≤8; no 1-s speed > 12 m/s |
| T2 clamping | share of cells exactly on a pitch line |
| T3 event–ball–player | follow-up B recomputed: best lag within ±3, depth ratio ≥ lowest usable half |
| T4a box–video time | pixel change in `bbox_image` boxes, lags ±60; best lag ±3, ratio at 0 ≥ 0.9 × best, strength ≥ max(1.2, 0.5 × lowest control) |
| T4b box–video space | boxes shifted dx ±48, dy ±24 px; best shift within ±8 px, ratio at 0 ≥ 0.9 × best |
| T5 events | structural audit, nothing beyond video end |
| T6 frame counts | |GSR − video| ≤ largest usable difference |

Verdict: RELEASE only if all pass on both halves; EXCLUDE if T4a/T4b/T5/T6
fail; else KEEP_HOLD. Two rule changes were made before any real data was
seen (T2 measure, T4a strength bound) and are documented.

## Result (researcher's run, 2026-09-25; non-PASS rows only were pasted)

| Half | T1 | T3 | T4a | T4b |
|---|---|---|---|---|
| 132831 H1 | FAIL: 402 speeds > 12 m/s, max 34.4 | FAIL: best lag 19, depth 1.22 (lowest usable 1.834) | pass | pass |
| 132831 H2 | FAIL: 439 > 12 m/s, max 17.13 | FAIL: best lag 11, depth 1.215 | FAIL: best lag −4 (tol 3) | pass |
| 132877 H1 | pass | pass | pass | FAIL: ratio at 0 below 0.9 × best |
| 132877 H2 | pass | pass | pass | pass |

Rule outcome as written: EXCLUDE both. Nothing recorded at that point. The T1,
T2 integrity table, T3 table, event audit and frame-count table were not
pasted; they are **Not yet reviewed** in any document.

## The rule flaw

T4b's "ratio at shift 0 ≥ 0.9 × best" also fails control half 117093 H1
(83.3 % / 85.1 %, best dx −4 px), almost exactly like 132877 H1
(82.3 % / 87.1 %, best dx +4 px). The controls were never put through the
verdict rules before the run. See [[30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE]].

## Further evidence gathered 2026-09-28/29

- Raw pixel shift for 132877 H1: 4 px, inside the ±8 px tolerance.
- Full 32-segment distribution of the 16 usable halves: 132877's 82.3 % is the
  lowest, but four segments in already-accepted matches (117093, 118577) sit in
  the same sub-90 % band.
- Visual box overlay (`box_overlay_132877_H1_v12`, six frames): boxes sit on
  players as tightly as control 118575 H2. By-eye check; rules out a gross
  problem, not a sub-pixel offset.
- T4 uses image-space boxes; only T1 and T3 touch pitch coordinates, and both
  fail for 132831 only — consistent with its calibration defect.

## Decision

Option B, researcher, 2026-09-29: **exclude 132831, release 132877**, with the
T4b correction labelled post hoc —
[[14_decisions/2026-09-29 - Held Matches Option B]].

## Implementation (all done by 2026-09-30)

`C.record_decision(...)` for both matches; `C.refresh_holds` on the window
tables (132877: 0 → 1,082 usable windows); D9 preprocessing rerun with 132877
([[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]); N2 on its two videos
([[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]]). The decision log
on Drive holds 6 entries; two pairs are field-identical except timestamp
(re-appended ~3.5 h apart) — **Requires confirmation** that this was an
intentional re-run.
