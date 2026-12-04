---
type: decision
status: decided
date: "2026-11-08"
release: "Release 11"
decided_by: "researcher (title chosen and locked in chat, 2026-11-08); RQ wording and answers drafted by Claude from VERIFIED evidence"
evidence: "every answer below cites a VERIFIED vault note or raw file"
supersedes:
  - "[[14_decisions/2026-11-07 - Thesis Title Changed To State Over Pixels]] (title only; its file-propagation record stays valid history)"
  - "[[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]] (RQ wording only; its raw-verified fact corrections stay valid)"
related:
  - "[[14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches]]"
  - "[[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]]"
  - "[[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]"
  - "[[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]"
  - "[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[22_feasibility/MATCH_132831_CALIBRATION_DEFECT]]"
---

# Decision: final thesis title and research questions

## Final title (locked)

> **State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football**

*Amended 2026-11-08, same day, at the researcher's request: word order changed from "…Relation Encoding in Football Ball Action Anticipation" to "…Relation Encoding for Ball Action Anticipation in Football". The change is stylistic: it removes the "Football Ball" repetition and keeps the searchable task name "Ball Action Anticipation" intact. Propagated to 27 files.*

Title lineage, oldest first:
1. *Evaluating Game-State Fusion for Short-Horizon Ball Action Anticipation in Football*
2. *When Does Structure Hurt? Diagnosing Multimodal Redundancy and Relational Inductive Biases in Ball Action Anticipation*
3. *State Over Pixels: Efficient Kinematic Bottlenecks and Relational Regularization in Multi-Agent Action Anticipation* (2026-11-07)
4. *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding in Football Ball Action Anticipation* (2026-11-08, first lock)
5. **This title** (2026-11-08, amended wording)

Do not reuse 1–4 anywhere.

## Why this title

- The question mark keeps the "State Over Pixels" hook without claiming state beats video. That comparison is a trend only: 4 of 5 folds, not significant.
- "Efficient" was dropped: no compute was measured, and B1 has 1,410,191 parameters against 1,349,967 for B2.
- "Kinematic Bottlenecks" was dropped: no bottleneck concept is tested.
- "Relational Regularization" was dropped: dropout is a single-fold result.
- "Multi-Agent Action Anticipation" was dropped because it is broader than the study. "Football Ball Action Anticipation" matches the task and the vault's BAA terminology. This closes the open terminology question in the 2026-11-07 note: BAA stays.
- Each of the three phrases maps to one RQ: Data Pitfalls is RQ1, Modality Use is RQ2, Relation Encoding is RQ3.

## Research questions (final wording) and their fact-checked answers

**RQ1 (Data pitfalls).** Which data problems in SoccerTrack v2 must be fixed before video and game state can be used together for anticipation?

*Answer:*
- A 1-second offset at the start of the video stream held in 14 of 20 halves and was absent in 6, so it cannot be hard-coded as a constant.
- About 10 s of video is missing at the end of 10 of 20 halves.
- Match 132831 has two swapped calibration keypoints and is excluded.
- The ball track is interpolated between annotated events, so at the end of a window it points at the next event. This is a label leak by construction, so it is excluded from inputs (D4).
- After alignment, a pixel check supports zero offset (both test halves peak at shift 0). It does not establish this for every half: two night halves show visible misalignment, and a YOLO-vs-GSR audit of one half matched 41% of boxes.
- Sources: [[14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches]], [[22_feasibility/MATCH_132831_CALIBRATION_DEFECT]], [[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]], [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]].
- *Not measured:* how much any defect would change model scores. The ball leak is argued from construction, not measured.

**RQ2 (Modality use).** What does a model that combines video and game state actually use from each input: what it shows, or how it changes over time?

*RQ2 sharpened 2026-11-08 so that it points at the new part (content vs order). That game state helps at all is already known for action detection (Ochin et al. 2025).*

