---
type: decision
status: decided
date: "2026-11-09"
decided_by: "researcher (acknowledgment content), main agent (abstract and appendix content)"
evidence: VERIFIED
sources:
  - "29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS.md (per-fold mAP10/mAP9)"
  - "29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9.md (per-match table, pairwise tests)"
  - "29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS.md (official per-fold and per-class)"
  - "29_results_and_evidence/CAUSAL_ABLATION_PROBES.md (fusion capacity, SECONDARY)"
  - "29_results_and_evidence/DATA_EFFICIENCY_STUDY.md"
  - "29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md"
  - "Reports_Docs_Briefs/*.ipynb first cells (notebook roles)"
related:
  - "[[14_decisions/2026-11-08 - Final Title And Research Questions]]"
  - "[[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]"
---

# Decision: abstract, appendix and acknowledgments

## Decision

- **Abstract** (`front_matter/09_abstract.tex`, about 300 words): task, data audit (RQ1), main benchmark with no significant difference, remove/replace probes (RQ2), 9-match relation test and dropout (RQ3). Keywords: ball action anticipation, multimodal fusion, game state, relation encoding, SoccerTrack v2, football analytics.
- **Acknowledgments** (`front_matter/05_acknowledgments.tex`), per the researchers: Almighty Allah, parents, the supervisor Sabbir Al Ahsan, the CSE faculty members, and friends. Written without pronouns for the supervisor.
- **Appendix** (`back_matter/02_appendix.tex`), numbered A.1 to A.5 by redefining the section, table and figure counters (numbering only, no style change): per-fold mAP10/mAP9; per-match mAP10 and match-level paired tests; official scorer per fold and per class; values behind the player-removal and training-data figures plus the alternative fusion layers (labelled as not cross-checked); notebooks and compute.

## Facts fixed while writing

- The match-level test file lists differences as first model minus second although its header says "B − A"; the appendix uses second minus first, recomputed from the per-match means (B2 − B1 = +0.0091), matching the Chapter 4 forest plot.
- Chapter 3 said all game-state inputs were z-score normalized. Only the second run did this; the first run used raw inputs. Fixed in the input description and the training-settings table.
- The old `latex/sections/06_appendix.tex` described B2 inputs as including "role, team" and listed normalization for all runs; both wrong per the code. Replaced with the new appendix.
- `main_edu.tex`: abstract, acknowledgments and AI disclosure replaced with the Overleaf versions (the old abstract still had the "frame order" shuffle claim and the fold-0 0.1121 to 0.1497 dropout figure; the old disclosure named a different tool).

## Amendment 2026-11-09 (researcher request)

- Appendix heading centred again: `back_matter/01_references.tex` sets `\HeadingAlign` to `\raggedright`, which leaked into the appendix; the appendix now resets it to `\centering`.
- A.5 notebook table expanded to all 31 notebooks (every notebook in `Reports_Docs_Briefs/` plus the Drive-only `N3_Train_B2B5_ColabPro_Retrain`, `N3_B4_Diagnostics_T4_FIXED` and `Data_Efficiency_Study`), grouped by stage; purposes read from each notebook's first cell.
- Compute stated as about 40 h A100, 80 h T4, 220 h CPU (researcher, 2026-11-09), in A.5 and Chapter 5; replaces the earlier "over 250 CPU hours".
