---
type: failure
status: fixed
release: "Release 07"
date: 2026-09-30
evidence: SECONDARY
sources:
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md"
related:
  - "[[28_model_training/N3_PREFLIGHT]]"
  - "[[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]]"
---

# BAS class census overcounted one duplicate event

- **Symptom:** DRIVE 6,416 and total 18,808 instead of 6,415 / 18,806.
- **Root cause:** class counts were taken from `audit_bas_v12()` raw stats,
  which deliberately count every row including `dup_extra` duplicates. One real
  exact duplicate on 128057 (`raw_index` 621). No dedup-aware census function
  existed.
- **How caught:** the 8-match subtotal did not reproduce the earlier reference
  (16,545 / 6,415).
- **Fix:** `bas_class_census(bas_df)` added to `common_v12.py` (0.5.0 → 0.5.1,
  file backed up, CHANGELOG entry). The 9-match census table on Drive was
  overwritten with the corrected one before anything else cited it.
- **Impact:** none on training (caught first).
