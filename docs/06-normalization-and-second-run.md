# The missing normalization

[Roadmap](../README.md) | [Previous: Six models and the first run](05-models-and-first-run.md) | [Next: What the models use](07-what-the-models-use.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/normalization-dark.svg">
  <img alt="Flowchart from the first run to the second run" src="../assets/diagrams/normalization.svg">
</picture>

## The gap

- The first run fed raw positions, velocities and pair values into the network. See the [failure note](../archive/vault/30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE.md).
- Relation values averaged near 26 and state values 0.2 to 1.0.
- An earlier diagnostic put B4's fused signal at 72% relations and 6% video. That figure was not re-derived.

## The fix

- [Z-score the inputs](../archive/vault/14_decisions/2026-10-23%20-%20Apply%20Z-Score%20Normalization%20To%20State%20And%20Relation%20Inputs.md), with statistics from training folds only, and mask empty slots again.
- The same pass swapped in re-extracted video features, so the effect of each change alone was not measured.
- B2 to B5 were retrained on an NVIDIA A100-SXM4-40GB. B1 has no game-state input.

## Second run

| Model | First run | Second run |
|---|---|---|
| B2 | 0.1350 | 0.1452 |
| B3 | 0.1334 | 0.1320 |
| B4 | 0.1258 | 0.1204 |
| B5 | 0.1285 | 0.1268 |

Source: [report table `tab:res_retrain`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

The order stayed B2, B3, B5, B4.

We [claim nothing about why](../archive/vault/14_decisions/2026-11-01%20-%20No%20Defensible%20Claim%20On%20B4-B5%20Relations%20Regression%20Yet.md) B4 and B5 did not improve, because no isolated test separated the possible causes.

## What broke

- [One finished fold was lost on Drive sync](../archive/vault/30_failures_and_fixes/BUG_COLAB_DRIVE_FUSE_WRITE_VERIFICATION.md) after a runtime disconnect, and trained again.

## Code

- [Final_PreFlight_5fps_Normalization_PooledAP](../notebooks/2_video_features/Final_PreFlight_5fps_Normalization_PooledAP.ipynb)
- [N3_Train_B2B5_ColabPro_Retrain](../notebooks/3_training/N3_Train_B2B5_ColabPro_Retrain.ipynb)
- [10_input_scale_audit](../notebooks/4_analysis/10_input_scale_audit.ipynb)

---

[Roadmap](../README.md) | [Previous: Six models and the first run](05-models-and-first-run.md) | [Next: What the models use](07-what-the-models-use.md)
