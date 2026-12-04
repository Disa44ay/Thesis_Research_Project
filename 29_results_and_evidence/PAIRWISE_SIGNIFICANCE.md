---
type: result
status: final-for-thesis
release: "Release 07"
date: 2026-10-03
evidence: VERIFIED
sources:
  - "Drive Thesis_Project_v12/artifacts/n3_train/all_pairwise_significance_n4.json (file id 1Dr9Knmlv_L1BrBKjhth7kfcSuCe7cH11), read 2026-10-14"
related:
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# Pairwise significance, B1–B5 (main protocol mAP10)

Wilcoxon signed-rank, paired by fold, n = 5, two-sided, exact. Holm–Bonferroni
over the 10 pairs.

| A | B | mean (B − A) | std of diff | folds B better | W | p | p (Holm) |
|---|---|---|---|---|---|---|---|
| B1 | B2 | +0.0080 | 0.0132 | 4 | 2 | 0.1875 | 1.0 |
| B1 | B3 | +0.0064 | 0.0067 | 4 | 1 | **0.125** | 1.0 |
| B1 | B4 | −0.0012 | 0.0107 | 2 | 6 | 0.8125 | 1.0 |
| B1 | B5 | +0.0015 | 0.0106 | 2 | 7 | 1.0 | 1.0 |
| B2 | B3 | −0.0016 | 0.0151 | 3 | 6 | 0.8125 | 1.0 |
| B2 | B4 | −0.0092 | 0.0198 | 2 | 5 | 0.625 | 1.0 |
| B2 | B5 | −0.0065 | 0.0112 | 1 | 3 | 0.3125 | 1.0 |
| B3 | B4 | −0.0076 | 0.0090 | 1 | 2 | 0.1875 | 1.0 |
| B3 | B5 | −0.0049 | 0.0093 | 2 | 3 | 0.3125 | 1.0 |
| B4 | B5 | +0.0027 | 0.0102 | 2 | 7 | 1.0 | 1.0 |

## What this means

- With 5 pairs the smallest possible two-sided exact p is 2 / 2^5 = 0.0625.
  **No comparison here could reach p < 0.05 even if all five folds agreed.**
- The test is underpowered at this fold count. "Not significant" here does not
  mean "no effect"; it means the design cannot tell a modest effect from
  fold-to-fold noise.
- B1 vs B3 is the strongest contrast: B3 ahead on 4 of 5 folds with the
  smallest spread (std 0.0067).

**Re-verified 2026-10-27** (Phase 3, vault reconciliation): re-read
`all_pairwise_significance_n4.json` directly from Drive (same file ID as above). All
10 rows (mean diff, std, folds-B-better, W, p, Holm p) match the source exactly. No
drift found.

## Update 2026-10-28 (Phase 3 vault reconciliation)

**This fold-level test is superseded as a significance claim, not retracted
as data.** A later workstream (2026-10-18/20, not captured in any processed
chat log, discovered during a Drive inventory pass) ran the same question at
match level (n = 9 matches instead of n = 5 folds), which can actually reach
p < 0.05 (floor 0.0039 vs this test's floor 0.0625). See
[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]] — same qualitative
verdict (no pair significant after Holm correction), but now a real test
rather than a mathematical impossibility. Use that note's p-values when
citing significance; this note's per-fold mAP10 values remain valid data.

## History

The Excel workbook carries only three of these rows (B3–B4, B3–B5, B4–B5). On
2026-10-06 a chat with Drive access confirmed the full 10-row file exists; this
release reads it directly and records all ten.

## Decisions that cite this note

- [[14_decisions/2026-09-30 - Five Fold Grouped Cross Validation]]
