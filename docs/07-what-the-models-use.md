# What the models use

[Roadmap](../README.md) | [Previous: The missing normalization](06-normalization-and-second-run.md) | [Next: Claims, limits and open work](08-claims-and-open-work.md)

## Remove and replace

Fused model B3, change in mAP10 at test time:

| Input | Removed | Replaced with a nearby window's |
|---|---|---|
| Video | -15.6% | -0.8% |
| Game state | -7.5% | -14.3% |

Source: [report table `tab:res_probes`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

- The model needs video to be there, but barely notices when it comes from another moment.
- A wrong game state hurts almost as much as having no video.
- A cell outside this table, B4's remove-video change, was later [corrected from -0.3% to -0.4%](../archive/vault/14_decisions/2026-12-04%20-%20B4%20Remove%20Video%20Probe%20Corrected%20And%20v0.11.1.md).

## Removing players

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/removal-dark.svg">
  <img alt="Line chart of mAP10 as players are removed from the game state" src="../assets/diagrams/removal.svg">
</picture>

- B2 and B3 stay roughly level up to half of the players, then fall.
- B1 never reads the game state and stays flat, so the probe changes only the game state.
- These probes ran on the first-run models.

Source: [report table `tab:app_dose`](../archive/vault/10_writing/overleaf_report/back_matter/02_appendix.tex).

## Relations

Nine leave-one-match-out folds, normalized inputs:

| Model | Mean mAP10 |
|---|---|
| B3, no relations | 0.1347 |
| B4, flat | 0.1229 |
| B4 with dropout 0.4 | 0.1374 |
| B5, attention | 0.1409 |

Source: [report tables `tab:res_lomo` and `tab:res_lomo_tests`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

| Comparison | Mean difference | Matches ahead | t test p | Wilcoxon p |
|---|---|---|---|---|
| B3 minus B4 | +0.0118 | 7 of 9 | 0.019 | 0.020 |
| B5 minus B4 | +0.0181 | 8 of 9 | 0.012 | 0.008 |
| B5 minus B3 | +0.0062 | 6 of 9 | 0.216 | 0.203 |
| B4 with dropout minus B4 | +0.0145 | 8 of 9 | 0.028 | 0.055 |

Source: [report tables `tab:res_lomo` and `tab:res_lomo_tests`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

- B4 is significantly worse than B3 and B5. B5 and B3 do not differ significantly.
- The dropout rate was chosen on a fold that shares two of these matches.
- Under both scorers, DRIVE and PLAYER SUCCESSFUL TACKLE gain from relations.

## Code

- [01_checkpoint_load_check_and_modality_ablation](../notebooks/4_analysis/01_checkpoint_load_check_and_modality_ablation.ipynb), [02_error_analysis](../notebooks/4_analysis/02_error_analysis.ipynb)
- [03_fusion_hypothesis_tests](../notebooks/4_analysis/03_fusion_hypothesis_tests.ipynb), [05_match_level_significance](../notebooks/4_analysis/05_match_level_significance.ipynb)
- [06_statistical_rigor_pass](../notebooks/4_analysis/06_statistical_rigor_pass.ipynb), [07_per_class_per_match_breakdown](../notebooks/4_analysis/07_per_class_per_match_breakdown.ipynb)
- [08_state_perturbation_probe](../notebooks/4_analysis/08_state_perturbation_probe.ipynb), [09_shuffle_ablation_multiseed](../notebooks/4_analysis/09_shuffle_ablation_multiseed.ipynb)
- [N3_B4_Diagnostics_T4_FIXED](../notebooks/3_training/N3_B4_Diagnostics_T4_FIXED.ipynb): the nine-match experiment
- [11_closeout_audit](../notebooks/4_analysis/11_closeout_audit.ipynb), [12_backbone_fps_yolo_audit](../notebooks/4_analysis/12_backbone_fps_yolo_audit.ipynb)

---

[Roadmap](../README.md) | [Previous: The missing normalization](06-normalization-and-second-run.md) | [Next: Claims, limits and open work](08-claims-and-open-work.md)
