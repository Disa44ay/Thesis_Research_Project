---
type: decision
status: decided
date: "2026-09-24"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §4 D4"
  - "Project memory areas/v12_track.md"
related:
  - "[[27_data_pipeline_execution/BALL_AND_MOT_COMPONENTS]]"
---

# Decision: D4 — Exclude the ball track from all model inputs

## Decision

Game-state models use players only. The ball track is a diagnostic, never an input.

## Reasoning

The ball is interpolated between annotated events, so at the end of an observation window it points at the next event: a label leak.

## Alternatives considered

- Ball as input — rejected (leak).
- Last annotated ball position before the window end plus time since — possible later ablation, outside the main matrix.

## Consequences

- No leak through the ball; the anticipation task stays honest.
