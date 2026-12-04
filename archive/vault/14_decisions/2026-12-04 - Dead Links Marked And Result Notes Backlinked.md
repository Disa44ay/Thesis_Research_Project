---
type: decision
status: decided
date: "2026-12-04"
decided_by: "researcher (asked for no broken links and decision-linked data), main agent (method)"
evidence: VERIFIED
related:
  - "[[14_decisions/2026-12-04 - Public Release Structure v0.7.1 To v0.11.0]]"
---

# Decision: dead links marked, result notes backlinked

## Decision

1. A link whose target is not tracked in the repository (files under `Work/`, zip packages) is written as plain text marked "(not in this repository)".
2. A result note with no decision link gets a "Decisions that cite this note" list. It holds only decision notes that already name the result. The list records citation, not that the result caused the decision.
3. No link is created where no decision cites the note.

## Open gaps

- No decision cites [[29_results_and_evidence/TRAINING_DYNAMICS]] or [[29_results_and_evidence/TRAIN_TEST_GENERALIZATION_GAP]].
- [[29_results_and_evidence/RESULTS_INDEX]] and [[29_results_and_evidence/RESULTS_WORKBOOK]] are an index and a container file.
- Published tags v0.10.0 and v0.11.0 still contain the broken links. The fix is published in `v0.11.1`.
