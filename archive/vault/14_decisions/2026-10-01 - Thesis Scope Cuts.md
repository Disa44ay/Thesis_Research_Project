---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (locked)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 build strategy (5), (6), (7)"
related:
  - "[[31_defensibility_and_positioning/FUTURE_WORK_PUBLICATION_TRACK]]"
  - "[[20_system_architecture/DEPLOYMENT_ARCHITECTURE]]"
---

# Decision: Thesis scope cuts: dual mAP, no ablations, demo one variant

## Decision

(a) Compute mAP with and without HEADER from the same model. (b) Drop the Phase 4 'required ablations' from the thesis. (c) Scope Objective 5's FastAPI demo to one variant (strongest; likely B5, fallback B3).

## Reasoning

(a) keeps the D6 fallback alive at near-zero cost now that HEADER is 27, not the 35 Phase 4 assumed. (b) ablations fall out as flag combinations later. (c) the objective asks for a small end-to-end system, not six deployments.

## Alternatives considered

- Run ablations now — rejected (10-day budget).

## Consequences

- Ablations listed as publication-track work.
- Whether the demo was built is not recorded in any source read for Release 07 (Unknown).
