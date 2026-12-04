---
type: experiment-record
status: "supportive-not-proof; methodology-flagged-2026-10-28, see caveat"
release: "Release 08 (post-reconciliation)"
date: "2026-10-24 to 2026-10-26"
evidence: "VERIFIED (the table values); methodology now considered unreliable by the project's own later decision, see caveat"
sources:
  - "Drive artifacts/n3_train/backbone_baa_probe_features/eval_results_checkpoint_corrected.json (file id 1aH__ZPJ-KlOVQwq_-xMhdSbkRQGOEwIh), read 2026-10-28"
  - "Drive artifacts/n3_train/backbone_fps_probe_12combo/vit_b_16_fps5_probe.json (file id 17PjaGR6Tfwr5ATdHmBLnqFz5shqr9NOv) and sibling probe-config files, read 2026-10-28"
  - "drive:claude_sync/CURRENT_STATE.md §6-7 (claude.ai Desktop Project bridge), as_of 2026-10-28T07:40:00Z"
related:
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
---

# Visual-backbone choice probe (is frozen ResNet-18 a reasonable pick?)

Discovered during a Drive inventory pass (folders `backbone_baa_probe_features`
and `backbone_fps_probe_12combo`, run 2026-10-24/26, not captured in any
processed chat log). Brought in per explicit user instruction, as a
robustness/validity check on the frozen ResNet-18 backbone used throughout
this thesis's B1/B3/B4/B5.

## What this is — and is NOT

A small probe comparing 6 off-the-shelf frozen visual backbones
(ResNet-18/34/50, EfficientNet-B0, MobileNetV3-Large, ViT-B/16) by AP over a
simple baseline, on **2,886 windows** (a subset, not the full 9,928-window,
9-match main protocol used everywhere else in this vault). **This is not a
retrain of B1 with each backbone on the real protocol** — it is a quick
feature-quality probe, informative but far smaller in scope than the main
results.

## Mean AP over baseline, 5-fold, per backbone

| Backbone | Mean AP | Fold std | AP over baseline |
|---|---|---|---|
| **ResNet-18 (used throughout this thesis)** | **0.1653** | 0.0212 | **0.0221** |
| ViT-B/16 | 0.1641 | 0.0167 | 0.0209 |
| ResNet-34 | 0.1566 | 0.0106 | 0.0134 |
| MobileNetV3-Large | 0.1566 | 0.0141 | 0.0133 |
| EfficientNet-B0 | 0.1561 | 0.0064 | 0.0129 |
| ResNet-50 | 0.1460 | 0.0088 | 0.0028 |

**Re-derived independently 2026-10-28** from the raw JSON: all 6 mean AP and
AP-over-baseline values above match exactly.

## Reading

On this small probe, **ResNet-18 — the backbone actually used throughout
this thesis — scores highest**, narrowly ahead of ViT-B/16 and clearly ahead
of the other four. This is evidence against the concern that the backbone
choice was arbitrary or disadvantaged relative to more modern alternatives;
it is not evidence that ResNet-18 is optimal in general, only that it was a
reasonable, non-cherry-picked choice on this probe's small sample. The
companion `backbone_fps_probe_12combo` folder (per-backbone FPS throughput
probes, e.g. ViT-B/16 at 5 fps target measured 2.78 fps actual, 768-dim
features) addresses compute cost, not accuracy, and was read but not
analysed further here.

## Scope

Small-sample probe (2,886 windows vs. the main protocol's 9,928), 5 folds,
single run per backbone (no seed variation checked). Treat as supportive
context for the backbone choice, not as a result that changes any B0–B5
conclusion elsewhere in this vault.

## Caveat added 2026-10-28, via the `claude_sync/` Desktop bridge — methodology risk

**[REPORTED, via claude.ai Project side, not independently re-derived by this
vault]** A *separate* comparison in this same probe family — ResNet-18 at 5
FPS vs. 10 FPS — initially showed an accuracy edge for 10 FPS, but that edge
was investigated and found to be **driven entirely by a single HEADER-class
(27 total instances project-wide) ranking flip in one fold**, then retracted;
the FPS=10 choice now rests on temporal-resolution and compute-cost
reasoning only, not an accuracy claim. As a direct consequence, the project
**locked a methodology change on 2026-10-26** (not yet implemented anywhere,
per the same source): future backbone/FPS linear-probe comparisons should
use pooled/out-of-fold AP, not per-fold-averaged AP, specifically to prevent
one low-support class from swinging a whole fold's average and distorting a
ranking.

**The table above uses per-fold-averaged AP — the exact method just flagged
as unreliable for this class of comparison.** This vault independently
re-verified that the table's numbers match the source JSON exactly (the
re-derivation claim stands), but has *not* independently re-checked whether
the ResNet-18-highest ranking survives a pooled/out-of-fold recomputation,
or whether it is itself a HEADER-driven artifact like the FPS comparison
was. Until that re-check happens (on the raw per-fold-per-class data, not
yet pulled into this vault), **downgrade this note's "ResNet-18 scores
highest" claim from supportive evidence to an open question** — it may
still be true, but the method that produced it has since been judged
unreliable by the same project for a structurally identical comparison.

## Decisions that cite this note

- [[14_decisions/2026-11-09 - Future Work Section And 10fps Feature Facts]]
