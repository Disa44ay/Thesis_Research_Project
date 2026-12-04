---
type: decision
status: decided
date: "2026-11-11"
decided_by: "researcher (title option 1, framing goals), main agent (wording)"
evidence: VERIFIED
sources:
  - "arXiv 2511.12606 v3, Karki et al., Pixels or Positions? Benchmarking Modalities in Group Activity Recognition (abstract and HTML full text read 2026-11-11)"
  - "31_defensibility_and_positioning/LITERATURE_GAP_2026-10.md (SoccerNet-GAR, Honda CVPRW 2022 rows)"
related:
  - "[[14_decisions/2026-11-08 - Final Title And Research Questions]]"
---

# Decision: title changed, and the thesis framed around anticipation

## Decision

New title: **Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions**. Supersedes the 2026-11-08 title ("State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football"). The research questions and all results are unchanged.

## Why

Karki et al. (arXiv 2511.12606, SoccerNet group) show on 64 World Cup 2022 matches that a tracking model beats video for recognising group activities (77.8% vs 60.9% balanced accuracy, GIN with role-based edges vs fine-tuned VideoMAEv2-B). Windows are centred on the event; the two inputs are never fused (fusion is their future work). The thesis now presents this as the starting point and states what it adds: anticipation (the event lies after the window), fusion of both inputs, probes of what the fused model uses, and the data audit.

## Changes made (Overleaf package and latex mirror)

- `preamble/00_details.tex` and `latex/main_edu.tex`: new title.
- `references.bib`: `karki2025pixels` (authors, title and arXiv id checked against arxiv.org/abs/2511.12606).
- Abstract: opens with the recognition result and the two open questions; "the fused model therefore uses video as general context".
- Chapter 1: background cites Karki and explains the new title; motivation and RQ lead-ins no longer tie the RQs to title parts; novelty paragraph lists Karki, Ochin and SoccerTrack v2 as recognition/detection/spotting work on visible events, then the anticipation contributions.
- Chapter 2: new Section 2.3 on Karki et al.; "first ten" becomes "first eleven"; gap table gains a row and the thesis row reads "Anticipation, inputs fused and probed"; gap sentence scoped to the works in the table.
- Chapter 4: B2 > B1 linked to the recognition result; RQ3 links encoding sensitivity to Karki's role-edge result.

## Claim limits kept

- No claim that fusion is harder or that this work outranks Karki et al.
- "Open questions", not "never tested": Honda et al. (CVPRW 2022) fused trajectories and video for a prediction task, so an absolute novelty claim would be unsafe. The gap sentence is scoped to the works in Table 2.x.
- Our B2 > B1 is described as the same ordering, not a significant result.

## Not updated (repeat the old title)

17 vault notes, `Work/brief.txt`, both presentation scripts, `Work/draft.txt`, the master walkthrough HTML/PDF, `Work/RESEARCH_FRAMING_CRITIQUE_AND_DEFENSE.md`, `Work/publication/possibilieties_ranking_and_verdict.md`. The brief and scripts are to be updated with the presentation rework. The literature timeline figure (ch02_fig01) does not show the Karki paper. `CURRENT_STATE.md` is protected and still shows the old title.

## Amendment 2026-11-13

Karki et al. is now cited as published in the CVPR 2026 Workshops (CVsports), pp. 9998-10008, instead of arXiv 2511.12606. The published PDF reports the same 77.8% vs 60.9% and the same edge-type results used here; only the abstract on the CVF web page shows 70.4% vs 56.8%. See [[14_decisions/2026-11-12 - Defense Deck Style And Speaker Plan]].
