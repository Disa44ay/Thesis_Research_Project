---
type: audit
status: complete
date: 2026-11-01
evidence: "every row sourced to a vault file or a Drive primary file read this session; conflicts and gaps marked explicitly"
sources:
  - "Full extraction of this vault's 14_decisions/, 29_results_and_evidence/, 30_failures_and_fixes/, 22_feasibility/, 25_gate_validation/, 00_project_governance/, 01_goals_constraints/, 07_topic_selection/, 19_verification/, 21_proposal/, 32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28.md"
  - "Direct Drive reads: b2b5_colab_retrain/results/*.json (20 files), b2b5_retrain_*.csv (4 files), b4_diagnostics_t4/experiment_summary_fold0.csv, b4_diagnostics_t4/expanded_folds_leave_one_match_out.json"
related:
  - "[[START_HERE]]"
  - "[[KNOWLEDGE_GRAPH]]"
  - "[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]"
  - "[[INSTRUCTOR_CRITIQUE_2026-11-01]]"
---

# Audit Timeline — full project history, start to 2026-11-01

One merged, chronological, sourced record. Built by dispatching parallel
extraction passes over this vault's own files (vault-first, per this
mission's own instruction) plus two targeted Drive pulls for data the
vault did not yet have. No row here was invented; where a date is
genuinely unclear in the source, it is marked Unknown rather than guessed.

## 1. Scoping and topic selection (2026-08-10 to 2026-08-14)

| Date | Event |
|---|---|
| Unknown (pre-08-10) | Constraints locked: public/free datasets only, no local GPU, modest paid Colab allowed but not for large-scale raw-video training, recurring deployment cost must be zero, ~100-150 manual annotations max, plan around 2 of 3 team members actually active, 60/40 coding/research split (evolved from an earlier 50/50 AI-ML/backend split), Scopus publication a goal not a guarantee. (`01_goals_constraints/GOALS_AND_CONSTRAINTS.md`) |
| 2026-08-10 | Topic search locked to football ("only reconsider the domain if football candidates fail... after serious validation"); multimodality a preference, not a hard requirement; CV preferred because the thesis instructor specializes in it. (`14_decisions/2026-08-10 - Football Scope Locked.md`, `...Multimodality Is Preference Not Requirement.md`) |
| 2026-08-10 | Generic football RAG rejected (SoccerRAG already covers it); exact-30-second-prediction framing rejected in favor of short-horizon/coarse targets; broad PCBAS tactical-context gap downgraded (prior art already uses graph context). (`14_decisions/DECISION_LOG.md`) |
| 2026-08-12 | Candidate narrowed to "relation-aware multimodal BAA"; SoccerTrack v2 chosen as the dataset; BAA benchmark protocol fixed at observe-30s/predict-next-5s; raw end-to-end 4K training rejected in favor of one-time frozen-encoder feature extraction; external-AI-helper strategy set (helper findings require primary-source verification before becoming thesis evidence). |
| 2026-08-14 | Primary title locked: *"Evaluating Game-State Fusion for Short-Horizon Ball Action Anticipation in Football."* Full-scale paid compute gated behind a 10-minute pilot. |

## 2. Feasibility pilot and its real finding (2026-08-20)

| Date | Event |
|---|---|
| 2026-08-20 | Pilot run on match 117093. **A real RGB/GSR synchronization defect found**: the first downloaded panorama was a 47-frame (1.88s) invalid artifact, rejected; video frame count (67,625) vs. GSR frame count (67,650) disagreed; root cause was that the video's presentation timeline starts ~1.00s later than match time. Fixed by switching to timestamp-based alignment instead of naive frame-index equality — had this gone uncaught, "silent, systematic one-second temporal misalignment between visual and structured inputs across the entire multimodal dataset" (`22_feasibility/ERROR_LOG.md`). |
| 2026-08-20 | **Decision: GO, with strict scope control.** Explicitly: *"This decision does not claim that game-state fusion improves anticipation"* — framed from day one as testing a question, not pre-committing to a result. Caveat recorded immediately: *"feasibility evidence from one match should not be reported as full-dataset empirical validation."* |

