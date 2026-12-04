---
type: failure
status: fixed
release: "Release 07"
date: 2026-09-30
evidence: SECONDARY
sources:
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md §5"
related:
  - "[[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]]"
  - "[[27_data_pipeline_execution/V12_RELEASE_LOCK]]"
---

# Three gaps on the first real 132877 N2 run

1. **`ffprobe_video` / `decoded_frame_pts` missing.** Assumed to exist on
   `common_v12.py`; they only ever existed on v1.0 `common.py`. Caught by an
   `AssertionError`. Ported verbatim into `n2_v12.py`.
2. **Lock not loaded.** `fetch_verified()` raised
   `RuntimeError: Release lock not loaded`. Undocumented requirement; fixed by
   calling `C.create_or_load_lock()` first (output: commit 325bd4c5, 197 files,
   lock_sha256 12384556b01a…).
3. **Hugging Face auth.** `GatedRepoError: 401` with a token secret present.
   The module's probe file was the repo-root `README.md`, which is public even
   on a gated repo. Fixed with an explicit login cell and a file-level check on
   `mot/README.md`.

All three fixed at the source in `n2_v12.py` and the notebook; rerun succeeded.

Related documentation gap: the N2 support added in `common_v12.py`
0.5.0 → 0.5.1 is not in that module's own CHANGELOG, which only mentions the
census fix.
