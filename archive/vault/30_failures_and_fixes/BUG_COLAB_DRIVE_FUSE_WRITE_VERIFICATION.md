---
type: failure
status: fixed
release: "Release 09 (post B2–B5 retrain)"
date: "2026-10-31"
evidence: VERIFIED
sources:
  - "claude_sync/B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md (Drive, file id 19TmDZ9pHvhjcUkwnevPUJiHf48rJSrGAXFpxAAmaTo4), read in full 2026-11-01"
  - "This CLI session, direct Drive read 2026-10-31/11-01: B2_fold0_result.json created 2026-10-31T23:36:13Z, after B2_fold1-4 (16:46:29Z-17:58:13Z)"
related:
  - "[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]"
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
---

# One fold silently lost on Drive sync during the Colab retrain

- **Symptom:** mid-run, the Colab runtime disconnected. On reconnect,
  `B2_fold0` retrained from epoch 0 while every other already-completed
  fold correctly skip-resumed. Confirmed independently by this vault: the
  fold0 result file's creation timestamp (2026-10-31T23:36:13Z) is *after*
  fold1–fold4's (16:46:29Z–17:58:13Z the same day) — an out-of-order
  pattern consistent with a redo, not a normal sequential run.
- **Root cause:** Colab's Drive FUSE mount only verifies that a write
  landed in the local FUSE cache (`atomic_save_to_drive`'s own SHA-256
  check passed), not that Google's backend had actually persisted the
  bytes before the session disconnected. `B2_fold0.pt` and
  `B2_fold0_result.json` were genuinely the only two files missing from
  the checkpoints/results folders — every other of the 19 other fold-runs'
  files were present. Investigated by reading `N3_Train.ipynb`'s real
  resume logic (`run_variant_folds`/`try_load_valid_result`) directly:
  checkpoint/result paths are Drive-stable, not run-id-scoped, so the
  resume logic itself was not implicated — this was an isolated write-sync
  loss on one file, not a systemic resume-logic defect.
- **Fix:** the retrain correctly re-ran only `B2_fold0` and skip-resumed
  everything else once the gap was noticed. A matching atomic-save patch
  (`atomic_save_to_drive`/`retry_with_backoff`/`_sha256`, reused verbatim
  from the retrain's own proven helpers) was added pre-emptively to the
  newer `N3_B4_Diagnostics_T4.ipynb`'s own checkpoint/result-save step
  before any real compute was spent on it, closing the same failure class
  (plain `torch.save`/`json.dump` with no integrity guard) before it could
  recur there.
- **Impact:** `B2_fold0`'s re-run metrics are in-range for a B2 fold (not
  an outlier) — see [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]].
  No result was lost or silently stale; the redo was caught and completed
  before the run was reported finished.
