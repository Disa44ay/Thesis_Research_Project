---
type: decision
status: decided
date: "2026-12-05"
decided_by: "researcher (approved the removal, the B5 value and publication in chat), main agent (wording and verification)"
evidence: VERIFIED
sources:
  - "31_defensibility_and_positioning/CLAIM_WORDING_RULES.md"
  - "10_writing/overleaf_report/chapters/01_introduction.tex (research questions)"
  - "10_writing/overleaf_report/chapters/04_results.tex"
  - "10_writing/overleaf_report/chapters/05_conclusion.tex (limitations)"
  - "29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md"
related:
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
  - "[[29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08]]"
  - "[[14_decisions/2026-12-04 - Dropout Claim Corrected In Drafts And v0.11.2]]"
---

# Decision: retired wording removed from the live drafts, published as v0.11.3

## Decision

1. Wording that the claim rules retire is removed from the live drafts and replaced with claim-rule sentences or text from the thesis report: scale dominance as an established cause, "462 dyads" and "1,848", frame-order or temporal "shuffle", "more than 95%", "2-layer GNN" (B5 is described as attention), the 22-player and 88-dimension game-state description (the report uses four values per player slot, up to 35 slots), "visual redundancy", and the Wilcoxon p = 0.0195 value, which the report does not give.
2. Design guidelines and recommendations are replaced by the report's five limitations, or deleted. The report makes no recommendations.
3. The B5 nine-match mean is 0.1409 in the live drafts (table mean 0.14094). The researcher confirmed this, which settles the 0.1409 vs 0.1410 difference left open in the v0.11.2 note.
4. Related corrections made on the way:
   - "Master's" thesis or defence is now "B.Sc.".
   - The research questions in the edited drafts match the report.
   - A "multi-seed checks" statement in the peer review simulation is removed. Each model was trained once per fold.
   - The B4 remove-video bar in Figure 1 now has the -0.4% height set in v0.11.1.
   - `12_defense/anticipation_visualizer.html` now says its confidence bars and numbers are made up for illustration.
5. Publish as `v0.11.3`. Existing tags are not moved.

## Files changed

`12_defense/` (rehearsal script, slides blueprint, both slide decks, cheat sheet, examiner playbook, pocket card, status, simulator, visualizer); `11_publication/` (conference paper, poster, peer review, publication status, announcement posts); `10_writing/` (thesis reader, advisor memo, status file, older LaTeX draft `latex/main.tex` and `latex/sections/05_discussion_conclusion.tex`, Figure 1 in both copies, two figure scripts); `24_publication_positioning/RESEARCH_POSITIONING.md`; `31_defensibility_and_positioning/DEFENSIBILITY_VERDICT.md`; `START_HERE.md`.

The thesis report in `10_writing/overleaf_report/` is not changed.

This supersedes the "Known open issues" list of [[14_decisions/2026-12-04 - Dropout Claim Corrected In Drafts And v0.11.2]].

## Left unchanged

- Decision notes, dated audits and reviews, `32_provenance_and_governance/`, `29_results_and_evidence/`, `30_failures_and_fixes/`, `CLAIM_WORDING_RULES.md`: dated records or sources that name the old wording or the 0.1410 value as history.
- `CURRENT_STATE.md`: never edited. It still states old figures and wording.
- `10_writing/LATEX_COMPILATION_AUDIT.md` and `WALKTHROUGH_2026-11-01.docx`: dated records.
- The history note at the top of `11_publication/ACADEMIC_ANNOUNCEMENT_POSTS.md`.

## Known open issues, not fixed here

Do not use the defence or publication drafts as they stand.

- **Title.** Many drafts, including `START_HERE.md`, the poster, the thesis reader, the conference paper and the decks, still carry the 2026-11-08 title. The current title is set in [[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]].
- **Synchronisation.** "0.0 s offset across 14 of 18 halves" or "sub-second alignment verified" remains in the thesis reader, conference paper, peer review, cheat sheet, rehearsal script, slides blueprint, both decks, examiner playbook, simulator and visualizer. The 2026-11-08 decision supports zero offset only as a pixel check on the two test halves.
- **Window and horizon.** "T = 16 frames (1.06 s)" and "0.5 to 1.5 s ahead" remain in some drafts. The report uses 30 s of history and predicts the next 5 s.
- **Unsupported engineering claims** in the defence drafts and thesis reader: 4K video, latency and bandwidth figures, "teleportation" spikes, match quarantine, and deployment claims in the examiner playbook.
- **Peer review simulation:** says the video features were "released officially with SoccerTrack v2", which the report does not support, and has checklist items ticked that were not checked.
- The visualizer's numbers are made up and are now labelled so.
- **Video branch.** Some drafts say ResNet-18 features are temporally average-pooled. The report says the video branch is one linear layer per time step.
- The edited LaTeX drafts were not compiled. The local MiKTeX lacks `subcaption.sty` and `setspace.sty`, and nothing was installed.
