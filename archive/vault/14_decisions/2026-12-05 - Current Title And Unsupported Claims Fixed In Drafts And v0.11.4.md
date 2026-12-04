---
type: decision
status: decided
date: "2026-12-05"
decided_by: "researcher (approved the correction and publication in chat), main agent (verification and wording)"
evidence: VERIFIED
sources:
  - "10_writing/overleaf_report/chapters/03_methodology.tex (data, audit, cleaning, protocol, inputs, training)"
  - "10_writing/overleaf_report/chapters/04_results.tex (player removal)"
  - "10_writing/overleaf_report/back_matter/02_appendix.tex (player-removal values)"
  - "10_writing/overleaf_report/front_matter/09_abstract.tex"
related:
  - "[[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]]"
  - "[[14_decisions/2026-12-05 - Retired Wording Removed From Drafts And v0.11.3]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# Decision: current title and unsupported claims fixed in the drafts, published as v0.11.4

## Decision

Statements in the live drafts are replaced with what the thesis report states.

| Draft said | Report states |
|---|---|
| "State Over Pixels?" title | Title of 2026-11-11: Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions |
| 16 frames (1.06 s), 0.5 to 1.5 s ahead | 30 s of history, every ball action in the next 5 s |
| Zero offset verified on 14 of 18 halves by homography projection | Start offset about 1 s in 14 of 20 halves, aligned per half; a box-sharpness check on two halves peaks at zero shift; two night halves look misaligned |
| Rule R4 clamping to the pitch, removing teleportation | Cells more than 5 m off the pitch or teams over 11 players are masked; flagged windows dropped |
| Match 132877 half 1 quarantined | Match 132877 is used. Match 132831 is excluded (swapped calibration keypoints) |
| Gaussian noise dose-response with a knee near sigma 0.35 | A growing share of players is removed at test time. Figure 2 always showed this test |
| ResNet-18 with temporal average pooling | Frozen ResNet-18 features, then one linear layer per time step |
| Features released officially with SoccerTrack v2 | Features were extracted once and stored |
| Multi-camera video | Fixed-camera 4K panoramic video |
| Latency, bandwidth and deployment claims | Not measured. No deployment claim |

Also: the poster no longer names a conference track, the peer review checklist boxes that were not checked are unticked, "Wilcoxon p = 0.0191" is corrected to a paired t-test, the visualizer says it is an illustration, and a broken title command in `12_defense/defense_presentation.tex` is fixed.

Publish as `v0.11.4`. Existing tags are not moved.

## Correction to the v0.11.3 note

[[14_decisions/2026-12-05 - Retired Wording Removed From Drafts And v0.11.3]] lists "4K video" as unsupported. That was wrong: the report says the dataset is 4K panoramic video. This note supersedes that note's open list.

## Left unchanged

- The thesis report in `10_writing/overleaf_report/`.
- Decision notes, dated audits, result and failure records, `CLAIM_WORDING_RULES.md`, `LIMITATIONS_REGISTER.md`, `OPEN_ITEMS.md`, `CURRENT_STATE.md` (never edited).
- Commit `325bd4c5`, the lock SHA and "Gate E": vault facts, not checked here.

## Known open issues

- The drafts were searched for the claims above. They were not read line by line, so other unsupported statements may remain. The thesis report is the only text to defend from.
- Status wording such as "locked" and the venue list in the status files were not reviewed.
- The edited LaTeX drafts were not compiled. The local MiKTeX lacks `subcaption.sty` and `setspace.sty`.