## 3. Scaling to the full dataset and two major data-quality gates (2026-09-10 to 2026-09-24)

| Date | Event |
|---|---|
| 2026-09-10 | Match 132831 formally excluded (effective usable count 8, pending a later fix). |
| 2026-09-14 | Gate H (compute feasibility) and Gate E (multi-match offset check) pre-tasks established before starting the B0-B5 matrix; four-notebook pipeline split decided (N1-N4 + shared `common.py`), per-model notebooks explicitly rejected. |
| 2026-09-15 | **Gate H resolved**: ~5.8 min wall-clock and ~0.73 compute units per match, GPU at 0.34% utilization — CPU-only confirmed feasible for the acquisition/validation stage. |
| 2026-09-16/17 | **Gate E extension across 10 matches**: the pilot's 1-second offset held in only 14 of 20 halves, absent in 6; a *previously undocumented* ~10-second tail-loss defect found in 10 of 20 halves; one half unclassifiable. Explicit decision: *"Do not hard-code the Release 05 pilot's 1-second RGB/GSR offset as a universal constant."* This is a second, independent data-quality catch beyond the pilot's own. |
| 2026-09-22 | N1 executed. Match 132877 quarantined (whole match, not just one half): zero `<period>` XML elements for either half, plus ~10 BAS events with impossible game times (99:12-109:40). v1.0 track ran on 8 usable matches. N2 visual-feature spec locked: 5 FPS, frozen ResNet-18, 512-dim, FP16 — **the backbone was never ablated at this point**, flagged as a limitation in the decision note itself. |
| 2026-09-23 | MOT (multi-object-tracking) boxes excluded from the state branch — game state comes from GSR only. |
| 2026-09-24 | v1.2 track decisions D1-D9: separate `common_v12.py`/Drive root (v1.0 left untouched); v1.2 clock adopted; N2 features reused by row index (no GPU rerun); ball track excluded from inputs specifically to avoid a label leak (it would point at the *next* event at window end); off-pitch masking rule R4 (masks 0.002-0.140% of cells); 10-class primary / 9-class secondary scoring; extreme-case cleaning before N3 (9,972 → 9,928 windows, 19,345 cells and 393 frames flagged). |

## 4. Held-match resolution and the one still-unexplained residual (2026-09-29)

| Date | Event |
|---|---|
| 2026-09-29 | **Held-match decision ("Option B")**: 132831 excluded for cause (402 of 439 speed measurements above 12 m/s, max 34.4 m/s — a real physical-impossibility signal); 132877 released to usable after a corrected T4b test. This added 1,082 windows before the D9 cleaning pass (1,070 after), and raised HEADER's count from 23 to 27 events. **The T4b rule itself was found broken first** (see §5) and corrected post hoc, disclosed as such. **132877 H1's +12-frame residual was never explained** — carried forward as an open item through every later release. |

## 5. Bugs caught during pipeline execution (2026-09-22 to 2026-10-04)

All of the following are documented fixes, not open issues, listed because the *pattern* matters for Phase 2's judgment: this project repeatedly found its own mistakes by comparing real output against stated expectations, not by waiting for a crash.

