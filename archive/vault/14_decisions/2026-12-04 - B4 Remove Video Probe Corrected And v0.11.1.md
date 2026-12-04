---
type: decision
status: decided
date: "2026-12-04"
decided_by: "researcher (approved the fix and publication in chat), main agent (verification and packaging)"
evidence: VERIFIED
sources:
  - "Drive ablation_summary.csv, id 1KAgZbtSHSf9wsVQURHVLSrT4a7zmii-P (map_10class, folds 0 to 4)"
related:
  - "[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]"
  - "[[14_decisions/2026-12-04 - Dead Links Marked And Result Notes Backlinked]]"
---

# Decision: B4 remove-video probe corrected, published as v0.11.1

## Decision

1. B4 "remove video" is -0.4%, not -0.3%. The documented method (percentage change between five-fold means) gives -0.355%. That method reproduces the other 13 probe cells. The conclusion that B4 barely reacts to video is unchanged.
2. Publish this and the link fixes as `v0.11.1`. Existing tags are not moved.

## Updated

`10_writing/overleaf_report/chapters/04_results.tex`, `10_writing/latex/sections/04_results_diagnostics.tex`, `29_results_and_evidence/CAUSAL_ABLATION_PROBES.md`, `29_results_and_evidence/RQ2_ANSWER.md`, `10_writing/scripts/generate_thesis_figures.py`, `MASTER_PORTAL.html`.

## Left unchanged

- `AUDIT_TIMELINE_2026-11-01.md` and `WALKTHROUGH_2026-11-01.docx`: dated records of what was said then.
- PDFs and figure images exported before this change, including `Thesis.pdf` outside the repository.

## Known open issues, not fixed here

- `MASTER_PORTAL.html` shows 0.1497 for B4 with branch dropout as a mean mAP10 with a spread of 0.0084. The sources give 0.1497 for fold 0 only ([[14_decisions/2026-11-08 - Final Title And Research Questions]]). The nine-match mean is 0.1374 ([[29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08]]). No source was found for 0.0084.
- `MASTER_PORTAL.html` gives B0 mAP9 as 0.0712. The thesis report gives 0.0752.
- The 0.1121 to 0.1497 dropout figure also appears in drafts under `10_writing/`, `11_publication/` and `31_defensibility_and_positioning/`. [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]] says not to quote it.

The dropout figure and B0 mAP9 items were fixed later: [[14_decisions/2026-12-04 - Dropout Claim Corrected In Drafts And v0.11.2]].
