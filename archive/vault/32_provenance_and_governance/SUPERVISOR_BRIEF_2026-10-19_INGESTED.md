---
type: synthesis
status: active
date: 2026-10-19 (document date); ingested 2026-11-01
evidence: "document content REPORTED (researcher-supplied PDF, not independently re-derived from primary Drive files at the time of this ingestion); cross-checked against this vault's own already-VERIFIED notes where they overlap, and every overlap/match/gap below is marked"
sources:
  - "Supervisor_Brief_2026-10-19.pdf, supplied directly by the researcher 2026-11-01 (author line: 'WH-52 :: JP')"
related:
  - "[[WALKTHROUGH_2026-11-01.docx]]"
  - "[[AUDIT_TIMELINE_2026-11-01]]"
  - "[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]"
  - "[[30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE]]"
  - "[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]"
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
---

# Supervisor Brief, 2026-10-19 — ingested and cross-checked

A plain-language status brief, three pages, prepared for a supervisor
meeting on 2026-10-19. This is a real prior-state snapshot of the project
one day *before* the causal-ablation workstream (§8/§10 of
`AUDIT_TIMELINE_2026-11-01.md`) was discovered in this vault, and four
days before the normalization-fix diff was written. It shows this
project had already independently reached the same mechanistic
explanation this vault later re-derived from raw Drive files — a genuine
convergence, not something invented for this ingestion.

## What matches this vault's own VERIFIED record exactly

- **The relation-branch scale-dominance mechanism.** The brief states
  B4 underperforms because "its relation branch's raw output has a much
  larger scale than the video or state branches, so a flat, unnormalized
  combine step lets it dominate the result, even though the model didn't
  learn to prefer it." This is word-for-word the same mechanism this
  vault's own `BUG_NO_NORMALIZATION_STATE_RELATION_SCALE.md` documents,
  with the exact same numbers (relations=0.719 of effective contribution).
- **Ruled-out alternative causes.** The brief says redundancy,
  overfitting, and "insufficient combine-function capacity" were each
  tested and ruled out before settling on scale-dominance. This vault's
  `CAUSAL_ABLATION_PROBES.md` independently has the matching data: the
  fusion-mechanism check (gated vs. MLP combine, B3/B4/B5) and the
  train/test gap check (`TRAIN_TEST_GENERALIZATION_GAP.md`, all 15 gaps
  within ±0.013 mAP10).
- **The pass/dribble (PASS/DRIVE) confusion.** The brief's "the model
  confidently confuses two specific actions (pass and dribble)... present
  in every variant" matches `ERROR_TAXONOMY_PASS_DRIVE.md`'s PASS/DRIVE
  ground-truth adjacency finding exactly (plain-language "dribble" = this
  vault's "DRIVE" class).
- **The inherited-threshold near-miss.** "A confidence cutoff carried
  over from an earlier project stage almost made it look like the model
  was detecting nothing at all" matches `BUG_AP_SCORE_THRESHOLD.md`'s AP
  sweep truncation bug exactly.
- **The multiseed re-checks.** "Re-run two borderline findings with a
  second random draw" matches `CAUSAL_ABLATION_PROBES.md`'s multiseed
  shuffle robustness checks, including the one explicit retraction
  recorded there (B5's single-seed shuffle-visual delta, retracted as
  noise).

## What the brief flagged as a plan, now confirmed executed

| Brief's plan (2026-10-19) | Status as of this vault's own record |
|---|---|
| "Re-test significance using 9 matches instead of 5 folds... the notebook for this is built and in progress now." | **Done the next day.** `MATCH_LEVEL_SIGNIFICANCE_N9.md` is dated 2026-10-20 — one day after this brief — and was independently re-derived from the raw CSV again on 2026-10-28 with an exact match. |
| "Normalize the three input signals properly, then re-test the combined model." | **Done, 13 days later.** The normalization-fix diff was written 2026-10-23, applied in the 2026-11-01 B2-B5 retrain — see `BUG_NO_NORMALIZATION_STATE_RELATION_SCALE.md` and `B2_B5_RETRAIN_2026-11-01.md`. |
| "Re-run two borderline findings with a second random draw to confirm they're real." | **Done**, same 2026-10-18/20 workstream — see `CAUSAL_ABLATION_PROBES.md`'s multiseed section. |
| "Rewrite our findings into one clear, consistent write-up." | **In progress, this session.** This is the explicit purpose of `WALKTHROUGH_2026-11-01.md` and the other 2026-11-01 audit deliverables. |

## A real discrepancy, flagged rather than silently resolved

The brief states: *"Video and game-state data are correctly time-matched:
checked directly, not assumed — a dedicated alignment test across all 18
usable halves (720 paired samples) confirms the two sources line up in
time."* This reads as a clean, complete confirmation.

This vault's own `GSR_ZERO_OFFSET_PIXEL_CHECK.md` — built from primary
Drive files, independently re-verified multiple times — is **more
hedged**: a small pixel check "supports zero offset, does not establish
it"; a visual overlay audit covers 9 of 18 halves as supportive; a
YOLO-IoU spot-check on a single half shows a much weaker ~41% match rate;
and **two specific night halves (117092_half2, 117093_half1) show GSR
box overlays landing on empty pitch on direct visual inspection** — a
real, documented counterexample, not a statistical artifact.

**This session does not resolve this tension in either direction.** It is
possible the brief's "720 paired samples across all 18 halves" refers to
a different, more complete test than what's captured in this vault's own
notes (in which case the vault is simply missing that primary result and
should ingest it) — or the brief's plain-language summary overstates a
more partial result for a non-technical supervisor audience. Flagged
for the researcher to clarify, not guessed at.

## New detail from this brief, not previously in this vault

**B5's relation branch has a distinct problem from B4's**: the brief
states B5's relation encoder is genuinely redundant with the state
branch, "because B5's relation encoder consumes the same raw player
positions and velocities as the state branch, just processed
differently" — confirmed directly, not assumed. This is a different
failure mode from B4's scale-dominance and was not previously written
down anywhere in this vault's own notes. It usefully explains why the
2026-11-01 retrain's fusion-contribution numbers moved in *opposite*
directions for B4 (relations share down, 0.719→0.396) and B5 (relations
share up, 0.208→0.588, a majority) under the identical normalization fix
— B4's problem (scale-dominance) was directly addressed by normalization;
B5's problem (redundancy with state) is a different thing normalization
alone would not fix, and may be why B5's relations share rose instead of
falling.
