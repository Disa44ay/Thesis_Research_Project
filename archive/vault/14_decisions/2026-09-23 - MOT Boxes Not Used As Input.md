---
type: decision
status: decided
date: "2026-09-23"
release: "Release 07"
decided_by: "researcher (on recommendation)"
evidence: SECONDARY
sources:
  - "Project memory areas/n2_notebook.md, 'Ball / MOT dataset components'"
related:
  - "[[27_data_pipeline_execution/BALL_AND_MOT_COMPONENTS]]"
---

# Decision: Do not use the MOT bounding boxes as a model input

## Decision

Leave the new `mot/` component out of the game-state branch.

## Reasoning

MOT boxes are the same detections GSR was built from, in pixel space before calibration; GSR already gives metric pitch positions, which is what the model matrix is written against. Using them beyond GSR would need per-player CNN crops (~22x N2's GPU cost). No anchor paper uses raw MOT boxes for spotting or anticipation; the dataset paper treats MOT as a separate tracking benchmark.

## Alternatives considered

- Fold MOT into the state branch — rejected (redundant, costly, no precedent).

## Consequences

- Game state comes from GSR only.
