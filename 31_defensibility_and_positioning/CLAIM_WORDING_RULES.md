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