*Answer:*
- In the fused model B3, zeroing the video costs 15.6% mAP10, but shuffling its frame order costs only 0.8%.
- Shuffling the game state costs 14.3%, and zeroing it costs 7.5%.
- The model uses the video's content but almost not its order, and it uses the order of the game state.
- Corrupting the state at increasing fractions lowers B2/B3 in a graded way (roughly flat to 0.5, then falling). The B1 control is exactly flat.
- State-only B2 (0.1350) is ahead of video-only B1 (0.1270) on 4 of 5 folds, not significant. At the 9-match level the bootstrap CI excludes zero, but Holm-corrected p = 1.0.
- Sources: [[29_results_and_evidence/CAUSAL_ABLATION_PROBES]], [[29_results_and_evidence/RQ1_ANSWER]], [[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]].
- *Scope:* frozen per-frame ImageNet ResNet-18 features. The game state is annotated, so the state results are an upper bound for automatic tracking.

**RQ3 (Relation encoding).** Does adding player-to-player relations help, and does the answer depend on how they are encoded?

*Answer:*
- B4 and B5 receive the same relation information: 595 pairs × distance, same-team flag and relative speed.
- In the 9-fold leave-one-match-out experiment with matched normalization:
  - B5 0.1410 ± 0.0128 > B3 0.1347 ± 0.0090 > B4 0.1229 ± 0.0156;
  - B4 is significantly worse than B3 (t p = 0.0191, Wilcoxon p = 0.0195) and than B5 (t p = 0.0119, Wilcoxon p = 0.0078);
  - B3 vs B5 is not significant.
- So relations help or hurt depending on encoding. The flat encoding hurts, and the graph encoding gives no significant gain.
- Per class (main protocol, both scorers), DRIVE and PLAYER SUCCESSFUL TACKLE gain from relations, and PASS falls under the main protocol.
- Sources: [[29_results_and_evidence/RQ2_ANSWER]], [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]].
- *Not established:* why B4 is worse.
- *Exploratory lead only:* relation-branch dropout at rate 0.4 raised B4 from 0.1121 to 0.1497 on fold 0, with the rate chosen on that fold.

## Claim limits that apply everywhere

- Never say "efficient", "<5% compute", ">95% of momentum", "bottleneck", or "scale dominance caused".
- Never call dropout a fix, and never attach p < 0.02 to it.
- Name the scorer for every ranking. Scope to 9 university-level matches, frozen ResNet-18, single seed, and models of 1.35–1.59M parameters.

## Game-state source (verified 2026-11-08 from the SoccerTrack v2 paper, arXiv:2508.01802 HTML, §2.1)

