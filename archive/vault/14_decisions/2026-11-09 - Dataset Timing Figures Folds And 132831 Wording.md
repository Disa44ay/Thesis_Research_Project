---
type: decision
status: decided
date: "2026-11-09"
decided_by: "researcher (asked for figures and explanations), main agent (content)"
evidence: VERIFIED
sources:
  - "25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS.md (14/20 offset in presentation timestamps, 10/20 tail loss)"
  - "14_decisions/2026-09-24 - D2 Adopt v1.2 Clock.md (annotation frame k = video frame k)"
  - "22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md (maintainer-documented; RMS 1260.95 px shipped vs 18.07 px corrected)"
  - "28_model_training/N3_PREFLIGHT.md (fold table, test HEADER per fold 6/7/5/6/3, greedy max-2 assignment)"
  - "14_decisions/2026-09-30 - Five Fold Grouped Cross Validation.md (why 2 matches per fold)"
  - "Reports_Docs_Briefs/N3_Train.ipynb average_precision (absent class returns None, excluded from mean)"
  - "14_decisions/2026-11-08 - Final Title And Research Questions.md (OUT synthesized before restarts; about a fifth after fouls)"
related:
  - "[[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]"
---

# Decision: dataset timing figures, fold figure, and the 132831 wording

## Decision

- Introduction, "Dataset, Task and Windows": new paragraph and figure `fig:intro_timing` explaining (a) the 1 s first-frame time label in 14 of 20 halves and why streams are paired by frame number, and (b) the ~10 s missing tail video in 10 of 20 halves. Analogies: a song file whose counter reads 0:01 at the first note; a film cut short while subtitles continue.
- Introduction: new paragraph and figure `fig:intro_132831` (schematic of swapped keypoints plus a log-scale bar of 1,261 px vs 18 px).
- Methodology, "Cross-Validation and Statistics": new paragraph and figure `fig:folds` (fold grid, test windows and test HEADER per fold), explaining the two-matches-per-fold choice, the one-match fold 4 (89 % training), and that an absent class is left out of the fold mean (never happens with these folds).
- Presentation scripts and brief updated to match.

## Correction

The 132831 calibration defect was documented by the dataset maintainers, not discovered by this project's audit. The abstract, Chapter 3 and Chapter 4 now say so. Earlier wording ("the audit found ... one match has a calibration defect") implied our own discovery.

## Kept out

- The intro figures are labelled schematic; only the counts (14/20, 6/20, 10/20, ~10 s, 1,261 px, 18 px) are data.

## Fix 2026-11-09

The first version of `fig:intro_132831` used `\foreach` over coordinates such as `(0,2.6)`; `\foreach` splits on commas, which broke the coordinates and made the Overleaf compile run past its time limit. Rewritten as `\px/\py/\l` lists. No other figure in the package uses that pattern (checked by search).

## Compile-time fix 2026-11-09

The report exceeded the Overleaf compile time limit after the new figures (21 TikZ pictures, 12 pgfplots charts). TikZ externalization was added to `overleaf_report/main.tex` (not the locked layout file): `\usetikzlibrary{external}`, `up to date check=md5`, `\tikzexternalize`. No figure contains \ref, \label or \cite (checked), so all can be externalized. Not tested locally: installing a local TeX engine was blocked.
