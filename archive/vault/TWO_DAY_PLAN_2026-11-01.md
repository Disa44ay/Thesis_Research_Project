---
type: audit
status: complete
date: 2026-11-01
evidence: "feasibility assumptions cite AUDIT_TIMELINE_2026-11-01.md and this session's own live Drive status check of N3_B4_Diagnostics_T4.ipynb (2026-11-01)"
related:
  - "[[AUDIT_TIMELINE_2026-11-01]]"
  - "[[INSTRUCTOR_CRITIQUE_2026-11-01]]"
  - "[[PUBLISHER_VALUE_REVIEW_2026-11-01]]"
---

# Two-Day Action Plan (2026-11-01 to 2026-11-03)

**This is audit and planning only — no Colab run is executed by this
process.** Every item below is something the researcher (or whoever
operates the compute) runs; this plan says what, in what order, and why.

## Live status check first (Phase 5a)

As of this session's own direct Drive check (2026-11-01): `N3_B4_Diagnostics_T4.ipynb`'s
fold-0 screening grid is **further along than the vault's last record
showed** — 13 result files exist (not the 3-of-4 previously recorded),
covering `BASELINE_B4`, `EXP_A_relations_only`, `EXP_B_relnorm` at three
alpha values, `EXP_C_reldrop` at three dropout rates (plus one
cross-fold validation file, `VALIDATE_EXP_C_reldrop_p0.4`, for fold 1 —
meaning fold-1 confirmation has already started for the single best
config), and `EXP_D_rellr` at three learning-rate multipliers. A
consolidated `experiment_summary_fold0.csv` and an `expanded_folds_leave_
one_match_out.json` (9 real leave-one-match-out fold *definitions*, no
trained results yet) also exist. This plan is built on that live state,
not the stale one.

## Day 1 (2026-11-01, remainder) — compute-bound track (CPU/T4, cheap)

| Time block | Action | Why |
|---|---|---|
| Now–2h | Run `EXP_C_reldrop_p0.4` (the best fold-0 config) on the remaining folds 2, 3, 4 (fold 1 is already in progress per the `VALIDATE_EXP_C` file found above). Same notebook, same cheap runtime already in use. | Directly tests whether the single strongest lead (0.1121→0.1497 mAP10, smaller train/test gap) is a fold-0 fluke or a real multi-fold effect — the highest-leverage action available, per the Phase 3 verdict. |
| In parallel (no extra compute) | Pull the real numeric contents of the 13 existing result files plus `experiment_summary_fold0.csv` into a proper vault note (this did not exist in the vault before this audit — see `29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md`'s "Open" section, now out of date against the live state above). | This is pure documentation, zero compute, and removes the exact kind of 8-10-day lag already flagged once in `INSTRUCTOR_CRITIQUE_2026-11-01.md`. |
| 2–4h | If fold 2/3/4 results for `EXP_C_reldrop_p0.4` land within this window: run the same config's immediate neighbors (`p=0.3`, `p=0.5`) on fold 0 only, to bracket whether 0.4 is near-optimal or whether the curve is still rising/falling. | Cheap (fold-0-only, same runtime) and directly answers whether more tuning is worth doing before the write-up locks in a specific dropout value. |

## Day 1 evening / Day 2 morning — documentation track (zero compute)

| Time block | Action | Why |
|---|---|---|
| 1–2h | Add the dated pointer section to `RQ2_ANSWER.md` that `ponytail-review`'s audit of the 2026-11-01 commit already flagged as missing (Must-fix #1) — link to the new decision note and the retrain results note. | This is the single concrete documentation gap already identified and not yet closed; cheap, no new analysis needed. |
| 1h | Fix the evidence-label granularity on the three notes `ponytail-review` flagged (Should-fix #2) — split `evidence: VERIFIED` into VERIFIED/REPORTED tiers matching the body text. | Cheap, prevents a future reader (or the instructor) from over-trusting a secondhand figure. |
| 1–2h | Write up whatever Day 1's `EXP_C` multi-fold results actually show (whichever direction) into `29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md`, replacing its now-stale "Open" section. | Converts the Day 1 compute result into usable, cited thesis material immediately, rather than letting it sit undocumented again. |

## Day 2 (2026-11-02) — compute-bound track, conditional on Day 1's result

**If the multi-fold `EXP_C_reldrop_p0.4` result holds (B4 clearly beats
its own baseline across most/all folds, gap stays small):**

| Time block | Action | Why |
|---|---|---|
| Morning | Run the matched B5 comparison at the same dropout setting, fold 0 first (the diagnostics notebook was built to support this — "matched B4-vs-B5 comparison under identical normalization" is already in its design scope per `AUDIT_TIMELINE_2026-11-01.md` §12). | Tests whether the regularization fix is general to relation-aware fusion or specific to B4's flat relation encoder — directly relevant to RQ2's actual question. |
| Afternoon | Draft the reframed RQ2 answer section per `PUBLISHER_VALUE_REVIEW_2026-11-01.md`'s highest-leverage recommendation, as a draft only — do not finalize until the researcher signs off, consistent with the "no defensible claim without mechanism" rule already in force. | Keeps the write-up moving without pre-empting the researcher's own judgment call on when a claim is ready. |

**If the multi-fold result does not hold (B4 gain fold-0-specific, doesn't
generalize):**

| Time block | Action | Why |
|---|---|---|
| Morning | Do not chase further dropout tuning. Move directly to `EXP_B` (relation-norm scaling) fold 2-4 confirmation instead, since it already has fold-0 numbers in hand and is the next-cheapest lead. | Avoids sinking the 2-day budget into a dead end; the plan's own feasibility filter requires re-routing to the next real lead rather than repeating the same test. |
| Afternoon | Write up the negative result plainly in the diagnostics note — a documented "this did not replicate" is still useful evidence against a specific mechanism and should not be discarded or left unrecorded. | Consistent with this project's own never-invent, never-silently-drop-a-result discipline, demonstrated repeatedly in `AUDIT_TIMELINE_2026-11-01.md`. |

## Explicitly out of scope for this 2-day window (future work)

- **The full 9-fold leave-one-match-out validation** (fold definitions exist, zero trained results). Training even one configuration across all 9 folds is a multi-hour-per-configuration task on free CPU/T4; doing it properly (not rushed) is a multi-day commitment once scaled past the single best lead above. Flagged for a dedicated future pass, not squeezed into this window.
- **A fifth round of GSR zero-offset checking.** A month of partial evidence already exists (pixel check, overlay audit, YOLO-IoU spot-check, two documented night-half counterexamples). `PUBLISHER_VALUE_REVIEW_2026-11-01.md` recommends writing up the existing evidence as a stated, bounded limitation instead of running another check — that recommendation is adopted here too; no new compute budgeted for this question in this window.
- **Resolving Objective 5's demo-build status.** Genuinely unknown per the timeline (§6); needs a researcher decision about whether it was ever in scope to begin with, not a compute task. Flagged back to the researcher, not actioned here.
- **Any new Colab Pro A100 run beyond what the diagnostics notebook already does on free CPU/T4.** The compute history in this project (Drive sync losses, account-availability changes) argues for caution before committing metered A100 time to anything beyond what's already running; nothing in this plan requires it.
