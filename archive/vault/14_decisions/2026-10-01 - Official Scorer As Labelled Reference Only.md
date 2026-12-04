---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Official FAANTRA eval-kit feasibility check' and official scorer section"
related:
  - "[[28_model_training/EVALUATION_PROTOCOL]]"
  - "[[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]]"
  - "[[04_literature/sources/SOURCE - FAANTRA 2025]]"
---

# Decision: Run the official SoccerNet scorer, report it as reference only

## Decision

Score all trained checkpoints with the real `SoccerNet.Evaluation.ActionSpotting.average_mAP()` (SoccerNet 0.1.62), tolerances converted via seconds to the 5 Hz grid (deltas 5–25 = 1–5 s). Report as 'official-protocol score, SoccerTrack v2 data', never as a head-to-head with FAANTRA's published number.

## Reasoning

The researcher wanted a fair comparison with FAANTRA. Reading FAANTRA's repository showed the class set matches and the scorer can be reused, but the data differ in domain and scale, so their number and ours are not comparable whatever the code.

## Alternatives considered

- Copy FAANTRA's 6.25 Hz frame tolerances directly — rejected (wrong in seconds).
- Claim a head-to-head — rejected.
- Train a FAANTRA-style model on our folds — the only valid comparison; deferred to the publication track.

## Consequences

- Two scorers that disagree on the B1/B3/B4/B5 order; every claim names its scorer.
