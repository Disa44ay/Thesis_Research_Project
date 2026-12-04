---
type: result
status: final-for-thesis
release: "Release 08 (post-reconciliation)"
date: 2026-10-20
evidence: VERIFIED
sources:
  - "Drive artifacts/n3_train/n5_match_level_significance/per_match_map10.csv (file id 1nFA83g8WVVqDqWHtk71AkcCudrX4Svqh), read 2026-10-28"
  - "Drive artifacts/n3_train/n5_match_level_significance/match_level_significance_n9.csv (file id 1ZcUit04rKrZC3SH32UO3smH24QEgaRjj), read 2026-10-28"
  - "Drive RESEARCH_TRACKER (Google Sheet, file id 1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0), sheets Significance_Tests and Mechanistic_Findings, read 2026-10-28"
  - "05_match_level_significance.ipynb, run 2026-10-20 (per RESEARCH_TRACKER; notebook itself not independently read)"
related:
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# Match-level significance, n = 9 (supersedes the n = 5 fold-level test)

Discovered during Phase 3 vault reconciliation (2026-10-28): this work was run
2026-10-18 to 2026-10-20, directly against Drive, by a parallel workstream not
captured in any Claude Code chat log processed in Phases 1–3. Brought in now
per explicit user instruction ("those are very important... add those").

## Why this test exists

[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]'s fold-level Wilcoxon test
(n = 5 folds) cannot reach p < 0.05 even if every fold agreed — the minimum
achievable two-sided exact p at n = 5 is 2/2⁵ = 0.0625. That note already says
this. This test fixes it by testing on the 9 **matches** instead of the 5
folds (match-level mAP10 per variant, independent of the fold split), giving a
floor p of 2/2⁹ ≈ 0.0039 — a real test of significance, not a mathematical
impossibility.

## Per-match mAP10 (n = 9)

| match_id | B1 | B2 | B3 | B4 | B5 |
|---|---|---|---|---|---|
| 117092 | 0.1282 | 0.1283 | 0.1328 | 0.1362 | 0.1420 |
| 117093 | 0.1391 | 0.1384 | 0.1374 | 0.1324 | 0.1287 |
| 118575 | 0.1178 | 0.1554 | 0.1379 | 0.1140 | 0.1346 |
| 118576 | 0.1162 | 0.1257 | 0.1269 | 0.1294 | 0.1308 |
| 118577 | 0.1296 | 0.1367 | 0.1338 | 0.1388 | 0.1317 |
| 118578 | 0.1363 | 0.1309 | 0.1440 | 0.1270 | 0.1311 |
| 128057 | 0.1166 | 0.1238 | 0.1319 | 0.1349 | 0.1113 |
| 128058 | 0.1505 | 0.1468 | 0.1548 | 0.1504 | 0.1465 |
| 132877 | 0.1353 | 0.1658 | 0.1265 | 0.1146 | 0.1345 |

## Wilcoxon signed-rank, paired by match, n = 9, two-sided, Holm-Bonferroni over 10 pairs

| A | B | mean (B − A) | W | p (raw) | p (Holm) | 95% bootstrap CI (10,000 reps, seed 0) | excludes 0 |
|---|---|---|---|---|---|---|---|
| B1 | B2 | −0.0091 | 9.0 | 0.1289 | 1.0 | (−0.0193, −0.0006) | **yes** |
| B1 | B3 | −0.0063 | 7.0 | 0.0742 | 0.7422 | (−0.0116, −0.0009) | **yes** |
| B1 | B4 | −0.0009 | 21.0 | 0.9102 | 1.0 | (−0.0082, 0.0066) | no |
| B1 | B5 | −0.0024 | 19.0 | 0.7344 | 1.0 | (−0.0088, 0.0035) | no |
| B2 | B3 | +0.0028 | 21.0 | 0.9102 | 1.0 | (−0.0058, 0.0139) | no |
| B2 | B4 | +0.0082 | 19.0 | 0.7344 | 1.0 | (−0.0041, 0.0232) | no |
| B2 | B5 | +0.0067 | 12.0 | 0.25 | 1.0 | (−0.0015, 0.0153) | no |
| B3 | B4 | +0.0054 | 11.0 | 0.2031 | 1.0 | (−0.0005, 0.0120) | no |
| B3 | B5 | +0.0039 | 14.0 | 0.3594 | 1.0 | (−0.0020, 0.0099) | no |
| B4 | B5 | −0.0015 | 20.0 | 0.8203 | 1.0 | (−0.0098, 0.0070) | no |

**Re-derived independently 2026-10-28** from the raw per-match CSV (scipy
Wilcoxon, Holm step-down, 10,000-rep paired bootstrap seed 0): every p-value,
Holm-adjusted p-value, and bootstrap CI above reproduces the Drive
`match_level_significance_n9.csv` exactly, including which two CIs exclude
zero (B1 vs B2, B1 vs B3) and which seven do not.

## Verdict

- **Even at full n = 9 power (floor p = 0.0039), no pair reaches significance
  after Holm correction.** Smallest raw p is B1 vs B3 (0.0742, Holm 0.7422).
- The bootstrap CIs are weaker evidence than a significance test by
  construction, but two exclude zero: **B1 vs B2** and **B1 vs B3** — i.e.
  game-state-only and fusion both beat visual-only with some confidence,
  which is the same RQ1 direction [[29_results_and_evidence/RQ1_ANSWER]]
  already reports from the n = 5 data. No RQ2 pair (B3 vs B4, B3 vs B5, B4 vs
  B5) excludes zero at n = 9 either — consistent with
  [[29_results_and_evidence/RQ2_ANSWER]]'s "no overall gain" verdict.
- This is now the project's canonical significance result for B1–B5. The
  n = 5 fold-level test in [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]
  is **not retracted as data** (the per-fold mAP10 values are real), only as
  a significance claim — see that note's added history entry.

## Scope

n = 9 is still small; this is suggestive, not confirmatory, evidence for
RQ1's direction and continues to show no support for RQ2.

## Decisions that cite this note

- [[14_decisions/2026-11-08 - Final Title And Research Questions]]
- [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]]
- [[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]
- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
