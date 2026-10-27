---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (locked)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 build strategy (4)"
related:
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# Decision: Build and train in RQ order: B0 → B1 → B2 → B3 → B4 → B5

## Decision

Train in RQ-dependency order, not numeric convenience.

## Reasoning

RQ1 is fully answerable once B1–B3 exist; B5 (graph/attention) was the highest engineering risk. This order secured RQ1 before spending time on RQ2's hardest part.

## Alternatives considered

- Build all variants together — rejected (a late B5 problem could cost both RQs).

## Consequences

- B0 and B1 finished 2026-10-02; B2–B5 on 2026-10-03.
