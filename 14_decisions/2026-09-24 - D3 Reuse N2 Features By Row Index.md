---
type: decision
status: decided
date: "2026-09-24"
release: "Release 07"
decided_by: "researcher"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §4 D3"
  - "claude/V12_TRACK_README.md Part III"
related:
  - "[[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]]"
---

# Decision: D3 — Reuse v1.0 N2 features by row index for the 8 normal matches

## Decision

No GPU rerun of N2 for the 8 normal matches; pair row j with v1.2 frame 5j and time 0.2 j.

## Reasoning

Part III passed 16 of 16; the 30 mp4 files are byte-identical between the v1.0 tag and the pin.

## Alternatives considered

- Re-extract all 16 halves — rejected: paid GPU time for identical inputs.

## Consequences

- Stored PTS timestamps in the 1.000 s-start halves must be ignored.
- Only 132877 needed new extraction after its release.
