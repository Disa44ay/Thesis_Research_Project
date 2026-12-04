---
type: decision
status: decided
date: "2026-09-24"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §4 D9, §7"
related:
  - "[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]"
---

# Decision: D9 — Log, flag and remove extreme cases before N3

## Decision

Extreme cases are logged to a table, flagged and removed before N3, at the smallest level that keeps index alignment: cells via the presence mask, frames flagged, windows with flagged frames in the observation span dropped.

## Reasoning

The researcher would not train on uncleaned data. Deleting frames would shift the GSR-to-video index and break the contiguous 30 s observation.

## Alternatives considered

- Delete frames — rejected (breaks alignment).
- Keep everything and only log — rejected by the researcher.

## Consequences

- 9,972 → 9,928 windows; 19,345 cells and 393 frames flagged; counts go into the report.
