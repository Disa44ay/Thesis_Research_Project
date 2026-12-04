---
type: decision
status: decided
date: "2026-09-29"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "claude/GOVERNANCE_CONFLICT_RESOLUTION_2026-09-28.md item 3 (decision banner)"
  - "claude/RELEASE_07_STAGING_LOG.md §10"
  - "Drive research_state/decisions/hold_decisions.jsonl"
related:
  - "[[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]]"
  - "[[30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE]]"
  - "[[22_feasibility/MATCH_132831_CALIBRATION_DEFECT]]"
  - "[[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]]"
---

# Decision: Exclude 132831, release 132877 (Option B)

## Decision

132831: EXCLUDE (recorded with a dated reason). 132877: RELEASE_TO_USABLE after a corrected T4b that requires controls to pass — labelled post hoc in the decision reason.

## Reasoning

132831 fails T1 (402/439 speeds above 12 m/s, max 34.4, where no usable half has any) and T3 (lag 19/11), the two tests that touch pitch coordinates, matching its calibration defect. 132877 fails only T4b H1, and the same rule fails accepted control 117093 H1 by a near-identical margin; raw shift 4 px; 32-segment distribution and a visual overlay show nothing abnormal.

## Alternatives considered

- Option A: apply the rules as written and exclude both — not chosen; the rule demonstrably does not separate accepted from held halves.

## Consequences

- 9 usable matches; +1,082 windows before D9 (1,070 after); HEADER 23 → 27.
- Fold design, census and costs recomputed.
- Disclosed as a judgment built on evidence, not a mechanical pass; the +12-frame H1 residual remains unexplained.
