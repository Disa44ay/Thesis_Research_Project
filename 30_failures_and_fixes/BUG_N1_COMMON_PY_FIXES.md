---
type: failure
status: fixed
release: "Release 07"
date: 2026-09-22
evidence: SECONDARY
sources:
  - "Project memory areas/n1_notebook.md, 'Bugs found and fixed in common.py'"
related:
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
  - "[[27_data_pipeline_execution/N1_ACQUIRE_VALIDATE_V10_RUN]]"
---

# `common.py` fixes during the first N1 build (v0.3.0 → v0.3.3)

| Version | Symptom | Root cause | Fix |
|---|---|---|---|
| 0.3.0 | inventory check failed | upstream release grew (mot/, ball/) and lost 2 stale videos | baseline updated to 194 files after confirming no data loss |
| 0.3.1 | unchanged seed files flagged as changed | `COMMON_VERSION` sits in a `seeded_by` metadata field that was part of the diff | metadata fields excluded from the content diff |
| 0.3.2 | 132877 period XML has zero `<period>` elements | — | whole match quarantined (was H1 only) — [[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]] |
| 0.3.3 | "access OK" printed, then GSR downloads returned 403 | `hf_check_dataset_access()` only checked gated-repo metadata | HEAD-check one real file (`mot/README.md`) |

Also: Cell 1 crashed with `FileNotFoundError` on CPU runtimes because
`nvidia-smi` is absent from PATH; fixed with a `shutil.which()` guard.

The 0.3.3 fix was diagnostic only: access itself cleared on a later retry
(Drive fetch still failed; the Hugging Face fallback then worked).

**Lesson:** an access probe must touch a real gated file, not repo metadata
(the same mistake recurred on the v1.2 track,
[[30_failures_and_fixes/BUG_N2_V12_MISSING_PROBES_AND_LOCK]]).