- Player positions and identities "were supplied by the BePro system synchronised to the video". The authors inspected them visually in spot checks.
- "No quantitative audit of positional accuracy or identity consistency was performed."
- The files contain no ball or referee annotations, and the GSR boxes are placed from pitch positions rather than drawn by hand.
- Events also come from BePro, mapped by hand and then manually checked against video.
- OUT is synthesized before each restart tag, so roughly a fifth of OUT events follow fouls (dataset authors' statement).

**Wording rule:** call the game state "provider tracking data (BePro), spot-checked, not audited". Never call it hand-annotated or ground truth. Results may not transfer to automatic video-based GSR. An earlier chat message said "annotated by hand"; that was wrong and is corrected here.

## Novelty position (from the 2026-11-08 prior-work scan, `Work/prior_work_scan_2026-11-08.md`, key papers re-checked on arXiv)

**Not novel:**
- Game state helping action detection. Ochin et al. 2025 (arXiv:2502.15462) fuse game state and video with GNNs and report improved metrics.
- SoccerTrack v2 itself trains a spotting model on trajectories with and without the ball track.

**Novel to our knowledge.** The scan was not exhaustive, so always write "to our knowledge":
- (a) A controlled video vs game state vs relation-encoding comparison for anticipation. FAANTRA (Dalal et al. 2025, arXiv:2504.12021) is video-only.
- (b) The content-vs-order (zero vs shuffle) modality probe in this setting. The scan found no paper using it.
- (c) The flat vs graph relation-encoding result with the same information.
- (d) The SoccerTrack v2 timing defects (1 s start offset in 14 of 20 halves, about 10 s tail loss in 10 of 20) and the ball-track label leak for anticipation. Neither the dataset paper nor any scanned paper reports them.

## Publication target

See `Work/publication/possibilieties_ranking_and_verdict.md`, rewritten 2026-11-08 from SCImago-verified data. First target: IJCSS (Q2). Backup: Machine Vision and Applications (Springer, Q2).

## Amendment 2026-11-08 (later the same day): code audit of every run, locked by the researcher

The researcher asked for the best researcher-perspective answer to four open questions. All four were decided and locked. The basis was a code audit of `N3_Train.ipynb`, `N3_Prep_FIXED.ipynb`, the retrain notebooks, ablation notebooks 01/08/09 and `N3_B4_Diagnostics_T4_FIXED_2026-11-01.ipynb`; see [[29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08]].

**Corrections to facts stated above:**
- **"Shuffle" swaps windows, not frames.** It replaces an input with another window's input from the same batch of 16 consecutive test windows (notebook 01). Notebook 09 used a whole-test-set derangement, for B4/B5 only. It never reordered frames in time. Every "frame order" / "how it changes over time" claim is withdrawn.
- **The dose-response probe removes players.** It removes (masks) an increasing share of the present players. It does not add noise.
- **B2/B3 state input is position and velocity only**, with presence used as a mask. Role and team are not inputs.
- **B4 and B5 do not see the same information.** B4 gets 595 pairs × (distance, same-team flag, relative speed). B5 gets one masked self-attention layer over raw position and velocity, with no pair features and no team.

**Locked decisions:**
1. **RQ2 wording:** "What does a model that combines video and game state actually use from each input: information about the current moment, or only general context?" Answer: removing the video costs 15.6% mAP10, replacing it with a nearby window's video costs 0.8%, and replacing the game state costs 14.3%. So video works as general scene context, and the moment-specific information comes from the game state.
2. **RQ3 framing, option A:** state openly that B4 and B5 differ in input and encoder, and that B4 was worse despite having more information (team membership). RQ3 wording is unchanged. "Relation Encoding" in the title is kept, read as how relations are built and encoded.
3. **Dropout is a contribution, worded as "recovery to parity":**
   - It improves B4 on 8 of 9 leave-one-match-out folds, from 0.1229 to 0.1374 (paired t p = 0.028; exact Wilcoxon p = 0.055).
   - It reaches the level of B3 (0.1347) and B5 (0.1409), not above them.
   - Never call it "a fix" or "significant" without the Wilcoxon caveat.
4. **Ablations before normalization:** state as a limitation (B3 changed 0.1334 → 0.1320 after normalization). Not rerun.

**Title:** unchanged. *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football.*

**Novelty item (b)** becomes "the remove-versus-replace probe". **Item (c)** becomes "an unregularized flat encoder of pair features is worse than no relations, and regularization recovers it".

## Introduction locked; literature review written (2026-11-08)

- **Introduction locked by the researcher** (Overleaf `chapters/01_introduction.tex`, mirrored to `latex/sections/01_introduction.tex`).
- **Literature review written** (`chapters/02_literature_review.tex`, mirrored to `latex/sections/02_related_work.tex`; the old main_edu related work is backed up in the session scratchpad only). It cites 29 works:
  - 10 directly aligned works, each with what we took from it: FAANTRA, SoccerTrack v2, SoccerNet, SoccerNet-v2, SoccerNet GSR, Ochin et al., FUTR, DETR, Kendall et al., Wang et al.
  - 19 method and tool works, each tied to its use in the code.
- **Sources:** every entry was checked against an official page or arXiv; see `Work/litreview_paper_verification_2026-11-08.md`.
- **Weaker sources:** Spearman 2018 content is supported only by the author's own description, and Pech-Pacheco author names come from catalogue entries.

## Superseded 2026-11-11

Title replaced; see [[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]]. RQs unchanged.
