---
type: validation-record
status: complete-8-match-set
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §2 (Parts J, K, L, M, N)"
  - "claude/V12_TRACK_README.md (follow-up Part B)"
related:
  - "[[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]]"
  - "[[14_decisions/2026-09-24 - D9 Clean Data Before N3]]"
  - "[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]"
---

# Off-pitch, roster and speed checks (Parts J–N)

All on the 16 usable halves of the 8-match set, real output, 2026-09-24.
These numbers were **not recomputed** for the 9-match set after 132877 was
released; cite them as 8-match figures.

## Coordinates

Pitch metres, centre origin, ±52.5 × ±34 m, on a 1.05 × 0.68 m grid. One grid
step in 1/25 s is at least 17 m/s, so frame-to-frame speed is meaningless;
speed is measured over 1 s (25 frames). Only `player` and `goalkeeper` roles
kept; referees dropped. 98.71 % of frames have exactly 22 players.

## Part J — off-pitch pattern

- 0.134 to 1.215 % of present cells are outside by more than one grid cell;
  0.002 to 0.14 % are more than 5 m outside.
- Frames with a single outside player are 1.4 to 3.1 times more frequent near
  THROW IN / OUT / FREE KICK events; median episode 1.3 to 2.7 s.
- 117092 has far fewer outside cells (0.13–0.19 %); reason **Unknown**.
- An earlier "0.09 to 0.94 %" figure from the checks notebook disagrees with
  this range, likely a different denominator; **Requires confirmation**.

## Part K — who is outside

210,674 outside cells; only 311 (all 128058 H2) belong to a team with more
than 11 present. The rest are real on-field players. Goalkeepers are 19.3 % of
outside cells. BAS and GSR share one player-id space (543 of 544 event players
found).

## Part L — last check before adopting R4

R4 masks 0.002 to 0.140 % of present cells per half. Distance beyond the line
for all outside cells: ≤2 m 35.5 %, 2–3 m 35.3 %, 3–5 m 20.1 %, >5 m 9.0 %.
Goalkeepers sit mostly 2 to 5 m beyond the goal line (cause **Not yet
validated**; goal-line projection bias is one candidate). The only "team over
11" episode: 128058 H2, ~8 s, three players at the touchline (likely
substitutes, **Not yet validated**). Only one 1–3-frame episode in all halves:
no flicker. R4 adopted.

## Part M — team gaps

Only 117092 has frames where a team has ≤8 players present: 209 frames
(H1 frame 0 with one team empty; H2 frames 24096–24232 and 36015–36085).
All frames labelled, so these are missing player annotations. Hypothesis
(**Not yet validated**): substitutions around the 61st minute. Expected effect
on N3: none (presence mask).

## Part N — speed jumps

Max 1-s speed 10.52 m/s; zero pairs above 12 m/s in any usable half; 34 pairs
above 10 m/s; p99.9 between 7.47 and 8.40 m/s. The speed-outlier category is
empty in this data. Limit: cannot see an identity swap between two close
players. This 12 m/s ceiling later became test T1 in
[[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]], where 132831 failed it.
