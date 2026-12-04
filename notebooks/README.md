# Notebooks

The report appendix lists 31 notebooks. 30 are here, grouped and described as in the appendix.
`Data_Efficiency_Study` is not included: no notebook with that name was found.

- Outputs, execution counts and cell metadata are removed. The code and the markdown cells are unchanged.
- They ran on Google Colab and read from a mounted Drive (`/content/drive/MyDrive/...`). A clone does not contain the data, so they do not run as they are.

## Data acquisition and audit

| Notebook | What it does |
|---|---|
| [SoccerTrack_v2_Feasibility_01](1_acquisition_and_audit/SoccerTrack_v2_Feasibility_01.ipynb) | First feasibility and timing study of the released dataset |
| [N1_acquire_validate](1_acquisition_and_audit/N1_acquire_validate.ipynb) | Download and validation, first pipeline version (v1.0) |
| [N1_v12_acquire_validate](1_acquisition_and_audit/N1_v12_acquire_validate.ipynb) | Download and validation of dataset release v1.2 |
| [N1_N2_v12_independent_checks](1_acquisition_and_audit/N1_N2_v12_independent_checks.ipynb) | Independent re-checks of the download and feature outputs |
| [V12_followup_checks](1_acquisition_and_audit/V12_followup_checks.ipynb) | Follow-up checks, including where the ball track turns relative to the annotated events |
| [V12_N1c_v2_decision_preprocess_and_visualize](1_acquisition_and_audit/V12_N1c_v2_decision_preprocess_and_visualize.ipynb) | Held-match decision and preprocessing of the nine matches |
| [DIAG_quarantine_feasibility](1_acquisition_and_audit/DIAG_quarantine_feasibility.ipynb) | Evidence for excluding or keeping matches 132877 and 132831 |
| [multi_match_offset_check](1_acquisition_and_audit/multi_match_offset_check.ipynb) | Video start-offset check across all matches |
| [alignment_validation_for_132877's](1_acquisition_and_audit/alignment_validation_for_132877%27s.ipynb) | Alignment check for match 132877 |
| [04_gsr_offset_extended_verification](1_acquisition_and_audit/04_gsr_offset_extended_verification.ipynb) | Extended check that video and game state need no time shift |
| [Gsr_box_spatial_audit_v2](1_acquisition_and_audit/Gsr_box_spatial_audit_v2.ipynb) | Audit of where the game-state player boxes sit in the frames |

## Video features

| Notebook | What it does |
|---|---|
| [N2_visual_features](2_video_features/N2_visual_features.ipynb) | ResNet-18 video features at 5 fps, first pipeline version |
| [N2_v12_132877_extract](2_video_features/N2_v12_132877_extract.ipynb) | Video features for match 132877 on release v1.2 |
| [N2_Visual_10fps_Full](2_video_features/N2_Visual_10fps_Full.ipynb) | Video features at the 10 fps target (12.5 fps actual) |
| [Final_PreFlight_5fps_Normalization_PooledAP](2_video_features/Final_PreFlight_5fps_Normalization_PooledAP.ipynb) | Unified 5 fps features, normalization statistics and pooled-AP check before the second run |

## Training

| Notebook | What it does |
|---|---|
| [N3_Prep_FIXED](3_training/N3_Prep_FIXED.ipynb) | Windows, folds, game-state and relation inputs |
| [N3_Train](3_training/N3_Train.ipynb) | Training and evaluation of B0 to B5 (first run) |
| [N3_Train_B2B5_ColabPro_Retrain](3_training/N3_Train_B2B5_ColabPro_Retrain.ipynb) | Second run of B2 to B5 with normalized inputs |
| [N3_B4_Diagnostics_T4_FIXED](3_training/N3_B4_Diagnostics_T4_FIXED.ipynb) | Nine-match relation experiment and relation-branch dropout |
| Data_Efficiency_Study (not included) | B3 trained on 25, 50, 75 and 100% of the training matches |

## Analysis and probes

| Notebook | What it does |
|---|---|
| [01_checkpoint_load_check_and_modality_ablation](4_analysis/01_checkpoint_load_check_and_modality_ablation.ipynb) | Checkpoint checks and remove and replace probes |
| [02_error_analysis](4_analysis/02_error_analysis.ipynb) | Error breakdown: missed, wrong class, wrong time, false alarm |
| [03_fusion_hypothesis_tests](4_analysis/03_fusion_hypothesis_tests.ipynb) | Tests of why fusion does not beat game state, including alternative fusion layers |
| [05_match_level_significance](4_analysis/05_match_level_significance.ipynb) | Match-level tests and bootstrap intervals |
| [06_statistical_rigor_pass](4_analysis/06_statistical_rigor_pass.ipynb) | Additional statistical checks on the match-level results |
| [07_per_class_per_match_breakdown](4_analysis/07_per_class_per_match_breakdown.ipynb) | Per-class and per-match comparison of B2 and B3 against B1 |
| [08_state_perturbation_probe](4_analysis/08_state_perturbation_probe.ipynb) | Player-removal test |
| [09_shuffle_ablation_multiseed](4_analysis/09_shuffle_ablation_multiseed.ipynb) | Five-seed replacement probes |
| [10_input_scale_audit](4_analysis/10_input_scale_audit.ipynb) | Audit of raw input scales before normalization |
| [11_closeout_audit](4_analysis/11_closeout_audit.ipynb) | Close-out checks: game-state coverage, normalization specification |
| [12_backbone_fps_yolo_audit](4_analysis/12_backbone_fps_yolo_audit.ipynb) | Backbone and frame-rate probe, and YOLO check of player boxes |
