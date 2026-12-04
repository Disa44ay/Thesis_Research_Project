---
type: experiment-record
status: final-for-thesis
release: "Release 08 (post-reconciliation)"
date: "2026-10-18 to 2026-10-20"
evidence: "modality ablation and dose-response VERIFIED (independently reproduced); multiseed shuffle VERIFIED (exact); fusion-mechanism capacity check SECONDARY"
sources:
  - "Drive artifacts/n3_train/ablation/ablation_summary.csv (file id 1KAgZbtSHSf9wsVQURHVLSrT4a7zmii-P), read 2026-10-28"
  - "Drive artifacts/n3_train/n8_state_perturbation_probe/dose_response_raw.csv (file id 1T8b4OffCjid-wRj2Z_DSqVCGvhQlM--8) and dose_response_fine_grid.csv (file id 1UC_ssEzBpzCCbRg0sAoEOhff3VcLM5pZ), read 2026-10-28"
  - "Drive artifacts/n3_train/n9_shuffle_ablation_multiseed/multiseed_shuffle_raw.csv (file id 1uDXRgYcFIpO3vw6HhJJl-R929HSEtali), read 2026-10-28"
  - "Drive artifacts/n3_train/fusion_hypothesis_tests/fusion_capacity_summary.csv (file id 1RKqjzKD4qttxfxw-TuxZp09mnAOx0-VS), read 2026-10-28"
  - "Drive RESEARCH_TRACKER (Google Sheet, file id 1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0), sheet Mechanistic_Findings and Open_Items, read 2026-10-28"
  - "01_checkpoint_load_check_and_modality_ablation.ipynb, 03_fusion_hypothesis_tests.ipynb (per RESEARCH_TRACKER; notebooks themselves not independently read)"
related:
  - "[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]]"
---

# Causal ablation probes (does the model actually use what it's given?)

Discovered during Phase 3 vault reconciliation (2026-10-28), run 2026-10-18 to
2026-10-20 directly against Drive by a parallel workstream not captured in any
processed chat log. Brought in per explicit user instruction. These notebooks
answer a different question from the significance tests above: not "is one
variant better," but "does each modality's input content causally drive the
prediction, or could the model be ignoring it."

## 1. Zeroing and shuffling each modality (per-fold, mAP10, 10-class)

Baseline = that variant/fold's own unperturbed mAP10 (`mode=none`). Percentage
change from that baseline, averaged over the 5 folds:

| Variant | zero state | zero visual | shuffle state | shuffle visual |
|---|---|---|---|---|
| B1 (visual-only) | — | −4.5% | — | — |
| B2 (state-only) | −9.8% | — | — | — |
| B3 (fusion) | −7.5% | −15.6% | −14.3% | −0.8% |
| B4 (+flat relations) | −4.7% | −0.4% | −10.7% | −0.1% |
| B5 (+graph relations) | −5.5% | −9.4% | −12.8% | +1.6% |

**Re-derived independently 2026-10-28** from the raw per-fold CSV: all values
above match RESEARCH_TRACKER's Mechanistic_Findings sheet to within 0.1
percentage point. **Correction 2026-10-28 (caught by independent QA
re-verification):** the aggregation method that actually reproduces these
numbers is the mean raw value across the 5 folds for each mode, with the
percentage change taken between those two pooled means (Σperturbed/5 vs.
Σbaseline/5) — not a per-fold percentage change averaged afterward, which
gives noticeably different numbers (e.g. B2 zero_state: −9.1%, not −9.8%).
The tracker's own method was not stated, so an exact replication script was
not available regardless; the agreement is close enough that no number in
the table above is in doubt, but the method description here was wrong until
this correction.

**Reading:**
- Zeroing state costs every variant that has it, most B2 (−9.8%, the only
  branch it has).
- **Shuffling state (wrong-but-plausible, not absent) is nearly as costly as
  zeroing it** in every fusion variant — the model is not just missing
  "information," a wrong state description actively misleads it.
- Visual sensitivity is the opposite pattern: shuffling visual costs almost
  nothing in B3 (−0.8%) and B4 (−0.1%), while zeroing it costs much more
  (B3 −15.6%). B4 barely reacts to perturbing visual *or* state (−0.4%,
  −4.7%) — see the fusion-capacity note below for why.

## 2. Multiseed shuffle-ablation robustness (B4, B5; seeds 101–105)

