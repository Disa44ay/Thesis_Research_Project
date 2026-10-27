---
type: failure
status: fixed-run1-invalidated
release: "Release 07"
date: 2026-10-04
evidence: SECONDARY
sources:
  - "claude/NOTEBOOKS_DATA_EFFICIENCY_AND_GSR_OFFSET_2026-10-04.md §2, Correction 3"
related:
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
  - "[[25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS]]"
---

# GSR pixel check Run 1 ignored the first-frame PTS

- **Symptom:** 0 of 24 samples peaked at shift 0 and the mean curve rose
  monotonically on both halves — no peak anywhere. A real zero offset on a
  control half should give a peak.
- **Root cause:** `target_sec = (local_frame + shift·stride) / FPS` treated GSR
  frame 0 as video time 0.0 s. Both tested halves start at PTS ≈ 1.0 s (Gate E
  recorded this; `common.py`'s `video_frame_at()` already subtracts it). Every
  frame was ~25 frames off, 2.5x the ±2-row search window, producing the slope
  of a distant peak.
- **Fix:** `get_first_decoded_pts()` (one-frame ffprobe read) and
  `target_sec = first_pts + (local_frame + shift·stride) / FPS`, printed per
  half.
- **Impact:** Run 1 carries no information and must not be cited. Run 2 after
  the fix is the result. The defect was in the notebook, not the data.

**Lesson:** when a check returns a shape that should be impossible, check the
tool before concluding anything about the data.
