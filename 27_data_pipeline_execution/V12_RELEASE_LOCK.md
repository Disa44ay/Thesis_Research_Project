---
type: architecture
status: active
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/V12_TRACK_README.md (2026-09-24)"
  - "claude/RELEASE_07_STAGING_LOG.md §2"
  - "claude/LIMITATIONS_2026-10-04.md item 4"
  - "claude/DRIVE_INVENTORY_2026-10-04.md, release_lock/"
related:
  - "[[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]]"
  - "[[20_system_architecture/CANONICAL_DATASET_REVISION_POLICY]]"
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
---

# v1.2 release lock and verified fetch

## Context

Release 04's [[20_system_architecture/CANONICAL_DATASET_REVISION_POLICY]] asked
for a pinned dataset revision. Until 2026-09-24 only a Drive folder URL
existed. The drift episode
([[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]]) made the pin
necessary.

## The pin (cite this in the thesis data section)

| Item | Value |
|---|---|
| Hugging Face commit | `325bd4c57ee8e135ab652f3921d274526ada496b` |
| Files | 197 |
| `lock_sha256` | `12384556b01a85654f989432123b33e7d3738eb9a77b2a2fb3a3adb3d60767ab` |
| Written by | `N1_v12_acquire_validate.ipynb`, real run 2026-09-24 |
| Module | `common_v12.py` 0.5.0, sha256 prefix `6434525c3877` |
| Lock files on Drive | `Thesis_Project_v12/release_lock/release_lock_v1_2.json` (197 files, size + sha256/blob id each), `local_sha256_v1_2.json` (77-entry local worksheet) |

Hub tags: `v1.2` resolves to `64643f4f…`, a different commit, but a
file-level comparison on 2026-09-24 found identical content in all 197 files.
`v1.0` (`e93fe876…`) and `ef8f385c…` also hold identical content (195 files).
The 30 `.mp4` files are identical at `v1.0` and at the pin. **Cite commit
hashes, not tag names.**

## How it works

- The lock is written once and never overwritten. Checkpoint rows carry the
  lock hash; rows written under another lock do not count as done.
- Every download goes to a `.part` file, is checked against the lock, then
  moved into place. Sources tried in order: scratch, Drive vault, Hugging Face
  at the pinned commit, Drive folder listing.
- Files up to 50 MB are mirrored to a Drive vault
  (`Thesis_Project_v12/vault/` — a dataset mirror, not an Obsidian vault).
- The lock and drift cells report newer commits; they never switch to them.
- `fetch_verified()` needs `C.create_or_load_lock()` first (found the hard way,
  [[30_failures_and_fixes/BUG_N2_V12_MISSING_PROBES_AND_LOCK]]).

## Validation

Tested on a synthetic replica (tampered file, disagreeing notes, altered
array, vault write failure) before the real run. The real run reported 0 STOP.
An independent review found no path by which a partial download counts as
verified.

## Status

Closes the long-open "no dataset revision pinned" item. Older documents that
still say "no pin" are stale; see
[[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]].