The single-seed shuffle numbers above for B4 and B5 were checked across 5
seeds to see if they were robust or single-draw noise. Per-seed delta vs that
variant/fold's own unperturbed baseline, averaged over the 5 folds, then
averaged over seeds:

| Variant | shuffle_state (5-seed mean) | shuffle_visual (5-seed mean) |
|---|---|---|
| B4 | −0.0171 (every seed −0.016 to −0.019) | −0.0000 (every seed −0.0001 to +0.0002) |
| B5 | −0.0269 (every seed −0.026 to −0.029) | −0.0008 (seeds range −0.0021 to +0.0001) |

**Re-derived independently 2026-10-28** from the raw per-seed-per-fold CSV
(50 rows): the B5 shuffle_visual 5-seed mean (−0.0008) is an **exact match**
to RESEARCH_TRACKER's reported value. All other aggregates match in sign and
magnitude.

**Reading:** B4's near-zero shuffle_visual delta is a real, robust null, not
an artifact of one seed. B5's originally-reported single-seed shuffle_visual
delta (+0.0021, an isolated earlier single-draw result, not present in this
5-seed file) is retracted as noise — the real 5-seed estimate is slightly
negative and not reliably different from zero. Both variants' shuffle_state
deltas are real and negative across every seed.

## 3. State-perturbation dose-response (causal, not just presence/absence)

Game-state input corrupted at fractions 0 (clean), 0.25, 0.5, 0.75, 1.0
(fully corrupted), mAP10 averaged over 5 folds:

| Variant | 0.0 | 0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|---|
| B1 (visual-only, no state input) | 0.1270 | 0.1270 | 0.1270 | 0.1270 | 0.1270 |
| B2 (state-only) | 0.1350 | 0.1365 | 0.1361 | 0.1284 | 0.1210 |
| B3 (fusion) | 0.1334 | 0.1324 | 0.1326 | 0.1280 | 0.1234 |

**Re-derived independently 2026-10-28** from the raw per-fold CSV: **B1's
response is exactly flat** (bit-identical across all 5 corruption fractions,
as expected — B1 has no state input to corrupt). B2 and B3 both show a
**graded, knee-shaped decline** — roughly flat from 0 to 0.5, then dropping
from 0.5 to 1.0 — confirming the model's use of state content is graded, not
all-or-nothing. A finer grid (fractions 0.6–0.9, same two variants, not
re-derived here) is in `dose_response_fine_grid.csv`.

**Reading:** this is the causal check for RQ1 — B2/B3 use state *content*,
not just its presence, and B1's flat control line rules out a measurement
artifact (corrupting a channel the model never reads should do nothing, and
it does nothing).

## 4. Fusion-mechanism capacity check (gated vs. MLP fusion layer)

An architecture-choice robustness check: does swapping the fusion layer
(gated vs. plain MLP) change the result for B3/B4/B5? Mean mAP10 over 5
folds, each fusion mechanism:

| Variant | gated fusion | MLP fusion |
|---|---|---|
| B3 | 0.1358 | 0.1301 |
| B4 | 0.1218 | 0.1209 |
| B5 | 0.1298 | 0.1295 |

**Computed from the raw CSV 2026-10-28; not independently cross-checked
against a tracker-reported aggregate (none was found), so this section is
SECONDARY, not VERIFIED like the sections above.** The gap between gated and
MLP fusion is small for all three variants (largest: B3, 0.0057, well inside
the per-fold noise seen elsewhere in this project) — the main B0–B5 results
do not hinge on which fusion mechanism was chosen.

## Status of the open GSR/video-alignment item (N11)

RESEARCH_TRACKER's Open_Items sheet also records a partially-resolved GSR
per-half visual/statistical crosscheck (N11, 2026-10-20): one flagged night
half (117093_half1) has its own `score_shift` statistic agree with a known
visual misalignment (argmax shift −1); another (117092_half2) does not
(argmax shift exactly 0) — meaning the statistic has a blind spot, not that
the two halves contradict each other. 15 of 18 halves still need the visual
overlay check (Part B), which was scaffolded but not run as of 2026-10-20.
**This item is reported here as SECONDARY (tracker-stated, not independently
re-derived)** — the underlying per-half sample CSVs and the `score_shift`
statistic's exact definition were not pulled into this reconciliation pass.
See [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]] for the original,
unrelated zero-offset check this extends.

## Decisions that cite this note

- [[14_decisions/2026-11-08 - Final Title And Research Questions]]
- [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]]
- [[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]
- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
