---
type: decision
status: decided
date: "2026-09-24"
release: "Release 07"
decided_by: "researcher (conditional on Part L)"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §4 D5, Part L"
related:
  - "[[27_data_pipeline_execution/OFF_PITCH_ROSTER_SPEED_CHECKS]]"
  - "[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]"
---

# Decision: D5 — Off-pitch masking rule R4

## Decision

Mask a player cell if it is more than 5 m outside the pitch or its team has more than 11 players present in that frame; keep every other outside cell. Adopted after the last check (Part L) found no problem.

## Reasoning

Part K showed outside cells are real on-field players (throw-ins, corners, goal-line), so a count rule would mask real players. R4 masks 0.002–0.140 % of present cells per half and uses only the current frame (no clock dependence, no future information).

## Alternatives considered

- R1 far-only, R2 count rule, R3 either — R2/R3 rejected (mask real players).
- Guess the taker by proximity — rejected (no ground truth).
- Clamp to the line — rejected.

## Consequences

- Implemented as FAR and EXTRA cell flags in D9.
