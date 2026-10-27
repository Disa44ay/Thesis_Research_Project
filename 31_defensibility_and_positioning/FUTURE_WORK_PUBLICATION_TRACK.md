---
type: plan
status: deferred-past-thesis
release: "Release 07"
updated: 2026-10-14
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Future / post-thesis (publication-track)'"
  - "claude/LITERATURE_NOVELTY_POSITIONING_2026-10-06.md, next steps"
related:
  - "[[11_publication/PUBLICATION_STATUS]]"
  - "[[14_decisions/2026-10-01 - Thesis Scope Cuts]]"
  - "[[31_defensibility_and_positioning/OPEN_ITEMS]]"
---

# Future work — publication track (not in the thesis scope)

Target from the 2026-09-13 feasibility critique: a workshop paper
(CVsports / MMSports style), next realistic deadline around March 2027.

1. **Phase 4 ablations** as flag combinations on the existing config-driven
   model: remove velocity, team relation, relation features, visual branch,
   game-state branch.
2. **Fold design**: move toward 9-fold leave-one-match-out, or a larger dataset
   if one appears, for a tighter variance estimate.
3. **Seeds**: several seeds per variant per fold.
4. **Literature-matched head-to-head**: a FAANTRA-style visual model trained on
   the same SoccerTrack v2 windows, folds and metric (the only valid
   comparison).
5. **132831 video-only carve-out** (B0/B1 only): its video timing is ordinary
   per Gate E and its BAS has the standard schema; only its GSR is contaminated.
   Needs a code carve-out and one dry run. Not implemented.
6. **Narrative choice**: a B5 > B1 positive result or an honest B5 ≤ B1
   negative result — both reportable per the Phase 4 design.
7. **Revisit the 10x class-weight cap** if multiple runs become affordable.
8. **Literature-note proposals**: test-time ablation, stronger frozen backbone,
   error by time-to-event.
