---
type: failure
status: worked-around-not-fixed-in-module
release: "Release 07"
date: 2026-10-04
evidence: SECONDARY
sources:
  - "claude/NOTEBOOKS_DATA_EFFICIENCY_AND_GSR_OFFSET_2026-10-04.md §2"
related:
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
  - "[[27_data_pipeline_execution/V12_RELEASE_LOCK]]"
---

# `common_v12.load_manifest()` broken by gdown 5.2.2

- **Symptom:** folder listing failed in the GSR offset notebook.
- **Root cause:** the module shells out to `gdown --folder --json`; gdown
  5.2.2's CLI no longer accepts `--json` for folders.
- **Workaround:** `gdown.download_folder(url=C.DRIVE_URL, skip_download=True)`
  (Python API) returned a real 196-file listing; four files were then fetched by
  their real IDs with a free-space guard. Also needed `ijson` installed
  (dependency cell added).
- **Status:** `common_v12.py` itself is **not patched**. Any future notebook
  that calls `load_manifest()` will hit this again.
