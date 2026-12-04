---
type: decision
status: decided
date: "2026-12-04"
decided_by: "researcher (approved the correction and publication in chat), main agent (verification and packaging)"
evidence: VERIFIED
sources:
  - "29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md"
  - "10_writing/overleaf_report/chapters/04_results.tex"
  - "Reports_Docs_Briefs/n3_train.py (outside the repository), GraphRelationEncoder"
related:
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
  - "[[29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08]]"
  - "[[14_decisions/2026-12-04 - B4 Remove Video Probe Corrected And v0.11.1]]"
---

# Decision: dropout claim corrected in the portal and drafts, published as v0.11.2

## Decision

1. Every live use of "0.1121 to 0.1497" is replaced by the nine-match result, worded as in [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]: 0.1229 to 0.1374 mAP10, 8 of 9 held-out matches, paired t p = 0.028, exact Wilcoxon p = 0.055, to the level of B3 and B5 and not above. 0.1121 and 0.1497 are both one-fold values.
2. The "+33.5%" figure, the "generalization gap shrinks" claim and the mechanism explanations attached to the dropout result are removed. The mechanism is not isolated.
3. B0 mAP9 is 0.0752, not 0.0712.
4. Figure 3 now uses nine-match values for all four bars. B5 is 0.1409. The dropout error bar in the plotting script is 0.0180, the population standard deviation of the nine per-match values, not 0.0085.
5. `MASTER_PORTAL.html`: current title; the one-fold row (with its unsupported 0.0084 spread) is replaced by a note under the table; B5 is described as attention, which the training code shows is a single self-attention layer; the "remove input" and "replace with nearby window's input" columns are named for what was done; the GSR offset statement is limited to the two test halves; "Master's thesis" is now "B.Sc. thesis".
6. Publish as `v0.11.2`. Existing tags are not moved.

## Left unchanged

- Decision notes, dated audits and reviews, `32_provenance_and_governance/`, `29_results_and_evidence/`, `CLAIM_WORDING_RULES.md`: dated records or sources that name the old figure as history.
- `KNOWLEDGE_GRAPH.md`: the node "Fold-0: 0.1121 to 0.1497" is labelled as fold 0.
- `CURRENT_STATE.md`: never edited. It still states the old figure.
- `10_writing/LATEX_COMPILATION_AUDIT.md`: dated audit.
- `WALKTHROUGH_2026-11-01.docx`: dated record, still states 0.1121 and 0.1497.
- B5 nine-match mean: `29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md` and the thesis report give 0.1409. `29_results_and_evidence/RQ2_ANSWER.md`, `29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md`, `CURRENT_STATE.md` and the defence slides and notes give 0.1410. Only Figure 3 and its script were set to 0.1409, following the newer note. The rest are unchanged until the researcher confirms.

## Known open issues, not fixed here

- The defence slides, rehearsal script, simulator, poster and thesis reader still give "branch dropout p of 0.4 or more" or similar graph-pruning advice as a guideline.
- Some defence answers, for example in `12_defense/EXAMINER_QA_PLAYBOOK.md` and `12_defense/DEFENSE_COCKPIT_CHEAT_SHEET.md`, still assert "scale dominance" next to the new sentence that the mechanism is not isolated. Do not rehearse from them as they stand.
- `10_writing/thesis_reader.html` still calls itself a "Master's Thesis Monograph" in its page title.
- Other wording that the claim rules retire is still present in drafts, defence material, positioning notes, `START_HERE.md`, `10_writing/thesis_reader.html` and `12_defense/anticipation_visualizer.html`: "scale dominance", "462 dyads", frame-order or temporal "shuffle", "more than 95%", "2-layer GNN".
- `11_publication/ACADEMIC_ANNOUNCEMENT_POSTS.md` still speaks of video "frame order". Do not post it as it stands.
- `10_writing/latex/sections/05_discussion_conclusion.tex` has a guideline on "temporal permutation ablations" that has not been checked.
- The edited LaTeX drafts (`10_writing/latex/main.tex`, `11_publication/conference_paper.tex`, `12_defense/defense_presentation.tex`) were not compiled.
