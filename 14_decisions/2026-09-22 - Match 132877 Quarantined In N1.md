---
type: decision
status: decided-later-reversed
date: "2026-09-22"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Match 132877 — quarantined (2026-09-22)'"
  - "Project memory areas/n1_notebook.md"
related:
  - "[[27_data_pipeline_execution/N1_ACQUIRE_VALIDATE_V10_RUN]]"
  - "[[26_implementation_architecture/QUARANTINE_MECHANISM_DESIGN]]"
  - "[[14_decisions/2026-09-29 - Held Matches Option B]]"
  - "[[25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS]]"
---

# Decision: Quarantine all of match 132877 during N1 (v1.0 track)

## Decision

Move 132877 from an H1-only exclusion to a whole-match entry in `QUARANTINED_MATCHES` (`common.py` v0.3.2), using the same hard-exclusion mechanism as 132831.

## Reasoning

The match's `tracker_box_metadata.xml` has zero `<period>` elements for either half (checked by fetching the raw XML and grepping case-insensitively). That sits on top of the unexplained +12-frame Gate E residual in H1. A read-only diagnostic the same day found GSR itself clean but a second defect: about 10 BAS events tagged half 1 with game times 99:12 to 109:40, impossible for a first half, and present in the source annotation itself.

## Alternatives considered

- Keep H2 and derive period boundaries from GSR frame counts — not taken; two independent unexplained defects weakened the case.
- Keep the H1-only exclusion — rejected once the period XML was found empty for both halves.

## Consequences

- v1.0 track ran with 8 usable matches.
- The original H1 entry was kept and marked superseded, not deleted.
- **Reversed on the v1.2 track** (2026-09-29): both defects were gone after re-sync and the held-match test cleared it — [[14_decisions/2026-09-29 - Held Matches Option B]].
