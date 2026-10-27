---
type: literature-positioning
status: current
release: "Release 07"
date: "2026-10-05/06"
evidence: "SECONDARY; external numbers UNVERIFIED"
sources:
  - "claude/LITERATURE_NOVELTY_POSITIONING_2026-10-06.md (summary of Literature_Survey_BAA_GameState_2026-10-06.pdf, 31 pp, 67 entries; PDF not in the Project)"
  - "Project memory overview.md, 'Prior work built directly on SoccerTrack v2' (2026-10-01)"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §2"
related:
  - "[[19_verification/PHASE_3_NOVELTY_LOCK]]"
  - "[[04_literature/LITERATURE_FINDINGS]]"
  - "[[04_literature/sources/SOURCE - FAANTRA 2025]]"
  - "[[04_literature/sources/SOURCE - Ochin Game State Action Detection 2025]]"
  - "[[04_literature/sources/SOURCE - FOOTPASS 2025]]"
  - "[[04_literature/sources/SOURCE - SoccerTrack v2 2025]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# Literature gap and novelty, October 2026

## Search scope

Searches 5–6 Oct 2026; three QA passes; 65 of 71 raw entries needed
corrections. **Not searched directly:** IEEE Xplore, MIT Sloan, ECML-PKDD
MLSA, Google Scholar.

## Gap found

No paper found compares video-only, tracked-state-only, fused and
relation-aware models for football action **anticipation** (class and time in
an unseen interval) under one shared network and grouped CV. Use "to our
knowledge".

## Nearest work

| Work | What it does | Why it is not this thesis |
|---|---|---|
| FAANTRA (CVPRW 2025) | defines football BAA; video only | no game state |
| SoccerNet 2026 BAA challenge | 30 s / 5 s / 10 classes | 5 of 9 teams' reports reviewed, all video (one adds VLM context); 4 have no report |
| Ochin et al. (ICPRAM 2025; Beyond Pixels; FOOTPASS) | state helps **spotting** observable actions | spotting, not anticipation |
| SoccerNet-GAR | tracking beats video for recognition (77.8 vs 60.9, unverified) | so "state beats video" is not new by itself |
| Honda CVPRW 2022 | trajectory vs trajectory + video | no video-only arm, proprietary data; video added +13.5 top-1 — opposite of our B3 vs B2 |
| FutureFoul | video + estimated positions, foul anticipation 1 s ahead | different task |
| GenTac | tracking-only 5 s event anticipation | no video arm |

## On SoccerTrack v2 itself (checked 2026-10-01)

Only one prior work found on it: GTATrack (arXiv 2602.00484), the winning
player-tracking entry of the SoccerTrack Challenge 2025 (HOTA). No paper used
SoccerTrack v2 for GSR or any action task. The thesis is likely among the first
to use it for BAA with game state.

## Claims the evidence supports

- A. Protocol claim: first controlled B1–B5 comparison for BAA (medium
  confidence; hedge).
- B. State-only matches video + state (0.1350 vs 0.1334); frozen ResNet-18
  video adds nothing measurable (trend, p ≥ 0.125).
- C. Relations give no overall gain at ~1.5M parameters; DRIVE and TACKLE gain;
  sparsity link not significant.
- D. The B3 data curve had not flattened.

## Open in the literature record

Cabado et al. and Goka (Sensors 2023) details unverified; Seq2Event full text
not read; FAANTRA page range differs between sources. The anticipation vs
spotting sentence for the related-work section is still required
([[19_verification/PHASE_3_NOVELTY_LOCK]]).
