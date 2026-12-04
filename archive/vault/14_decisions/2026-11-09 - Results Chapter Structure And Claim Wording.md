---
type: decision
status: decided
date: "2026-11-09"
decided_by: "researcher (chapter requested), main agent (structure and wording)"
evidence: VERIFIED
sources:
  - "29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS.md"
  - "29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9.md"
  - "29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS.md"
  - "29_results_and_evidence/CAUSAL_ABLATION_PROBES.md"
  - "29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md"
  - "29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS.md"
  - "29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md"
  - "29_results_and_evidence/DATA_EFFICIENCY_STUDY.md"
  - "29_results_and_evidence/ERROR_TAXONOMY_PASS_DRIVE.md"
  - "14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs.md"
related:
  - "[[14_decisions/2026-11-08 - Final Title And Research Questions]]"
  - "[[14_decisions/2026-11-07 - Central Format Lock For Report Sections]]"
---

# Decision: Results chapter structure and claim wording

## Decision

Chapter 4 (`10_writing/overleaf_report/chapters/04_results.tex`, title "RESULTS AND ANALYSIS") is organized as:

1. Results at a glance (one summary table answering RQ1 to RQ3).
2. RQ1 data pitfalls (audit bar chart; 132831 excluded; ball track leak; 44 of 9,972 windows removed).
3. Main benchmark (5-fold table and bar chart, mAP9 note, match-level bootstrap forest plot, official-scorer cross-check).
4. RQ2 modality use (remove and replace chart for B3, full probe table, 5-seed confirmation, player-removal curve with B1 as flat control).
5. RQ3 relation encoding (9-match table, paired-test table, dropout per-match chart, per-class table).
6. Robustness checks (normalized retrain, data-efficiency curve, PASS/DRIVE error chart).

All charts are hard-coded pgfplots; there are no image placeholders in this chapter. 9 figures, 9 tables (after the amendment below).

## Claim wording fixed while writing

- No ranking among B1, B3, B4 and B5 is called stable: the order changes between the main protocol and the official scorer. Only B2 is first under both.
- No 5-fold or match-level pair is called significant (all Holm p = 1.0 at fold level, all Holm p >= 0.74 at match level). The two bootstrap intervals that exclude zero (B2 and B3 against B1) are reported as support for direction only.
- The B5 single-seed +1.6% replace-video value is called noise, citing the 5-seed mean of -0.0008.
- Dropout is reported as bringing B4 to parity with B3 and B5, not above them. The tuning-fold overlap is disclosed (6 of the other 7 matches still improve).
- The error taxonomy is described at an *adaptive confidence threshold*, and the 60 to 69% figure as the share of PASS events detected but given the wrong class.
- The relative-position explanation for DRIVE and TACKLE gains is labelled as untested.
- The data-efficiency curve is read for its trend only, because a second B3 run differed by up to 0.009 on a fold.

## Consequences

- `10_writing/latex/sections/04_results_diagnostics.tex` is overwritten with the same body (minus the first two lines), replacing the old "scale dominance" and fold-0 "0.1121 to 0.1497" framing.
- The `main_edu.tex` chapter heading was changed from "EMPIRICAL RESULTS AND DIAGNOSTIC ANALYSIS" to "RESULTS AND ANALYSIS" to match the Overleaf chapter.
- Amended 2026-11-09: the robustness section now has a "Second Training Run" subsection stating both fixes of the 2026-11-01 retrain (train-only z-score normalization of state and relation inputs, and unified 5 fps video features), the run-2 per-fold table, an old-vs-new bar chart and the branch-share table (old shares labelled as not re-derived). It states that the probes use run-1 models and the 9-match experiment uses normalized inputs. Chapter now has 9 figures and 9 tables.
