---
type: rule
status: active
release: "Release 07"
updated: 2026-10-14
sources:
  - "claude/LITERATURE_NOVELTY_POSITIONING_2026-10-06.md, 'Avoid'"
  - "claude/LIMITATIONS_2026-10-04.md"
  - "claude/GOVERNANCE_RESOLUTION_2026-10-06.md H-4"
related:
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[00_project_governance/PROJECT_RULES]]"
---

# Claim wording rules

Applies to the thesis, any paper draft, slides, LinkedIn posts and AI-written
text about this project.

## Always

- Say "a consistent trend across folds", "directional", "not statistically
  significant at n = 5".
- Name the scorer for any ranking or per-class claim: "main protocol" or
  "official FAANTRA-protocol scorer (fold-mean / pooled)".
- Scope relation findings: "at this model scale (~1.5M parameters)".
- Use "to our knowledge" for the novelty claim.
- Cite commit hashes, not tag names, for the dataset.
- Report mAP9 next to mAP10.

## Never

| Avoid | Use instead |
|---|---|
| "outperforms", "significantly better", "clearly beats" | "ahead on 4 of 5 folds, not significant" |
| "state is sufficient", "video is useless" | "frozen ResNet-18 video adds nothing measurable on top of state here" |
| "relations do not help" / "relations hurt" | "no overall gain at this model scale; DRIVE and TACKLE gain under both scorers" |
| "relations hurt PASS" | "PASS falls under the main protocol; B4 rises under the official scorer" |
| "state of the art", "better than FAANTRA" | "official-protocol score on SoccerTrack v2, reference only" |
| quoting leaderboard numbers (24.08, 17.91, 16.76, 18.05) next to ours | do not compare |
| "the motivation is supported", "B4 actively hurt" (workbook text) | the wording above |
| "fully verified, zero unresolved mismatches" | name what was checked against which file |

## Evidence labels in this vault

VERIFIED (primary file read), SECONDARY (recorded from run output in a
document), HYPOTHESIS, UNKNOWN, SUPERSEDED — consistent with
[[00_project_governance/PROJECT_RULES]] rule 5.

---

## Post-Diagnostic Reframing Additions (Release 08 - 2026-11-06)

*Corrected 2026-11-08: the original three lines here claimed ">95% of dynamic anticipatory momentum" (no source found), "driven by relational scale dominance (462 dyads swamping 22 coordinates)" (mechanism not isolated per [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]; real relation size is 595 pairs × 3 = 1,785 dims) and an unqualified dropout "recovery" (fold 0 only). See [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]].*

* **On Modality Contributions (corrected 2026-11-08):** the "shuffle" ablation swaps an input with another window's, not frame order. Say: *"Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state."* Never say "frame order", "temporal shuffle" or a percentage share of "momentum".
* **On Relational Inductive Biases:** Say: *"The 5-fold ceiling is $p = 0.0625$; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 ($t$-test $p = 0.0191$) and than B5 ($p = 0.0119$); B3 vs B5 is not significant. The mechanism is not isolated."* Relational scale may be named as a candidate explanation only.
* **On Regularization (updated 2026-11-08):** Say: *"Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above."* Do not quote 0.1121 → 0.1497 as the headline (single screening fold, rate chosen on it).
