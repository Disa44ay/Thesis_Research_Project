---
type: failure
status: disclosed-corrected-post-hoc
release: "Release 07"
date: "2026-09-25 (found), 2026-09-29 (decision)"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §10, 'Rule flaw found after the run'"
  - "claude/GOVERNANCE_CONFLICT_RESOLUTION_2026-09-28.md item 3"
related:
  - "[[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]]"
  - "[[14_decisions/2026-09-29 - Held Matches Option B]]"
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
---

# T4b rule failed an accepted control half

- **Symptom:** 132877 H1 failed T4b ("ratio at shift 0 ≥ 0.9 × best") with
  82.3 % / 87.1 %.
- **Root cause:** control half 117093 H1, already accepted and never held,
  scores 83.3 % / 85.1 % on the same rule. The rule does not separate held from
  accepted halves. The controls were never run through the verdict rules
  before the real test.
- **How caught:** reading the control rows next to the held rows after the run.
- **Further evidence:** raw shift 4 px (inside ±8 px); four other accepted
  segments in the same sub-90 % band; visual overlay looks as tight as a
  control.
- **Fix:** a corrected T4b that requires controls to pass. Written **after**
  seeing the result, so it is post hoc and labelled as such in the decision.
- **Impact:** 132877 entered the training data (+1,082 windows before D9,
  1,070 after) through a researcher judgment, not a mechanical pass.

**Lesson:** run the controls through the exact verdict logic in the unit test,
before the real run.