| Date | Bug | Caught by |
|---|---|---|
| 2026-09-24 | A coordinate-bound check assumed corner-origin data; the real data is centre-origin, causing 20 false-positive warnings. A companion ball-timing test could not fail on synthetic data at all ("a validation that cannot fail on synthetic data validates nothing"). | Code review against real data shape |
| 2026-09-25 (found) | **The T4b held-match test rule itself failed its own accepted control** — a half already accepted and never held scored *worse* on the T4b metric than the held half it was supposed to be testing. The rule didn't separate held from accepted halves. | Direct comparison against a control case |
| 2026-09-29 | Figure-generation shape mismatch (`(12,)` vs `(10,)`) from a stray `+ [0, 0]` padding two extra class slots that don't exist for windows. | Runtime crash, fixed at source |
| 2026-09-30 | BAS event census overcounted by one exact-duplicate row (6,416 vs. the correct 6,415 for DRIVE). Caught and fixed before any training ran — zero impact. | Pre-training audit |
| 2026-10-02 | **Wrong time-regression target field.** `TARGET_TIME_KEY` resolution never included the correct pre-computed `normalized_time` field, silently falling back to an absolute match-clock field instead — collapsing most targets to exactly 0.0 or 1.0 with no error raised. *"A wrong but consistent target still trains"* — B0's first numbers were quietly wrong and had to be fully discarded and retrained. This is the most serious caught bug in the project: it ran clean, produced plausible-looking numbers, and was wrong. | Printed sanity check disagreeing with its own stated expectation |
| 2026-10-02 | Uncertainty-weighted loss is mathematically unbounded below (optimum goes to −∞ as loss→0); B1's weighted loss was observed going negative and still falling. Fixed by selecting checkpoints on *raw*, not weighted, validation loss. | Direct inspection of the loss curve |
| 2026-10-02 | AP sweep silently truncated at score 0.5 before ranking, for every variant except B0 (where it's intentional). | Code review |
| 2026-10-02 | Pairwise significance tests paired folds by list position, not by fold ID — a silent-mismatch risk if any variant's result list ever reordered. Never actually fired (all 30 result files existed in order), but was a real latent risk. | Code review |
| 2026-10-02 | Query budget sized only from the train fold, creating a theoretical silent recall ceiling on the test fold — guarded with an assert, never observed to fire. | Code review |
| 2026-10-03 | NaN values at absent-player slots (not zero) crashed B2/B3 training on all 5 folds at epoch 0, because masking by multiplication doesn't neutralize NaN (`NaN × 0 = NaN`). Fixed with `np.nan_to_num`; all folds retrained cleanly afterward with zero epochs actually lost (crashes were isolated per-fold). | Crash |
| 2026-10-03 | Per-class dictionary keys inconsistent between int and string representations (a JSON round-trip side effect) in two different places. | Review before final tables generated |
| 2026-10-04 | `gdown` library update (5.2.2) silently broke the folder-listing function used by the manifest loader; this specific helper function itself was never patched at the source, only worked around for that run. | Runtime failure |
| 2026-10-04 | **GSR pixel-check Run 1 was invalid and does not count as evidence**: it anchored "GSR frame 0" to video time 0.0s when both tested halves actually start at PTS ≈ 1.0s, producing a monotonically-rising (not peaked) curve. Explicitly: *"Run 1 carries no information and must not be cited."* Fixed and rerun. | Result shape disagreeing with the test's own stated expectation |

**Pattern, stated directly in the vault's own failures index**: *"Three times a run 'succeeded' while being wrong: B0 with the wrong time field, GSR check Run 1, and the T4b rule. The defence that worked each time was comparing output with what the code itself said to expect."*

## 6. B0-B5 training and the main-protocol results (2026-09-30 to 2026-10-03)

| Date | Event |
|---|---|
| 2026-09-30 | All six variants required (no dropping for time); 5-fold grouped cross-validation on the 9-match set decided — **the decision note itself already states the consequence**: "Wilcoxon minimum p 0.0625, so no comparison can reach p < 0.05" at n=5. This statistical ceiling was known in advance, not discovered after the fact. Class weights: sqrt-inverse frequency, capped at 10x (HEADER weight 6.39; full inverse-frequency, 304.9x, was rejected as overcorrecting). |
| 2026-10-01 | Model-design decisions: one config-driven model class (flags for visual/state/relations/relation-mode); capacity kept deliberately small (1.35-1.59M parameters — B1 pilot used 301.6MB of 80GB available); findings explicitly scoped to *"relations did not help at this model scale"*; Hungarian matching costs corrected from an unjustified 1.0/5.0 to 1.0/1.0; loss terms combined via learned homoscedastic uncertainty weighting; official SoccerNet scorer kept as a labelled reference only, never a head-to-head claim against FAANTRA's own published number (different dataset/domain); scope cuts made explicit (dual mAP with/without HEADER, no required ablations, one-variant API demo — **whether that demo was actually built is Unknown, not recorded anywhere read for Release 07**). |
| 2026-10-02/03 | Training completed: B0/B1 on 2026-10-02, B2-B5 on 2026-10-03. |
| 2026-10-03 | **Main-protocol mean mAP10, VERIFIED, re-derived exactly from `final_summary.json` on 2026-10-27 (no drift found)**: B0 0.0677±0.0041, B1 0.1270±0.0102, B2 0.1350±0.0129, B3 0.1334±0.0059, B4 0.1258±0.0107, B5 0.1285±0.0060. Ranking by mean: **B2 > B3 > B5 > B1 > B4**. Every informed variant is 1.86x-2.00x the statistical floor. On mAP9 (HEADER excluded), B3 (0.1439) edges ahead of B2 (0.1429) — the B2-over-B3 order on mAP10 depends specifically on the HEADER class. |
| 2026-10-03 | **Official SoccerNet-scorer numbers (also VERIFIED, re-derived without drift)** disagree with the main protocol on ordering: fold-mean puts B2 > B3 > B5 > B4 > B1; pooled puts B2 > B4 > B3 > B5 > B1. Both scorers agree B2 is first among the informed variants; they disagree on where B4 lands. *The project's own rule: "every claim names its scorer."* |
| 2026-10-03 | **Pairwise significance, n=5 folds**: all 10 Wilcoxon tests, Holm-adjusted p = 1.0 across the board; smallest raw p = 0.125 (B1 vs B3). This result was statistically guaranteed to be unable to reach conventional significance from the moment 5-fold CV was chosen (§ above) — not a sign nothing happened, a sign the test had no room to detect anything short of a perfectly consistent 5-of-5 sweep. |

## 7. RQ1/RQ2 answers as originally stated (2026-10-14)

| Date | Event |
|---|---|
| 2026-10-14 | **RQ1 answer**: "A consistent directional improvement, not statistically confirmed at n=5." B2 and B3 each beat B1 on 4 of 5 folds. |
| 2026-10-14 | **RQ2 answer**: "No overall gain at this model size and data size." B4 trails B3 by 0.0076 (ahead on 1/5 folds); B5 trails B3 by 0.0049 (ahead on 2/5). A class-conditional pattern underneath: relations help DRIVE and PLAYER SUCCESSFUL TACKLE (both about one player's position relative to another) and hurt PASS on the main protocol — but PASS's direction flips under the official scorer for B4, so the per-class story is scorer-dependent too. Sparse-data explanation tested and not supported (pair-valid density barely varies across folds, 0.3868-0.3878 — the test had almost nothing to work with). Explicit scope statement: *"Relations did not help at this model scale... Not 'relations do not help.'"* |
| 2026-10-14 | Release 07 packaged (N1-N4 as executed); vault link repair (59→9 unresolved links, the 9 being a known pre-existing table-cell artifact in one file); git tag v0.7.0 **decided** but, as later discovered (§9), never actually created at this point. |

## 8. The undocumented parallel workstream and its causal diagnostics (2026-10-18 to 2026-10-20, surfaced 2026-10-28)

| Date | Event |
|---|---|
| 2026-10-18 to 2026-10-20 | A second workstream ran directly against Drive, **not captured in any processed chat log and not discovered until a Drive-folder inventory on 2026-10-28** — an 8-10 day documentation lag on real analysis work. It produced: match-level significance at n=9 matches (bootstrap CIs now exclude zero for B1-vs-B2 and B1-vs-B3, directionally supportive though still not formally significant at Holm p=1.0, smallest raw p=0.0742); a PASS/DRIVE confusion-error taxonomy (the two classes are adjacent in ground truth 23-25% of the time within 1 second, explaining much of the confusion); a train/test generalization-gap check (all 15 gap values within ±0.013 mAP10 — no overfitting signal); and **causal ablation probes that directly diagnosed the RQ2 result**: zeroing the state input hurts B2 (−9.1%) and B3 (−15.6%) far more than zeroing the visual input hurts B3 (−7.5%) — state carries more signal than visual in fusion. But **B4 barely reacts to zeroing either modality** (−4.7% state / −0.3% visual) — mechanistically because its relation branch dominates the fused output by raw scale, not learned preference (effective contribution relations=0.719/state=0.221/visual=0.060 at the time). This is the finding that led directly to the normalization fix in §10. |

## 9. Backbone/FPS probes and a methodology self-correction (2026-10-24 to 2026-10-26)

| Date | Event |
|---|---|
| 2026-10-24 to 2026-10-26 | Small probe (2,886 windows, not the main 9,928) comparing 6 frozen backbones: ResNet-18 scored highest (mean AP 0.1653), narrowly ahead of ViT-B/16 (0.1641), clearly ahead of ResNet-34/MobileNetV3/EfficientNet-B0/ResNet-50. A companion FPS comparison initially suggested a 10fps accuracy edge — **investigated and retracted**: driven entirely by a single HEADER-class ranking flip in one fold, a fragile n≈1-event artifact. |
| 2026-10-25/26 | **Backbone/FPS decision locked**: ResNet-18 @ 10 FPS for the fusion model going forward — resting on temporal-resolution and compute-cost reasoning only, explicitly *not* an accuracy claim (per the retraction above). ResNet-50 and ViT-B/16 explicitly ruled out; MobileNetV3-Large held as fallback. |
| 2026-10-26 | **A separate methodology problem found in the same probe family, and locked as a project-wide rule**: future backbone/FPS comparisons must use pooled/out-of-fold AP, not per-fold-averaged AP, because one low-support class (again, HEADER) can swing a whole fold's average. **The backbone probe's own "ResNet-18 scores highest" claim used exactly the flagged method** — downgraded from supportive evidence to an open question two days later (2026-10-28), by the same project, on its own initiative. |

## 10. Vault reconciliation, the compute conflict, and a Drive-based cross-session bridge (2026-10-27/28)

| Date | Event |
|---|---|
| 2026-10-27 | Git/vault housekeeping: an orphaned `.claude/` capability layer and `AUDIT_FIX_LOG.md` recovered from a stale `master` branch onto `main`, by explicit researcher instruction. |
| 2026-10-28 | **A real documentation gap discovered**: every `claude/`-prefixed citation throughout the vault pointed to the claude.ai Desktop Project's own internal document store, which is structurally unreachable from a Drive-only CLI session — confirmed by direct, repeated, zero-hit Drive searches. **Designed and built a one-way Drive bridge (`claude_sync/`)** specifically to close this gap, with a standing rule to write a ledger entry and update a shared status file at the end of any session that changes something. |
| 2026-10-28 | **Compute-source conflict found and partially resolved**: a 2026-10-17 memory note said Colab Pro compute was "almost entirely used up, no large retraining feasible" — in apparent tension with an in-progress plan to retrain B2-B5. Resolved for the in-progress N2 10fps re-extraction specifically (confirmed running on local CPU, not the Colab account, via direct Drive timestamp evidence: 16 of 18 halves done, not the Desktop side's stale "10 of 18" snapshot). The B2-B5 *retraining* question itself was narrowed, not resolved, at this point — the researcher stated the A100 account would **not** be used, a third separate device would be used instead (see §12 for how this actually played out). |
| 2026-10-28 | `v0.7.0` tag: discovered to never have existed at all (not merely unpushed, as a memory note had claimed) — created and pushed only after this discovery, with researcher go-ahead. A real example of a *decision* existing in writing without the corresponding *action* ever having happened — caught only by directly checking git, not by trusting the record. |
| 2026-10-28 | Several existing notes corrected same-day based on the Desktop-side backfill: a caveat added to the backbone probe (§9); a caveat added to the GSR zero-offset note (two night halves, 117092_half2 and 117093_half1, show GSR box overlays landing on empty pitch on direct visual inspection — a real, not just statistical, misalignment signal, standing alongside the supportive pixel-check evidence rather than resolving it). |

## 11. N2 feature re-extraction completed, twice (2026-10-28/29)

| Date | Event |
|---|---|
| 2026-10-28/29 | Two parallel re-extraction passes completed under the v1.2 track: 10fps (finished 2026-10-28, 18/18 halves) and **a unified, single-code-version 5fps pass (finished 2026-10-29, 18/18 halves)** — the first time this project had a fully v1.2-native feature set at both frame rates for every match (previously 8 of 9 matches' 5fps features were reused from the older v1.0 extraction). |

## 12. The B2-B5 retrain: normalization fix, Colab Pro A100, and an open regression (2026-10-23 to 2026-11-01)

| Date | Event |
|---|---|
| 2026-10-23 | **Normalization-fix diff written** (not yet applied): `BAAWindowDataset` had applied *no normalization at all* to position, velocity, or relation-vector inputs — not broken code, a missing step. Real per-fold stats: relation-vector means ~26 against state means ~0.2-1.0, a 25-30x raw-scale gap, directly explaining the §8 fusion-dominance finding as a scale artifact rather than (necessarily) a learned preference. Fix: real z-score normalization from real train-only per-fold stats, with required re-masking of padded/invalid slots afterward. |
| 2026-10-31 | Researcher bought a new Colab Pro subscription, making the shared A100 account available again — **resolving an apparent contradiction with the 2026-10-28 "third device" plan**: both statements were accurate for their own date; the compute situation changed in between, confirmed directly by the researcher. |
| 2026-10-31/2026-11-01 | **B2-B5 retrained on Colab Pro A100** (`N3_Train_B2B5_ColabPro_Retrain.ipynb`), bundling the normalization fix with the unified 5fps features into one pass. 5 folds × 4 variants = 20 fold-runs, all QA-reload-reverified (diff < 1e-6) after every save, B1 untouched. One incident: `B2_fold0`'s files were lost to a Colab-Drive-FUSE write-verification gap (the local cache confirmed a write that Google's backend hadn't actually persisted before a disconnect) — caught, isolated to one file, correctly re-run; not a systemic defect. |
| 2026-11-01 | **Retrain results, VERIFIED by direct download and decode of all 20 result files**: mean mAP10 — B2 0.1452 (+0.0102 vs. original), B3 0.1320 (−0.0014), B4 0.1204 (−0.0054), B5 0.1268 (−0.0017). **Ranking by mean is identical to the original run: B2 > B3 > B5 > B4**, every delta inside the original run's own per-fold spread — a genuine second independent confirmation of the main result on fixed inputs. |
| 2026-11-01 | Normalization outcome: learned task weights shifted measurably for B2 and B5 (the variants with the largest raw-scale state/relation inputs relative to architecture), barely for B3/B4 — consistent with a real input-scale change. Fusion-contribution shares shifted too: **B4** relations 0.719→0.396 (visual rose from 0.060→0.442); **B5** relations 0.208→**0.588** (a majority, the opposite direction from B4). Neither B4 nor B5 beat B3 on mAP10 after the fix regardless. |
| 2026-10-31/2026-11-01 | **Researcher's standing correction, verbatim**: an earlier draft proposed treating the regression as a citable negative finding ("removing scale-dominance doesn't uniformly improve accuracy, can hurt it"). *"We dont know why it happened so its not defensible."* This instruction overrides any closed reading of the result, in either direction, anywhere in this vault or the write-up, until an isolated mechanism test exists. |
| 2026-11-01 | `N3_B4_Diagnostics_T4.ipynb` built specifically to close the gap (branch-dropout ablation, relation-normalization scaling, per-branch LR/weight-decay, matched B4-vs-B5 comparison, expanded leave-one-match-out validation). An atomic-save patch was added pre-emptively to this notebook's own checkpoint step, closing the same failure class as the `B2_fold0` incident before any compute was spent on it. |

## 13. Fresh diagnostic results, pulled directly from Drive this session (2026-11-01)

This is new data this audit surfaced — not previously in any vault note before this mission.

| Config | Fold-0 test mAP10 | Train mAP10 | Train/test gap |
|---|---|---|---|
| BASELINE_B4 | 0.1121 | 0.1303 | 0.0182 |
| EXP_A relations-only | 0.1078 | 0.1184 | 0.0106 |
| EXP_B relnorm α=0.0 | 0.1018 | 0.1180 | 0.0162 |
| EXP_B relnorm α=0.5 | 0.1188 | 0.1326 | 0.0139 |
| EXP_B relnorm α=1.0 | 0.1178 | 0.1228 | 0.0050 |
| EXP_C reldrop p=0.0 | 0.1154 | 0.1271 | 0.0117 |
| EXP_C reldrop p=0.2 | 0.1319 | 0.1566 | 0.0247 |
| **EXP_C reldrop p=0.4** | **0.1497** | 0.1576 | **0.0079** |
| EXP_D rellr 0.1x | 0.1143 | 0.1297 | 0.0154 |
| EXP_D rellr 0.3x | 0.1149 | 0.1246 | 0.0097 |
| EXP_D rellr 1.0x | 0.1078 | 0.1221 | 0.0143 |

**A real, concrete lead**: relation-branch dropout at p=0.4 raises B4's fold-0 test mAP10 from 0.1121 (baseline) to 0.1497 — a 33% relative gain — while *shrinking*, not growing, the train/test gap compared to lower dropout settings. This is consistent with the relation branch having been overfitting/dominating the loss in a way regularization directly addresses, independent of any normalization question. **This is fold-0 only; there is no multi-fold confirmation of this pattern yet.**

Separately, the notebook's expanded leave-one-match-out validation has only reached the *fold-definition* stage: 9 real splits (one per match, held-out matches 117092 through 132877) exist with their train/test sample-ID lists, but **no trained results exist for any of them yet** — this phase is scaffolded, not executed.

## 14. Self-corrections surfaced during this session's own review (2026-11-01)

Listed because Phase 2's judgment needs the full pattern, including this audit's own process.

- A Claude-Code-generated plain-language summary made three errors, caught by a Desktop-side review: it wrongly declared the normalization-fix reasoning "missing" (it existed in the claude.ai Project's own store, now mirrored to `claude_sync/`); it wrongly declared the 5fps-vs-10fps mismatch "unresolved" (it was resolved — B2-B5's fusion architecture requires matching sequence length, so it can't yet consume the separately-completed 10fps features — just not mirrored where this session could see it); and it stated "relations don't help" as a closed finding when it is explicitly open (§12).
- This same session invented an unverified notebook name (`N3_Train_B2B5_LocalRetrain.ipynb`) to paper over an apparent contradiction, then caught and retracted it once a primary source made clear there was only ever one retrain notebook.
- A code-level audit of this project's own `.claude/` automation tooling (not thesis code) found the codebase unusually well-hardened, with one real low-likelihood security gap (a DNS-rebind TOCTOU in a URL-import feature) and one minor shell/Python duplication risk.
- A review of the vault-documentation commit that added the §12 material found one real inconsistency not yet fixed as of this audit: `RQ2_ANSWER.md` — the file this vault's own reading order points readers to for "do relations help?" — was never updated with a pointer to the 2026-11-01 "no defensible claim yet" decision, despite that decision explicitly declaring it supersedes exactly this kind of standing claim.
