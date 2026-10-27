---
type: assessment
status: current
release: "Release 07"
date: "2026-10-04 (revised 2026-10-05)"
evidence: SECONDARY
sources:
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md (revised 2026-10-05)"
  - "Project memory overview.md, thesis-bar statement (2026-09-30)"
related:
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# Defensibility verdict

**Defensible for the thesis bar** — answer RQ1 and RQ2 with evidence that can
be defended. **Not** yet a strong standalone publication claim. The researcher
stated (2026-09-30) that the thesis needs only the first bar.

## What holds up

- The full pipeline ran end to end on a pinned, hashed dataset: N1 → N2 → N3 →
  N4, all six variants, 5 grouped folds, every result traceable to a Drive JSON
  and checkpoint.
- Every bug was caught from real output and fixed with a known root cause
  ([[30_failures_and_fixes/FAILURES_INDEX]]).
- RQ1: a consistent direction (B2 and B3 each ahead of B1 on 4/5 folds), about
  2x the floor.
- RQ2: a class-conditional pattern, and a sparsity hypothesis that was raised
  and checked rather than asserted.

## What must be said plainly

1. No B1–B5 comparison survives correction (all Holm p = 1.0; min raw 0.125;
   min possible 0.0625).
2. The data curve has not flattened.
3. Single seed; a second B3 run differed by up to 0.009 per fold.
4. GSR zero offset: supported by a small pixel check, not established.
5. 132877 H1's +12-frame residual is unexplained, and its release used a post
   hoc rule correction.
6. No independent replication.

## Status of the 2026-10-04 punch list

Limitations written; dataset pinned (already, 2026-09-24); significance stated
in RQ answers; data-efficiency study run. Still open: GSR offset proof,
replication, seed variance — realistic only as documented future work before
the thesis deadline.

## Bottom line

The remaining risk is in the write-up, not in needing more experiments.
