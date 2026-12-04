---
type: decision
status: decided
date: "2026-09-22"
release: "Release 07"
decided_by: "researcher (confirmed)"
evidence: SECONDARY
sources:
  - "Project memory areas/n2_notebook.md, locked decision and full rationale"
related:
  - "[[27_data_pipeline_execution/N2_VISUAL_FEATURES_V10_RUN]]"
  - "[[22_feasibility/FEASIBILITY_STUDY_REPORT]]"
  - "[[20_system_architecture/VISUAL_FEATURE_EXTRACTION_PIPELINE]]"
  - "[[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]"
---

# Decision: Lock N2 to 5 FPS, frozen ResNet-18, 512-dim, FP16

## Decision

Visual features: 5 FPS grid, frozen ImageNet ResNet-18 with the head replaced by identity, 512-dim output, stored FP16. One decode pass per half; one array per half.

## Reasoning

5 FPS reproduces the executed pilot's measured (150, 512) output and equals `GRID_FPS` already baked into N1's checkpointed windows; changing it would invalidate finished work. 5x below 25 FPS still gives several samples per 1–3 s action. ResNet-18 is the pilot backbone and follows the Phase 4 rule: extract frozen features once, train only a small temporal model. 512 is ResNet-18's native width, not a separate choice. FP16 halves storage with no meaningful cost because the features are frozen inputs.

## Alternatives considered

- The older pre-pilot plan (6.25 FPS, a 768-dim backbone) — rejected: never executed or measured.
- Per-window extraction — rejected: windows overlap ~83 %, so frames would be decoded repeatedly.

## Consequences

- The backbone was never ablated; a different one could move B1 (limitation).
- The same spec was reused for 132877 on the v1.2 track.
