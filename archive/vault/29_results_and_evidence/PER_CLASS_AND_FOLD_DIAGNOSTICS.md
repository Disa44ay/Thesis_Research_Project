---
type: result
status: final-for-thesis
release: "Release 07"
date: "2026-10-03 (computed); 2026-10-14 (recomputed correlations)"
evidence: "fold diagnostic VERIFIED; main-protocol per-class deltas SECONDARY"
sources:
  - "Drive artifacts/n3_train/fold_diagnostic_n4.json (file id 1EI04PPvUyYdKS6atqzw5EJ47muJJD7hl), read 2026-10-14"
  - "Drive artifacts/n3_train/official_faantra_protocol_scores.json, read 2026-10-14"
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md (main-protocol per-class deltas from per_class_breakdown_tol3s_n4.json, not re-read)"
  - "Drive artifacts/n3_train/n7_per_class_breakdown/per_class_per_match_ap10.csv (file id 1SrqxUx2MAeZQ0JYUH0_JVPBD5aIf-rgr), b2_vs_b1_by_class.csv (file id 1VsrH7JK80kGQt294ktFvyMnEvaj2ZrzR), b3_vs_b1_by_class.csv (file id 1j6rJbU1G1GHUvarpJjU9FtxV48xw_lkC), read 2026-10-28"
related:
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]]"
---

# Per-class and per-fold diagnostics

## Fold diagnostic (VERIFIED)

| Fold | Test matches | presence density | pair-valid density | B3 | B4 − B3 | B5 − B3 |
|---|---|---|---|---|---|---|
| 0 | 117092, 118576 | 0.840 | 0.3873 | 0.1272 | +0.0034 | +0.0037 |
| 1 | 118575, 132877 | 0.845 | 0.3869 | 0.1271 | −0.0160 | +0.0045 |
| 2 | 118577, 128058 | 0.822 | 0.3868 | 0.1394 | −0.0026 | −0.0063 |
| 3 | 118578, 128057 | 0.911 | 0.3876 | 0.1361 | −0.0177 | −0.0179 |
| 4 | 117093 | 0.885 | 0.3878 | 0.1374 | −0.0050 | −0.0087 |

## Correlations (Pearson, n = 5, recomputed 2026-10-14)

| x | y | r | p |
|---|---|---|---|
| pair-valid density | B4 − B3 | −0.04 | 0.95 |
| pair-valid density | B5 − B3 | −0.53 | 0.36 |
| presence density | B4 − B3 | −0.56 | 0.33 |
| presence density | B5 − B3 | −0.75 | 0.15 |

The first two match the earlier reports exactly. The presence-density rows are
new in this release and descriptive only.

**Re-verified 2026-10-27** (Phase 3, vault reconciliation): re-read
`fold_diagnostic_n4.json` directly from Drive (same file ID as above). Every
value in the fold-diagnostic table above (test matches, presence density,
pair-valid density, B3, B4−B3, B5−B3, all 5 folds) matches the source JSON
exactly. No drift found. Correlations table and per-class deltas not
independently recomputed here (correlations derive from these same verified
fold values; per-class deltas are SECONDARY per the frontmatter).

**Observation:** pair-valid density spans only 0.3868–0.3878 across folds, so
its correlation with anything is close to uninformative. The fold where
relations do worst (fold 3) has the *highest* player presence, the opposite of
a sparsity story. At n = 5 none of this is significant.

## Per-class AP change vs B3

| Class | Main protocol B4 / B5 (SECONDARY) | Official pooled B4 / B5 (VERIFIED) |
|---|---|---|
| DRIVE | +0.024 / +0.027 | +0.053 / +0.032 |
| PLAYER SUCCESSFUL TACKLE | +0.009 / +0.007 | +0.004 / +0.003 |
| PASS | −0.025 / −0.052 | +0.030 / −0.032 |

Official deltas computed from the per-class table in
[[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]] (B3 DRIVE 0.434, TACKLE
0.022, PASS 0.429). Only DRIVE and TACKLE gain under both scorers; PASS flips
sign for B4.

## Match-level per-class comparison (n = 9 matches, VERIFIED, added 2026-10-28)

Discovered during a Drive inventory pass (folder `n7_per_class_breakdown`,
run 2026-10-20, not captured in any processed chat log). Per-class AP10 for
every one of the 9 matches, all 5 variants — a finer-grained companion to the
fold-level per-class table above, read directly from
`per_class_per_match_ap10.csv` (file id `1SrqxUx2MAeZQ0JYUH0_JVPBD5aIf-rgr`)
and the two pairwise summary files `b2_vs_b1_by_class.csv` (file id
`1VsrH7JK80kGQt294ktFvyMnEvaj2ZrzR`) and `b3_vs_b1_by_class.csv` (file id
`1j6rJbU1G1GHUvarpJjU9FtxV48xw_lkC`), read 2026-10-28:

| Class | B2 vs B1: wins /9, mean Δ | B3 vs B1: wins /9, mean Δ |
|---|---|---|
| HEADER | 7, +0.057 | 5, +0.017 |
| CROSS | 8, +0.021 | 7, +0.020 |
| OUT | 7, +0.009 | 7, +0.013 |
| SHOT | 5, +0.004 | 7, +0.013 |
| HIGH PASS | 4, +0.002 | 5, +0.005 |
| BALL PLAYER BLOCK | 4, +0.002 | 5, +0.006 |
| PLAYER SUCCESSFUL TACKLE | 6, +0.001 | 3, −0.004 |
| PASS | 4, +0.001 | 5, −0.004 |
| THROW IN | 3, −0.002 | 3, −0.004 |
| DRIVE | 4, −0.003 | 4, +0.0004 |

Values are from the source CSVs' own `*_wins`/`mean_diff` columns, not
recomputed from the per-match table (that table was spot-checked for a few
rows and is internally consistent with these summaries). Both state-carrying
variants (B2, B3) beat visual-only (B1) on HEADER, CROSS, OUT and SHOT in a
majority of matches; both roughly break even or lose slightly on DRIVE,
THROW IN and PLAYER SUCCESSFUL TACKLE. This is a different class ranking from
the official-scorer deltas in the next section (B4/B5 vs B3, not B2/B3 vs
B1) — do not merge the two tables without naming which comparison and scorer
is meant.

## HEADER

27 events in the whole dataset; 3 to 7 per test fold. Its AP is near zero for
every variant under the official scorer (0.010 to 0.023). mAP9 is reported for
this reason.

## Decisions that cite this note

- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
