---
type: reference
status: snapshot-2026-10-04
release: "Release 07"
date: 2026-10-04
evidence: "SECONDARY (audit by a chat); n3_train listing VERIFIED 2026-10-14"
sources:
  - "claude/DRIVE_INVENTORY_2026-10-04.md"
  - "Drive listing of artifacts/n3_train/ read 2026-10-14"
related:
  - "[[32_provenance_and_governance/SOURCE_STORES_MAP]]"
  - "[[28_model_training/N4_AGGREGATION]]"
---

# Drive `Thesis_Project_v12` inventory (2026-10-04)

```
Thesis_Project_v12/
├── artifacts/      run outputs (~340 files)
│   ├── run_log.jsonl            787-line append-only provenance log, 2026-09-24 → 10-03
│   ├── n1/                      integrity manifest, preprocessed/, gsr_arrays/ (18), windows/ (9), bas_audit/, checkpoints/
│   ├── n2/                      132877_H1.npz, 132877_H2.npz
│   ├── n3_prep/                 fold_{0-4}_ids.json, class_weights.json, derived_state/, summary tables
│   ├── n3_train/                B0–B5 × 5 fold result JSONs, N4 files, checkpoints/ (25), crashes/, runs/, data_efficiency/, n4_figures/
│   ├── diagnostics/             n3_preflight/, held_test_v12/, followup_v12/, checks_v12/, gate_e_v12/
│   └── gsr_offset_check/        Run 1 (buggy) and Run 2 logs, results, overlays
├── code/           common_v12.py 0.5.1, preprocess/viz/held_test/checks/followup modules, n2_v12.py, .bak files
├── docs/           figures and manifests only (FIGURE_INDEX_v12.md, held-test index)
├── vault/          SoccerTrack v2 dataset mirror (README, CHANGES_v1_1/v1_2, ball/, mot/, raw/, bas/)
├── research_state/ decisions/hold_decisions.jsonl, seed/release_facts_v1_2.json, environment snapshot
├── imports/v1_0/   common.py 0.4.0, v1.0 visual_features (16), v1.0 BAS, Gate E overlays
└── release_lock/   release_lock_v1_2.json, local_sha256_v1_2.json
```

## Flags raised by the audit (researcher's call; nothing was deleted)

- 4 outdated `.bak` files and 2 byte-identical `common_v12.py` backups.
- `final_summary.json` = `rq1_summary.json` (byte-identical).
- Aborted empty run folder `n3_train/runs/20261003_142330/`.
- `raw/132831/…_8_class_events.json` and `raw/132877/…_8_class_events.json`:
  undocumented 8-class exports for only these two matches.
- `mot/118578.txt` stores integer boxes while others use 2-decimal floats
  (README says it was renormalised 2026-08-31).
- `imports/…/117092/H1` naive and corrected overlays are byte-identical.
- Not hash-checked: `n1/gsr_arrays` vs `n1/preprocessed/gsr_arrays`; the five
  same-size `fold_N_ids.json`; `per_class_breakdown_tol3s.json` vs `_n4`.
- Every figure-manifest row has the same `common_sha12` (likely a script bug).

Drive showed no change after 2026-10-04 16:00Z as of the 2026-10-13 check.
