---
type: decision
status: applied-never-formally-confirmed
date: "2026-09-24 (proposed); effectively applied 2026-10-01"
release: "Release 07"
decided_by: "proposed; implemented through the dual-metric decision"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §4 D6"
  - "Project memory overview.md decision (5), 2026-10-01"
related:
  - "[[28_model_training/EVALUATION_PROTOCOL]]"
  - "[[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]]"
---

# Decision: D6 — 10 classes primary (HEADER included), 9-class secondary

## Decision

Main comparison on the same 10 classes FAANTRA and the 2026 challenge use, HEADER included; report a second number without HEADER (mAP9).

## Reasoning

Comparability with the BAA literature. HEADER is very thin (23 events on 8 matches, 27 on 9) — fewer than GOAL, which FAANTRA excluded for that reason — so it adds noise equally to every model.

## Alternatives considered

- Drop HEADER — rejected as the primary set (comparability); kept as mAP9.

## Consequences

- Both mAP10 and mAP9 are computed from the same trained model at near-zero cost.
- Session handoffs flagged D6 as never formally re-confirmed after HEADER moved 23 → 27; the dual-metric reporting makes the choice reversible at write-up.
