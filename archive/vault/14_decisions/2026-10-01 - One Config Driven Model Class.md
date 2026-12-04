---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (locked)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 build strategy (1)"
related:
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
  - "[[14_decisions/2026-10-01 - Thesis Scope Cuts]]"
---

# Decision: One config-driven model class for B1–B5

## Decision

One model class with flags `use_visual`, `use_state`, `use_relations`, `relation_mode` (flat | graph), sharing the temporal encoder and query decoder built for B1.

## Reasoning

Keeps the comparison controlled on inputs; the same code extends to later ablations by flag changes rather than rebuilds.

## Alternatives considered

- Five separate scripts — rejected (drift between variants, rebuild cost).

## Consequences

- Phase 4 ablations become flag combinations later at low cost.
