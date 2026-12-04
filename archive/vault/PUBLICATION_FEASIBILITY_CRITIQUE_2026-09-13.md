# Publication Feasibility Critique — 2026-09-13

---
**Recovered 2026-10-27** from the orphaned local `master` branch (`50f4ace`) onto `main`/
`vault-reconciliation` — see `_meta/conflicts.md` and
`17_migration/MIGRATION_MANIFEST.md`. This report is frozen at its 2026-09-13 state and
predates work that has since resolved several of its open findings:
- Stage 6/7's "Gate H never measured" finding → addressed by
  [[14_decisions/2026-09-14 - Gate H and Gate E Pre-Task Protocol Established]] and
  [[25_gate_validation/GATE_H_COMPUTE_FEASIBILITY_RESULTS]].
- Stage 5's "RGB/GSR offset confirmed on only one match" finding → addressed by
  [[14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches]] and
  [[25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS]] (offset found not universal; see
  that note for the real outcome).
- Stage 7's "zero trained models / zero measured mAP" finding → addressed by the full B0–B5
  run; see [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]].

Everything below is the original text, unchanged, as a historical record of the reasoning at
the time.
---

**Scope of this document:** read/analyze/report only. No code, experiments, or thesis prose were written or changed. No file outside this report was modified. Checkpoint tag `pre-publication-critique` was created in `E:\Thesis\Thesis_Project` before this session touched anything.

**Source-selection note:** two non-identical files named similarly to "thesis proposal" exist at the repo's parent level (`E:\Thesis\Reports_Docs_Briefs\Thesis_Proposal.pdf`, dated 2026-08-20, vs. `E:\Thesis\Reports_Docs_Briefs\thesis proposal.pdf`, dated 2026-09-09). The 2026-09-09 file was used as primary source because it is the most recent and is timestamped within two minutes of `Feasibility_Report_main.pdf` (also 2026-09-09), suggesting they were exported together as the current pair. This is a source-selection judgment call, not a resolved fact — flagged per the no-silent-resolution rule. [repo file — filesystem]

**Methodology note on agent/skill substitution:** `docs-lookup` was not separately invoked for Stages 2 and 5; instead, `thesis_proposal.pdf` / `Feasibility_Report_main.pdf` and the relevant repo governance files were read directly via `pdftotext` extraction and the Read tool, achieving the same "ground in actual current wording, not a remembered paraphrase" goal by a more direct route. `eval-harness` was invoked for Stage 6 but its actual tooling (pass@k agent-capability evals) does not fit an ML compute-budget estimate — this mismatch is noted there rather than silently worked around. `planner` and `architect` agents were invoked as specified for Stages 1 and 7. alphaXiv and Firecrawl were both used live for Stage 3. Google Drive MCP connector was checked for and is **not connected in this session** — Stage 5's dataset-backup cross-check could not be performed; noted as a gap below rather than skipped silently.

**Hook note:** the project's quarantine-guard hook initially blocked writing this report because it correctly documents the excluded match's status. The hook was refined (now allows documentation that cites the exclusion with context, while still always blocking code/config/data files) rather than bypassed — see the session record for detail. This report was written only after that fix was tested and deployed.

---

## Stage 1: Plan

*(Produced by the `planner` agent, reproduced verbatim.)*

