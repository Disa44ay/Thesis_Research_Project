---
type: decision
status: decided
date: "2026-09-30"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "Project memory overview.md, scope conclusion locked 2026-09-30"
related:
  - "[[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]"
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
---

# Decision: All six variants B0–B5 are required for the thesis

## Decision

No variant is dropped for the 10-day timeline.

## Reasoning

RQ1 needs B1, B2 and B3 (Objective 2 names all three; without B2 the claim would be 'adding state helped' rather than 'state alone carries signal'). RQ2 needs B4 specifically: B4 and B5 carry the same information in different structure, which is the controlled pair Objective 3 asks for; B3 vs B5 alone would mix 'more information' with 'better modelling'. B0 is nearly free.

## Alternatives considered

- Drop B2 or B4 to save time — rejected (weakens RQ1 / breaks RQ2's control).

## Consequences

- Engineering time, not compute, became the main risk.
