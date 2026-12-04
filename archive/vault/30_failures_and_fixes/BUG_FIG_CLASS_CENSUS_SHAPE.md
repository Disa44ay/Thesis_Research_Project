---
type: failure
status: fixed
release: "Release 07"
date: "2026-09-29 (runtime patch), 2026-09-30 (source fix)"
evidence: SECONDARY
sources:
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md §4, §7"
related:
  - "[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]"
---

# `fig_class_census_full` shape mismatch

- **Symptom:** `ValueError: shape mismatch ... (12,) and (10,)` in the N1c-v2
  figure cell.
- **Root cause:** `wt = [win_before.get(c, 0) for c in classes] + [0, 0]`
  built 12 values while only 10 classes have window targets.
- **First fix:** runtime monkey-patch in the notebook. Drive's
  `viz_v12_v2.py` had already been written before the patch, so the source
  still had the bug.
- **Source fix (2026-09-30):** guarded in-place edit on Drive — assert the
  buggy line occurs exactly once, back up as `viz_v12_v2.py.bak-566d4cf34d77`,
  remove `+ [0, 0]`. Hash 566d4cf34d77 → 8f0a4bfb2a10. Re-verified by a fresh
  import and again in a clean notebook (`wt length 10 == 10`).
- **Still open:** one full re-render with real census data (nice-to-have).
