Source: GTATrack, 2026

Jian, Rong-Lin et al. "GTATrack: Winner Solution to SoccerTrack 2025 with
Deep-EIoU and Global Tracklet Association." arXiv:2602.00484, submitted
31 January 2026 (cs.CV, cs.MM). Presented at the MMSports '25 workshop,
Dublin, Ireland, 27-28 October 2025. Code: github.com/ron941/GTATrack-STC2025.

Verified claims at 2026-10-28 (web search, not the full PDF read)

1.  Winning solution to the SoccerTrack Challenge 2025 (STC2025), the
    official challenge run by the SoccerTrack v2 dataset's own creators.
2.  Reports a winning HOTA of 0.60 and reduces false positives to 982.
3.  Two-stage framework: Deep-EIoU (a motion-agnostic online tracker using
    iterative bounding-box expansion and deep ReID features, bypassing
    motion prediction) followed by GTA-Link as a global post-processing
    step.
4.  Targets fixed fisheye cameras and the strong pitch-wide scale variation
    they create.
5.  Addresses multi-object tracking (HOTA) only — no Game State
    Reconstruction, Ball Action Spotting, or Ball Action Anticipation task.

Project implication

This is, as far as this vault's literature review has found, the only other
published work using the SoccerTrack v2 dataset at all. It only addresses
tracking, not GSR or BAA/BAS. This is the direct evidence behind this
project's novelty claim (likely the first SoccerTrack-v2 work combining
game-state fusion with short-horizon Ball Action Anticipation) — cite this
note, not an unsourced assertion, when making that claim.

Provenance note: this citation reached this vault via the
`claude_sync/` Desktop-Project bridge
([[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]), not from
this vault's own literature-search pipeline. The claim that it is "the only
other paper using SoccerTrack v2" is REPORTED from that source, not
independently re-searched exhaustively by this session — it is plausible
(this vault's own `04_literature/` has not surfaced a competing claim) but
not proven by exhaustive search.

------------------------------------------------------------------------
