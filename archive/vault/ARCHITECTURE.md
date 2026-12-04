---
type: architecture
status: active
updated: 2026-10-14
note: "Full rewrite for Release 07, describing the system as executed. The Release 06 version (as designed, before N1) is in git at v0.6.0."
related:
  - "[[README]]"
  - "[[VERSION_BRIEF]]"
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
---

# Architecture — Release 07 (as executed)

## Flow

```
Research goal -> SoccerTrack v2 -> feasibility pilot (R05) -> Gate H / Gate E (R06)
-> N1/N2 on v1.0 -> dataset drift found -> v1.2 track with pinned release lock
-> validation (follow-ups A-E, Part III, Parts J-N, held-match test T1-T6)
-> D9 cleaning -> N3_PreFlight -> N3_Prep -> N3_Train (B0-B5 x 5 folds)
-> N4 aggregation -> results, limitations -> thesis
```

Diagram: [[docs/diagrams/experiments/data_to_results_pipeline_r07]].

## Data layer (v1.2 track)

- Module `common_v12.py` 0.5.1 on Drive `Thesis_Project_v12/code/`.
- Release lock: HF commit `325bd4c5…`, 197 files, write-once, every download
  verified before use ([[27_data_pipeline_execution/V12_RELEASE_LOCK]]).
- Clock: annotation frame k = video frame k
  ([[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]]).
- Hold registry: `C.record_decision` (append-only) and `C.refresh_holds`
  replace v1.0's `QUARANTINED_MATCHES` tuple; per-window `hold_state` /
  `usable` columns. 132831 EXCLUDE, 132877 RELEASED_BY_DECISION.
- Cleaning: `preprocess_v12.py` flags cells / frames / windows without
  deleting frames ([[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]).

## Features

- Visual: 5 FPS frozen ResNet-18, 512-d FP16; row j = frame 5j, time 0.2 j.
  v1.0 arrays reused for 8 matches; new extraction for 132877 (`n2_v12.py`).
- Game state: positions, velocity (25-frame lag), presence, role, team per
  slot; ball excluded; R4 off-pitch masking.
- Relations: B4 flat 1,785-d (35 slots padded, validity mask); B5 graph on
  native slots.

## Models

One config-driven class; temporal Transformer encoder + query decoder
(actionness, class, time) + Hungarian matching; B0 is a statistical floor.
1.35–1.59M parameters. [[28_model_training/B0_B5_ARCHITECTURE]],
[[docs/diagrams/architecture/b0_b5_model_family_r07]].

## Training and evaluation

Class-weighted loss (sqrt-inverse, 10x cap) with learned uncertainty weights;
early stopping on raw validation loss; resumable, crash-isolated folds with run
manifests. Two scorers: main protocol and the official SoccerNet scorer;
Wilcoxon with Holm. [[28_model_training/TRAINING_INFRASTRUCTURE]],
[[28_model_training/EVALUATION_PROTOCOL]].

## Deployment

Objective 5 (one-variant end-to-end demo, no recurring paid infrastructure,
[[20_system_architecture/DEPLOYMENT_ARCHITECTURE]]) has no recorded build
status. Unknown.

## What stayed the same

The four-notebook idea and shared-module principle from Release 06
([[26_implementation_architecture/FOUR_NOTEBOOK_PIPELINE_DECISION]]), the
quarantine principle ([[26_implementation_architecture/QUARANTINE_MECHANISM_DESIGN]]),
the 30 s / 5 s / 10-class protocol, and the CPU-first, GPU-only-where-needed
rule from Gate H.
