---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (locked)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'N3 feature-engineering specs'"
  - "Project memory areas/v12_track.md, N3_Prep"
related:
  - "[[28_model_training/N3_PREP]]"
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
---

# Decision: Velocity and B4/B5 relation feature spec

## Decision

Velocity uses D9's lag (25 frames) so 'velocity' and 'speed' never disagree. B4: pad every half to S_MAX = 35 slots → C(35,2) = 595 pairs × 3 scalars (distance, same-team, relative speed) = 1,785 dims, with a `pair_valid` mask, projected down before fusion. B5: native per-half variable slots into a graph encoder, no padding.

## Reasoning

Phase 4 referenced these features but never defined them; N3_Prep hit the gap. S_MAX was confirmed by a sweep of all 18 halves with an assert (132877 H2 = 35), after earlier 22/23-slot assumptions proved wrong from one sample.

## Alternatives considered

- Fixed 22 slots — rejected (substitutes create more slots).

## Consequences

- B4 has the largest input and the most parameters (1,587,535).
- Lesson recorded: check the full set before locking a number.
