---
type: execution-record
status: complete
release: "Release 07"
date: 2026-10-03
evidence: "VERIFIED (file list and four files read from Drive 2026-10-14); method SECONDARY"
sources:
  - "Drive Thesis_Project_v12/artifacts/n3_train/ listing (read 2026-10-14)"
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md (N4 bugs)"
related:
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
  - "[[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]]"
  - "[[30_failures_and_fixes/BUG_PER_CLASS_KEY_MISMATCH]]"
---

# N4 — aggregation, official scoring, significance

## What it produced (files on Drive, `artifacts/n3_train/`, 2026-10-03)

| File | Content | Read in this release |
|---|---|---|
| `final_summary.json` (= `rq1_summary.json`, byte-identical) | per-variant mean/std/per-fold mAP10 and mAP9 | VERIFIED |
| `official_faantra_protocol_scores.json` | official scorer: pooled, fold-mean, per-fold, per-class | VERIFIED |
| `all_pairwise_significance_n4.json` | all 10 B1–B5 Wilcoxon tests with Holm | VERIFIED |
| `fold_diagnostic_n4.json` | per-fold presence and pair-valid density vs B4/B5 − B3 | VERIFIED |
| `per_class_breakdown_tol3s_n4.json` | main-protocol per-class AP | not re-read (same size as the earlier `per_class_breakdown_tol3s.json`, not byte-diffed) |
| `rq1_paired_contrasts.json`, `rq2_paired_contrasts.json`, `all_paired_contrasts.json` | earlier contrast tables | not re-read |
| `n4_figures/` | 4 PNG figures | not opened |

## Bugs caught in N4

- Per-class table key mismatch (class index vs name, plus a JSON round-trip
  turning an int tolerance key into a string) — the same root cause as in N3
  ([[30_failures_and_fixes/BUG_PER_CLASS_KEY_MISMATCH]]).
- `match_id` type mismatch in the diagnostic cell, caught in review before it
  ran ([[30_failures_and_fixes/BUG_N4_MATCH_ID_TYPE]]).

## Results

[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]],
[[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]],
[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]],
[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]].