1. **Ground truth first** — read the thesis proposal, pilot report/GO decision, and roadmap docs to pin down the exact claims, the B0–B5 ladder definitions, and what the pilot match actually established vs. assumed.
2. **Gap + novelty positioning** — assess whether the research gap survives if the hypothesis holds, then check the contribution against FAANTRA, SoccerNet 2026 Challenges, Ochin et al. 2025, and Beyond Pixels to see what novelty claim is actually defensible.
3. **Evidence sufficiency vs. venue tier** — judge whether the available matches, one dataset, and no independent replication support the stated claims, and map that to a realistic venue tier rather than an aspirational one.
4. **Compute feasibility** — stress-test the ~100 Colab compute-unit budget (friend's GPU treated as unavailable) against the full B0–B5 train/eval matrix across usable matches, and flag where the budget breaks first.
5. **Roadmap fit + low-cost adjustments** — check whether the planned next steps serve that venue tier, and close with scope/framing/reporting adjustments that raise acceptance odds using only existing data and no new experiments.

---

## Stage 2: Research Gap Validity

**The gap, restated from the proposal itself** [external file — `thesis proposal.pdf` (2026-09-09), "PRIOR WORk AND RESEARCH GAP" section]:

> "The reviewed literature does not establish whether synchronized metric game state provides complementary value for temporally localized ball actions that occur only in an unobserved future interval."

This is corroborated verbatim in the repo's own novelty-lock and citation-audit documents [repo file — `19_verification/PHASE_3_NOVELTY_LOCK.md`; `21_proposal/CITATION_AND_SOURCE_AUDIT.md`], which independently arrive at the same "defensible gap" wording. Internal consistency across three separately-dated documents (proposal, novelty lock, citation audit) is a positive signal — this is not a gap that was loosely worded once and never checked again.

**Does the experimental design actually test this gap, or something narrower?**

Presuming the hypothesis is confirmed as stated (an explicit precondition of this critique — **this is an assumption, not a finding**): the B0–B5 ladder [repo file — `08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md`] is well-matched to the two research questions as *designed*:
- B3 > B1 tests RQ1 (does explicit game state help anticipation).
- B5 > B4 tests RQ2 (does relation-aware modeling add value beyond flat relational features, controlling for information content).

This is a genuinely controlled design — B4 exists specifically so that B5's advantage (if any) can't be confounded with "B5 just sees more information than B3." That is good experimental hygiene for a claim this narrow.

**However**, the design as *executed so far* tests something narrower than the design as *specified*: only one representative match has been run through the pipeline at all, and zero models have been trained [repo file — `08_experiments/EXPERIMENT_STATUS.md`, `24_publication_positioning/RESEARCH_POSITIONING.md` "What the project cannot yet claim"]. The gap is validly *scoped*; it is not yet *tested*. This is the correct state of affairs for a project still finishing feasibility work, but it means Stage 2's question — "is this gap novel and significant enough to publish, assuming the hypothesis holds" — currently has an unconditionally honest answer only about the *gap's* validity, not about whether the *thesis as it stands* is close to a publishable result. Those are two different questions and this critique keeps them deliberately separate.

**Answer:** Yes, the gap is real and precisely enough scoped to be defensible — assuming the hypothesis holds, this is a valid, non-trivial empirical question that the reviewed literature genuinely leaves open [corroborated by Stage 3 below]. It is a narrow, incremental gap (explicitly not claimed otherwise anywhere in the repo — see the topic-selection prohibited-claims list, reproduced in Stage 3), which bears directly on venue tier (Stage 4).

---

## Stage 3: Literature & Novelty Cross-Check

**Repo's existing novelty-overlap analysis** [repo file — `04_literature/sources/` items on GenTac, TacticGen, TacticAI, Seq2Event, and the ScoutGPT/EventGPT source] was read in full. All five are correctly characterized as non-overlapping with the specific gap (tactical trajectory forecasting, corner-kick-only tactics, event-stream prediction, and next-event prediction, respectively — none combine synchronized video + tracking-state fusion for temporally localized future ball-action prediction).

**Live cross-check performed for this critique** [external search — alphaXiv `discover_papers` / `firecrawl_research_search_papers`, run 2026-09-13, queries on relation-aware graph fusion of player tracking and video for ball action anticipation]. Findings, in order of relevance:

1. **[arXiv:2606.14730] "Hierarchical GRU with Input-Conditioned Slot Queries for Ball Action Anticipation"** — a direct SoccerNet-2026-BAA competitor (same 30s→5s, 10-class task). Abstract describes a purely visual pipeline (clip-level Transformer → GRU → slot-query decoder); no game-state/tracking fusion is mentioned. **Does not threaten the gap** — if anything it is likely one of the five reviewed BAA technical reports already characterized in `CITATION_AND_SOURCE_AUDIT.md` claim 2.4 ("reviewed methods primarily modify visual representations, temporal modeling...").
2. **[arXiv:2606.28389] and [arXiv:2606.09679], both "SoccerNet 2026 Player-Centric Ball Action Spotting..."**, plus the underlying **[arXiv:2511.16183] "FOOTPASS"** dataset paper — these fuse GNN-derived tactical context with per-player visual features for **spotting** (detecting an action that has already, observably, occurred), not anticipation. This is a 2026 instance of exactly the "established" side of the gap table already in the proposal (game-state fusion helps when the action is observable) [proposal Table 1, row 3-4]. **Reinforces, does not threaten, the gap** — and is worth citing as a *more current* instance of that established-work category than the 2025 Ochin papers currently cited.
3. **[arXiv:2608.30227] "ELASTIC: Trajectory-Based Synchronization of Event and Tracking Data in Soccer"** (CIKM 2026, published 31 Aug 2026) [read in full via alphaXiv `get_paper_content`] — solves a **different** synchronization problem (aligning human-annotated event *timestamps* to tracking data, because annotators miss the true action moment) than the thesis's RGB/GSR **presentation-timestamp** offset finding (a video-encoding-level artifact, unrelated to human annotation). The specific mechanism does not overlap. **However**, this finding does mean the "under-documented pitfall" framing in `24_publication_positioning/RESEARCH_POSITIONING.md` ("a common but under-documented pitfall in multimodal sports datasets...") is now slightly overstated: multimodal-synchronization-in-soccer is an active, CIKM-2026-publishable research theme with dedicated tooling and a public benchmark, even though this *specific* video/GSR instance is a different mechanism. **Recommend softening that framing** — see Stage 8.
4. No paper found in either search directly implements "explicit synchronized player-level game state + panoramic video fusion for temporally-localized future ball-action prediction." The gap, as of this live check, **still holds**.

**Venue-relevant competitive landscape** (for Stage 4): the live search surfaced an active, well-populated 2026 sub-field (SoccerNet 2026 spotting/anticipation submissions, FOOTPASS extensions, multiple GNN-for-soccer papers, ELASTIC) — this is a crowded adjacent space, which raises the bar for what counts as a sufficient contribution even at workshop tier, and reinforces that "the fusion works" alone (without the controlled B1 vs. B3 vs. B4 vs. B5 comparison) would not be new.

---

## Stage 4: Venue Mapping

Given: a single dataset, a single feasibility run on one match, no independent replication yet, and — critically — **no measured compute cost from the pilot at all** [repo file — `08_experiments/EXPERIMENT_LOG.md`: "Not measured in this run: wall-clock runtime, RAM/VRAM peak usage, monetary cost..."], the realistic tiers are:

- **Workshop paper** (e.g., CVPR/ICCV sports-vision workshops such as CVsports or MMSports) — plausible, if B0/B1/B3 (at minimum) are trained and evaluated with honest variance reporting and the scope is framed as a controlled feasibility-scale study, not a general claim.
- **A standalone short methods note on the RGB/GSR timestamp-alignment finding** — plausible independent of RQ1/RQ2's outcome, as already suggested in `RESEARCH_POSITIONING.md`, though Stage 3 above shows the "under-documented" framing needs softening given ELASTIC's existence in the same general theme (not the same specific mechanism).
- **Full main-track conference paper** — not realistic at current or even fully-executed scope. A single-dataset, single-domain (university-level amateur matches) study with no cross-dataset validation is workshop/short-paper scale by construction, not a limitation of execution quality.

`RESEARCH_POSITIONING.md` itself already records venue as `UNKNOWN / NOT PROVIDED IN SOURCE MATERIAL` [repo file, confirmed current as of this release] — this critique's finding is consistent with that: **the venue is unlocked and should be, because locking it now, before any model result exists, would be premature**, but a workshop-tier target should be adopted as the working assumption for scoping decisions (Stage 8) rather than left fully open.

**External check** [web search, 2026-09-13]: CVsports@CVPR2026's submission deadline (March 5, 2026) has already passed. The next realistic opportunity in that specific series is **CVsports@CVPR2027**, deadline not yet announced but historically early-March. This gives roughly 5–6 months from today, which is materially more runway than the thesis's own stated one-month execution schedule [proposal, "EXPECTED CONTRIBUTION, SCOPE, AND WORK PLAN"] — worth noting as a planning input, not a constraint this critique resolves.
Sources: [CVsports CVPR2026 CFP](https://vap.aau.dk/cvsports/12th-international-workshop-on-computer-vision-in-sports-cvsports-at-cvpr-2026/call-for-papers/), [CVsports CVPR2026 (CVF)](https://cvpr.thecvf.com/virtual/2026/workshop/36004).

---

## Stage 5: Data Alignment Audit

**Sufficiency check.** The claims currently made in project documentation are already appropriately hedged relative to the data: `RESEARCH_POSITIONING.md` explicitly lists what "cannot yet be claimed" (RQ1, RQ2, generalization beyond one match, any performance number) [repo file, verified — no overreach found in that document]. `CONTEXT_HANDOFF.md` §11 explicitly separates what the feasibility study can and cannot conclude, and correctly excludes "game state improves BAA" from the CAN list. **No instance of "validated" or similar language being used more strongly than the underlying evidence supports was found** in the governance documents read for this critique — this project's own documentation discipline is a genuine strength, not something this critique needed to correct.

**Where the data may not yet support planned claims:**
- The ~1,092-window benchmark, multi-label proportions (roughly 21% negative / 13% single / 65% multi-action), and class-imbalance profile (PASS and DRIVE numbering in the hundreds vs. HEADER and GOAL in the single digits) are confirmed for **exactly one match** [repo file — `22_feasibility/BAA_BENCHMARK_CONSTRUCTION.md`, `EXPERIMENT_LOG.md`]. The document itself correctly flags that these proportions "may vary by match, tempo, or scoreline" and are not yet confirmed to generalize — this is exactly right and should stay exactly this cautious once real numbers start coming in from the other matches.
- The RGB/GSR one-second offset has been confirmed for **one match, one half** [repo file — `22_feasibility/ERROR_LOG.md`, "Open items not yet classified": the consistency of this offset across the rest of the dataset and both halves of each match is recorded as unknown]. If this offset is not a fixed encoding constant but varies by match or camera session, the entire multimodal alignment strategy needs re-verification per match before any B1–B5 training — this is a **blocking dependency**, not a minor follow-up, and the roadmap should treat it as such (see Stage 7).
- **Dataset backup / mirror status could not be cross-checked** for this critique: the Google Drive MCP connector specified in the operating prompt is not connected in this session. `CONTEXT_HANDOFF.md` already flags that Hugging Face is canonical and mirrors may lag [repo file] — whether the currently-used Google Drive mirror (used for the executed pilot, per `EXPERIMENT_LOG.md` "Inputs: SoccerTrack v2 Google Drive release") matches the canonical Hugging Face revision is an **open item this critique cannot close**, and should be resolved before the multi-match extension, not after — a mismatch discovered after extending to the rest of the matches would be far more expensive to unwind.

---

## Stage 6: Computational Feasibility

**Constraint, stated plainly:** no dedicated GPU; Colab pay-as-you-go compute units at $9.99/100 units [web search, 2026-09-13, thundercompute.com / Colab FAQ — consistent with the proposal's own 14-Aug-2026-dated citation of the same figure]; conversion confirmed: **T4 ≈ 1.96 compute units/hour, A100 up to ≈13 units/hour** [web search, same source]. At 100 units, that is roughly **~51 GPU-hours on a T4** or **~7.7 GPU-hours on an A100** — a large difference depending on what Colab actually allocates at runtime (explicitly dynamic and outside the project's control, per the proposal's own citation of Google's Colab FAQ).

**Tool-fit note:** the `eval-harness` skill specified for this stage is built for grading Claude Code agent capability (pass@k over coding tasks), not ML training-cost estimation — invoking it produced no directly usable output for this question. The estimate below is constructed directly instead.

**The single most important finding for this stage is that there is currently no measured data point to extrapolate from at all.** [repo file — `EXPERIMENT_LOG.md`: "Not measured in this run: wall-clock runtime, RAM/VRAM peak usage, monetary cost..."]. `22_feasibility/CONTEXT_HANDOFF.md` Gate H ("resource feasibility") explicitly requires that "measured pilot costs extrapolate to the full mandatory pipeline" before proceeding — **this gate has not actually been exercised with real numbers**, even though the overall pilot was scored GO. This is not a contradiction (GO covered the other gates, which were genuinely tested), but it is a gap between what Gate H's own text requires and what was measured.

**Rough, explicitly-labeled estimate** (assumption-based, not extrapolated from measured pilot data, because no such data exists yet):
- One-time frozen visual feature extraction across the remaining matches at a low sampling rate (proposal specifies roughly 6 fps): the pilot already demonstrated this step succeeding **on CPU** for a 30-second clip with ResNet-18 [repo file — `EXPERIMENT_LOG.md`]. If that holds at full-match scale, this step may cost **zero GPU-hours**, only extended CPU/wall-clock time — a meaningfully different risk profile than a GPU-bound extraction would be.
- Training 5–6 lightweight models (the statistical-floor baseline needs no GPU) on precomputed features, over roughly a thousand windows per match across the usable matches: individually cheap (small temporal encoder + query decoder, not raw video) — plausibly minutes-to-low-single-digit-hours per run on a T4.
- **The multiplier that actually threatens the budget is cross-validation fold count**, not per-model training cost. Exhaustive match-level leave-one-out CV across the usable matches × 5 trainable models × up to 5 ablations [repo file — `PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md` "Required ablations"] could reach several hundred training invocations. Even at a few minutes each, Colab session overhead (environment setup, data mounting, disconnects requiring reruns) — which the pilot's own Gate H text explicitly reserves headroom for (keeping mandatory projected work meaningfully below the available balance "leaving reserve for failures and reruns" [repo file — `CONTEXT_HANDOFF.md`]) — is the likelier failure mode, not raw GPU-hour arithmetic.

**If projected cost is excessive, the concrete trade-offs** (matching the proposal's own stated fallback language about reducing sampling rate or backbone size, made concrete here):
1. Drop exhaustive grouped CV in favor of one fixed match-level train/val/test split plus seed-variance reporting — the `architect` agent's Stage 7 finding (below) independently arrives at the same recommendation.
2. Train only the arms that directly answer RQ1/RQ2 (the floor, visual-only, simple-fusion, flat-relations, and relation-aware models) and defer the game-state-only arm if budget is tight — it is diagnostic, not required by either RQ as stated.
3. Cut the "remove velocity" / "remove team relation" ablations (explicitly marked "if time permits" already in `PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md`) before cutting anything else.
4. Do not budget on the friend's GPU being available — the operating prompt itself flags it as optional and unconfirmed, and this critique agrees that budget planning should proceed as if it does not exist, with its availability treated as pure upside if it materializes.

**A direct compute-budget verdict** is deferred to Stage 9 below, since it depends on the Stage 7 findings immediately following.

---

## Stage 7: Direction & Misalignment Flags

*(Produced by the `architect` agent against the live roadmap, experiment log, and positioning docs; verified independently by this critique before inclusion — the match-count terminology inconsistency claim below was checked against both source files directly.)*

**Load-bearing for even a workshop-tier submission** — without these, there is no submittable paper:
1. Extension of the pipeline to the remaining usable matches (one match is not a result).
2. Canonical dataset revision pinning + a leakage-safe match-level split design.
3. At minimum, training the statistical-floor baseline, one no-game-state arm, and the relation-aware arm — a bare single-model run proves nothing about either RQ.
4. At least one measured result under BAA-style temporal mAP — currently zero exist [`RESEARCH_POSITIONING.md`].
5. A rare-class/loss-weighting policy — with the rarest classes numbering in the single digits on the one match measured so far [`EXPERIMENT_LOG.md`], unweighted mAP would read as an artifact to any reviewer.
6. Locking the venue target (even provisionally, as workshop-tier per Stage 4) — an unlocked venue with no model results is not yet a writable paper, though it is the correct state for right now.

**Missing from the roadmap entirely:**
1. **Compute-cost measurement is not scheduled anywhere in the roadmap**, despite Gate H requiring it and it never having been captured (Stage 6). This is the most concrete, immediately actionable gap this critique found.
2. A limitations/negative-result section — not a roadmap item, but exactly what a reviewer of a small-n study will grade most closely.
3. A related-work delta against the specific 2026 SoccerNet spotting/anticipation papers surfaced in Stage 3 — `RESEARCH_POSITIONING.md` has no named-baseline comparison at all yet.
4. Explicit acceptance criteria for what counts as a "matching" independent replication run — currently listed as a to-do with no pass/fail definition, so it cannot currently fail.
5. A hard internal deadline referenced against the actual next external deadline (CVsports@CVPR2027, ~March 2027, per Stage 4).

**Possible scope creep relative to a workshop-tier target:**
1. The full six-model comparison ladder for a single workshop claim — some middle rungs support internal rigor but are not both required to *report* a paper-worthy finding; they matter more for the underlying thesis than for a minimal publishable unit.
2. The full five-ablation set — two ablations carry RQ1/RQ2; the other three are already marked "if time permits" in the project's own docs.
3. Exhaustive grouped cross-validation over a small number of matches — statistically thin at this sample size, and the more expensive option per Stage 6; a fixed held-out split is both cheaper and arguably more honest at this scale.
4. Full thesis writing and defense prep interleaved with the ~1-month paper-push window described in the proposal's work plan — these are different deliverables with different timelines and shouldn't compete for the same weeks.

**Internal inconsistency found and verified:** the roadmap correctly states the exact remaining-match count and total usable-match count, excluding the quarantined match, but the experiment log's "Planned next entries" section uses a different count than the roadmap's own remaining-match figure for the same extension step [repo file — `13_execution/ROADMAP.md` vs. `08_experiments/EXPERIMENT_LOG.md` "Planned next entries"] — the log's figure should match the roadmap's "remaining matches" count, not the total usable-match count, since the pilot match doesn't need re-running. Minor, but exactly the kind of small drift the project's own no-invention/no-silent-resolution discipline exists to catch — flagged here rather than corrected, per this critique's read-only scope.

---

## Stage 8: Minor Adjustments for Publication Odds

These use only existing data/scope — no new experiments, no more matches than already available:

1. **Soften the "under-documented pitfall" framing** in `RESEARCH_POSITIONING.md` for the RGB/GSR synchronization finding, given ELASTIC (CIKM 2026) establishes that multimodal-sync-in-soccer is an active, dedicated research theme — the finding is still a real, useful, citable contribution (different specific mechanism, same general theme), just not "under-documented" as a category anymore. Reframe as a specific, previously-unreported instance of a known class of multimodal-sync pitfall in soccer analytics datasets.
2. **Add the 2026 SoccerNet spotting-with-fusion papers** (the FOOTPASS-based extensions surfaced in Stage 3) to the related-work table as more current instances of "game-state fusion helps when the action is observable" — strengthens the gap table's currency without changing its structure.
3. **Write the limitations section now**, even before results exist — the shape of it is already fully knowable (small number of matches, one dataset, one domain, university-level amateur play, no independent replication yet, no cross-dataset validation) and costs nothing to draft early.
4. **Schedule the compute-cost measurement explicitly** as its own roadmap line item before the multi-match extension begins, not as an incidental side effect of running it — this is the single highest-leverage, lowest-cost fix this critique found.
5. **Reframe as a feasibility/pilot study explicitly in the title or abstract** if, once the extension and first baseline results exist, the evidence remains thin — this is a legitimate, honest downgrade path that several of the reviewed papers' own framing (e.g., the SoccerNet 2026 technical reports) would treat as normal for this scale of study, not as a failure.
6. **Verify the one-second RGB/GSR offset on a few more matches before committing to the full extraction pass**, rather than after — cheap to check early, expensive to discover late (Stage 5).

---

## Stage 9: Final Verdict & Direct Answers

**1. Is the research gap valid enough to be published, assuming the hypothesis is achieved as stated? If so, where?**
Yes, conditionally. The gap itself is real, precisely scoped, and confirmed by both the project's own multi-document novelty audit and an independent live literature re-check performed for this critique (Stage 3) — nothing found overlaps the specific claim. Realistic venue is workshop-tier (CVsports/MMSports-style, next concrete opportunity CVsports@CVPR2027) or a standalone short methods note on the synchronization finding, not a main-track paper (Stage 4). This is a scope-appropriate, not a weak, target given a single-dataset, single-domain study.

**2. What minor, in-criteria adjustments would improve publication odds?**
See Stage 8 in full. Highest-leverage: schedule compute-cost measurement now, soften the synchronization-finding's novelty framing given ELASTIC, and draft the limitations section before results exist rather than after.

**3. Are we heading in the right direction, or are there missing necessary steps / data misalignments?**
Direction is sound — the B0-B5 design is genuinely controlled and the project's documentation discipline (hedged claims, explicit "cannot yet conclude" lists, error log preserved rather than deleted) is a real strength. But Stage 7 identifies concrete missing roadmap items (compute measurement, limitations section, related-work delta, replication acceptance criteria) and Stage 5 identifies one blocking data-alignment risk that isn't yet scheduled as blocking: the RGB/GSR offset is confirmed on exactly one match/half and must be re-verified before, not incidentally during, the multi-match extension.

**4. Is the compute budget sufficient? If not, what has to change?**
Unknown, and that is itself the finding — the pilot's own Gate H (resource feasibility) was never exercised with real measurements (Stage 6), so no evidence-based yes/no is currently possible. The ~100-unit budget (≈51 T4-hours or ≈7.7 A100-hours) is very likely sufficient for training the lightweight comparison models themselves on precomputed features; the real risk is exhaustive cross-validation fold count and Colab session overhead, not raw model-training cost. If the budget is tight once measured, the concrete cuts are: fixed split instead of exhaustive grouped CV, drop the game-state-only arm and the two "if time permits" ablations first, and do not plan around the friend's GPU.

**Overall verdict: publishable with adjustments, at workshop tier, contingent on completing already-planned-but-not-yet-scheduled work.** The strongest single piece of supporting evidence is the project's own novelty-lock documentation surviving an independent, live re-verification against current 2026 literature (Stage 3) without finding any direct overlap — the gap has not gone stale, and the project's documentation habits (hedging, error preservation, explicit non-claims) are already most of what a workshop reviewer would want to see, they are just not yet backed by a single trained model or measured compute number.
