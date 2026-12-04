---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (locked)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 build strategy (2)"
  - "Project memory areas/v12_track.md (pilot VRAM)"
related:
  - "[[28_model_training/N3_TIMING_PILOT]]"
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# Decision: Keep model capacity small for every variant

## Decision

Do not use the A100's spare memory to scale models up. Trained variants have 1.35–1.59M parameters.

## Reasoning

The B1 pilot used 301.6 MB of 80 GB: compute was never the limit, data was (9,928 windows, 27 HEADER events — small next to the ~22,900 FAANTRA clips quoted in project memory; note that LIMITATIONS calls FAANTRA's training size Unknown, so that figure Requires confirmation). Larger models on this data mostly add overfitting risk.

## Alternatives considered

- Scale capacity with available GPU — rejected.

## Consequences

- Findings are scoped to this capacity regime: 'relations did not help at this model scale'.
