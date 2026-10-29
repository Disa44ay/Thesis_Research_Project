---
type: synthesis
status: active
release: "Release 08 (post-reconciliation)"
date: 2026-10-28
evidence: "mixed — every claim below is labeled VERIFIED, SECONDARY, HYPOTHESIS or UNKNOWN per START_HERE's table"
sources:
  - "Drive Thesis_Project_v12/claude_sync/CURRENT_STATE.md (file id 1g-W0AnfdYweYPyPMQDL2ZkYQNtQjTTlf), read 2026-10-28"
  - "Drive Thesis_Project_v12/claude_sync/CHAT_LEDGER.md (file id 10nKnhA1eOV9knvAXSOBRT20P6pZwIjv5), read 2026-10-28"
  - "Drive Thesis_Project_v12/claude_sync/SYNC_WATERMARK.md (file id 1xO6n0FnFu0w5uWtUip3jswSL53DVxLlw), read 2026-10-28"
  - "Drive Thesis_Project_v12/claude_sync/memory/overview.md (file id 1DBfJkGM7q8au-X08degOHlYM6TlN_eE4), read 2026-10-28"
  - "Drive Thesis_Project_v12/claude_sync/memory/ways-of-working.md (file id 1nVIw09dbL_8hxRYEkrLVB8bhwdo25wq-), read 2026-10-28"
  - "This CLI session, direct verification 2026-10-28: git tag/remote check, Drive n2_visual_10fps_full/checkpoint.json"
related:
  - "[[00_project_governance/CURRENT_STATE]]"
  - "[[00_project_governance/MASTER_STATE_2026-10-28]]"
  - "[[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]]"
  - "[[32_provenance_and_governance/SOURCE_STORES_MAP]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[29_results_and_evidence/BACKBONE_CHOICE_PROBE]]"
  - "[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]"
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
---

# Master state — synthesis of the claude.ai Project (via claude_sync) and this vault's own direct verification

**What this file is**: the first ingestion of the `claude_sync/` bridge
(designed and backfilled 2026-10-28, see
[[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]] v3), merged with
what this CLI session independently verified the same day. It exists so
nothing the Desktop backfill wrote is left unrecorded in this vault, and so
every open conflict between the two sides is visible in one place. It lives
here (alongside the protocol and source-map notes it directly extends)
rather than under `00_project_governance/`, where
[[00_project_governance/MASTER_STATE_2026-10-28]] is kept only as a pointer
stub to here.

**What this file is NOT**: a replacement for
[[00_project_governance/CURRENT_STATE]] (which stays as-is, never-modify per
project rule), and not a full copy of the claude.ai Project's own internal
record — that record (126+ docs, `claude/CHAT_LEDGER.md` with 35 rows,
daily addenda, `FILE_REGISTRY.md`, `MULTI_CHAT_PROTOCOL.md`) is itself
**not reachable from this vault's tooling**; `claude_sync/` is a condensed,
one-way summary of it, written by the Desktop side, not independently
re-verified by the CLI side except where noted.

## 1. Identity, literature, and novelty claim (mostly new to this vault)

[SECONDARY, from `memory/overview.md`] The researcher is referred to as
**JP** throughout the claude.ai Project's own records (their own first-person
voice in their messages). This is an internal working name used in Project
docs, not a disclosure — [[00_project_governance/PROJECT_RULES]]'s privacy
rule (author name/student ID blank in AI-accessible proposal documents)
still applies to the formal thesis document; this note does not change that.

Exact literature anchors with arXiv IDs, newly precise (the vault already
has `SOURCE -` notes for all but one of these — cross-reference, don't
duplicate):
- FAANTRA — Dalal et al., CVsports/CVPR Workshops 2025 ([[04_literature/sources/SOURCE - FAANTRA 2025]])
- SoccerNet 2026 Challenges Results — Cioppa et al., arXiv:2607.07320 ([[04_literature/sources/SOURCE - SoccerNet Challenges 2026]])
- SoccerTrack v2 — Scott et al., arXiv:2508.01802 ([[04_literature/sources/SOURCE - SoccerTrack v2 2025]])
- Ochin ICPRAM 2025, arXiv:2502.15462 ([[04_literature/sources/SOURCE - Ochin Game State Action Detection 2025]])
- Ochin "Beyond Pixels" / ACIVS 2025, arXiv:2505.09455 ([[04_literature/sources/SOURCE - Beyond Pixels 2025]])
- Ochin FOOTPASS / CVIU 2026, arXiv:2511.16183 ([[04_literature/sources/SOURCE - FOOTPASS 2025]])
- **New to this vault**: **GTATrack** (Jian et al., arXiv:2602.00484) — winner
  of the SoccerTrack Challenge 2025 (STC2025, run by the dataset's own
  creators), the only other paper found using SoccerTrack v2 at all, and it
  only addresses multi-object tracking (HOTA), not GSR or BAA/BAS. This is
  the evidence behind the vault's existing novelty claim ("likely first
  SoccerTrack-v2 BAA+state-fusion work") — **no `SOURCE -` note exists for
  GTATrack yet; this is a real gap, left for the literature pipeline to close
  properly rather than hand-written here.**

## 2. Accounts and infrastructure (clarifies prior ambiguity in this vault)

[SECONDARY] Three Google accounts/devices, by design:
- `lethimcook.wh52@gmail.com` — owns `Thesis_Project_v12` on Drive (CONFIRMED
  this session: this is also where `claude_sync/` itself was created).
- `armanmahmud003@gmail.com` — a friend's Colab Pro account, used to train
  the real B0–B5 checkpoints (`N3_Train.ipynb`, the 25 `.pt` checkpoints, the
  canonical result JSONs).
- A second physical device, running Colab in **local-runtime** mode via
  Drive for Desktop, doing the in-progress N2 10fps re-extraction (section 4).

[SECONDARY] As of the 2026-10-24 revision to Colab workflow rules in
`ways-of-working.md`: **JP's own account is on the free-tier T4** (limited
GPU runtime hours) — relevant to the compute conflict in section 4 below.

**Confirmed, not just plausible, 2026-10-28** [SECONDARY, from
`memory/areas/v12_track.md`, researcher-confirmed per that file, not this
session's own inference]: "the managed/A100 GPU the researcher has access to
can only be used for the actual training step, not preprocessing." The N2
10fps re-extraction runs on a second physical device — local CPU only (8
cores/16 threads, 14.9GB RAM, **no GPU**), via Colab's local-runtime mode —
and **does not touch the Colab Pro compute-unit budget at all**. See the
updated section 4.

## 3. What's already VERIFIED in this vault and needed no new work

Cross-checked against `overview.md`'s own account of B0–B5 training and
found consistent with, not contradicting, what this vault already has
VERIFIED directly from Drive result files:
[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]],
[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]],
[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]. The bug chain
`overview.md` describes (Hungarian-match weight 1.0/5.0→1.0/1.0, unbounded
homoscedastic loss, wrong `TARGET_TIME_KEY`, NaN leak in pos/vel, AP
score-threshold truncation, query-budget-from-train-fold-only) matches this
vault's own [[30_failures_and_fixes/FAILURES_INDEX]] bug notes exactly,
confirmed from a fully independent source — no action needed there.

## 4. The open conflict: compute budget vs. in-progress retraining prep

**Flagged by the Desktop side, not resolved by either side — flagging here
too, with a direct finding of my own.**

- [SECONDARY, 2026-10-17] Memory states Colab Pro compute units are "almost
  entirely used up... no large retraining or redo of the B0-B5 pipeline is
  feasible going forward."
- [SECONDARY, 2026-10-25/26] A locked decision changes the fusion model's
  visual backbone to **ResNet-18 @ 10 FPS** (not 5 FPS), which only matters
  if B2–B5 get retrained on the new 10fps features — implying a retrain is
  planned.
- [VERIFIED by this CLI session, 2026-10-28, direct Drive read]: the N2 10fps
  re-extraction (`artifacts/n2_visual_10fps_full/checkpoint.json`) is at
  **16 of 18 halves done** (not the Desktop side's last-seen "10 of 18," which
  was a stale snapshot from 2026-10-27T17:10Z) — only `128058_H1`/`128058_H2`
  remain, and this session's own `run_log.jsonl` read (same day) shows their
  raw panorama videos finished downloading at 07:05 UTC this morning. **This
  extraction is actively, currently running — it is not stalled.**

**Narrowed, then resolved by the researcher directly, 2026-10-28**: the
extraction itself was never in tension with the 2026-10-17 "compute almost
exhausted" note — it runs on local CPU, not the Colab Pro account, confirmed
in section 2 above. **The retraining question is now answered**: the
`armanmahmud003@gmail.com` A100 account's budget is NOT being used for
B2–B5 retraining — the researcher is instead running it on a **third,
separate GPU device they manage personally** (not Colab-hosted). The
researcher will supply the training code; a person operating that device
runs it; results are written to the **same `Thesis_Project_v12` Drive
folder**, so everything stays in one place regardless of which device
produced it. [STATED by the researcher, 2026-10-28 — this is a new fact,
not previously in any source either Claude side had read.]

## 5. Decisions and findings new to this vault (not yet cross-checked against 14_decisions/, left as follow-up)

- **Backbone/FPS LOCKED 2026-10-25, re-confirmed 2026-10-26**: ResNet-18 @ 10
  FPS for the fusion model. An initial FPS=10 accuracy claim was investigated
  and **retracted** — it was driven by a single HEADER-class ranking flip in
  one fold. The FPS=10 choice now rests on temporal-resolution reasoning and
  compute-cost data only, **not an accuracy claim**. ResNet-50 and ViT-B/16
  explicitly ruled out; fallback is MobileNetV3-Large.
- **Methodology change LOCKED 2026-10-26, NOT YET IMPLEMENTED**: switch
  future linear-probe evaluations from per-fold-averaged AP to pooled/
  out-of-fold AP, specifically to prevent single-low-support-class ranking
  flips (the same HEADER issue above) from swinging a fold average.
  **This vault's own
  [[29_results_and_evidence/BACKBONE_CHOICE_PROBE]] used per-fold-mean AP —
  the exact method this locked decision is moving away from, for the exact
  reason stated.** Resolved same day: that note now carries an explicit
  caveat downgrading its "ResNet-18 scores highest" claim from supportive
  evidence to an open question pending re-derivation on pooled/out-of-fold
  AP (see that note's own "Caveat added 2026-10-28" section) — question 2
  below is answered, not just asked.
- **N10 raw-input-scale audit** [SECONDARY]: state/relation branch inputs are
  genuinely ~11–12x larger in raw magnitude than visual embeddings — a real,
  measured fact. Explicitly does **not** fully explain B4's known
  "72%-effective-contribution" imbalance alone, since B3's and B5's
  post-projection branch weights are separately confirmed balanced. This
  sharpens (doesn't contradict) the SECONDARY note already in
  [[29_results_and_evidence/CAUSAL_ABLATION_PROBES]] about B4's fusion-
  mechanism capacity check.
- **Two night halves** (117092_half2, 117093_half1) show GSR box overlays on
  **empty pitch** beside players on direct visual inspection — this matches,
  and gives the human-readable version of, what this vault's
  [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]] already recorded
  from the raw `score_shift` statistic (one of these two halves' own
  statistic catches it, the other doesn't). Added to that note as a named
  counter-example, same day.
- **15 of 18 halves' overlays regenerated to `docs/images/thesis/05_alignment/`**
  (2026-10-20/21) for a visual audit [SECONDARY] —**resolved same day by
  direct Drive listing: all 18 halves have a rendered overlay figure
  (.png + .pdf)**, created 2026-09-29 through 2026-10-26. The earlier "15 of
  18" and this vault's own "9 OK + 3 skipped = 12, 6 missing" (from
  `n11_overlay_checkpoint.json` alone) were both undercounts of the image
  folder itself — the gap is in that one checkpoint file's structured
  "supports" log, not in whether the images exist. Question 3 below is
  answered.
- **`117093` is easier for every backbone** (fold index 4, backbone
  comparison) — flagged as an unexplained pattern, not investigated. Not yet
  touched by this vault.

## 6. Direct corrections to things this vault should not trust at face value

- **`RESEARCH_TRACKER.xlsx` and `BAA_B0-B5_Results.xlsx` in the claude.ai
  Project's own file store are STALE** relative to current numbers — a
  corrected rebuild was delivered to the researcher 2026-10-16 but never
  re-uploaded to the Project or Drive. **This vault's own [[29_results_and_evidence/RESULTS_WORKBOOK]]
  note already treats the workbook as a secondary, not authoritative source
  — confirmation added to that note same day.** Separately: this session used
  the Drive **RESEARCH_TRACKER Google Sheet** (a different file from the
  `.xlsx`, id `1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0`) throughout
  Phase 3 as a cross-check, not as ground truth — every number this vault
  marked VERIFIED was re-derived directly from the underlying result JSON/CSV,
  not trusted from that sheet, so this staleness warning does not retroactively
  weaken anything already marked VERIFIED here.
- **Git tag `v0.7.0`**: memory says "decided 2026-10-14... had not been
  pushed to either remote" as of 2026-10-16/17. **VERIFIED by this session,
  2026-10-28, direct check**: the tag did not exist **locally or on either
  remote**, in either `Thesis_Project` or `Reusable_Research_OS` — it was
  never created, not just unpushed. **Researcher confirmed go-ahead
  2026-10-28; created and pushed to `Thesis_Project`** (annotated tag on
  `vault-reconciliation`'s tip, commit history up to and including this
  session's reconciliation work — `git push origin v0.7.0` succeeded).
  **NOT YET done for `Reusable_Research_OS`**: that repo's `main` branch has
  a large pile of uncommitted modified and untracked files (not touched by
  this session, pre-existing) — tagging a commit there before understanding
  what that uncommitted work is would be reckless. Flagged to the researcher
  as a separate blocker, not resolved here.
- Notebooks N5 through N11 and the backbone/FPS probe notebooks **exist only
  as files delivered to the researcher via chat, not on any Drive account and
  not in the Project's own file store.** If this vault ever needs their code
  (not just their output artifacts, which this vault already has read
  directly from Drive), it is not retrievable from here — ask the researcher
  whether they still have the delivered files locally.

## 7. Questions for the researcher to relay back to the Desktop chat (or answer directly here)

1. ~~Compute conflict (section 4)~~ — **answered by the researcher directly,
   2026-10-28**: the N2 10fps extraction never drew on the Colab Pro budget
   (confirmed local-CPU-only). For the actual B2–B5 retraining, the
   `armanmahmud003@gmail.com` A100 account is **not** being used — the
   researcher is running it on a **third, separate GPU device they manage**,
   with results written into the same `Thesis_Project_v12` Drive folder.
   See section 4's update.
2. ~~BACKBONE_CHOICE_PROBE.md's methodology~~ — **answered same day, see
   section 5**: a caveat was added directly rather than left pending.
3. ~~The missing 6 of 18 GSR overlay halves~~ — **answered same day, see
   section 5**: all 18 images exist; the gap was only in one checkpoint
   file's structured log.
4. ~~GTATrack citation~~ — **answered same day**: `SOURCE - GTATrack 2026.md`
   added to `04_literature/sources/` (commit `0c1bb95`).
5. ~~FILE_REGISTRY.md equivalent~~ — **answered same day**: researcher said
   yes. Created `claude_sync/FILE_REGISTRY.md` (Drive file id
   `1Vs6zqvFv2hh7WTlDv9LDldvC8dIqOtt1`) listing every file this vault has
   confirmed on Drive during Phase 3, plus what's confirmed NOT reachable
   from Drive at all. Standing rule going forward: add a new entry there the
   same turn a new file location is confirmed, same discipline as the
   Desktop side's own `claude/FILE_REGISTRY.md`.

## 8. Update 2026-10-29: N2 5fps full re-extraction complete

[VERIFIED by this session, 2026-10-29, direct Drive read of
`artifacts/n2_visual_5fps_full/` (folder id `1uMMGaKjQvV6T4OzkhqLwjt_hBh2VjkyP`)]
The second N2 re-extraction pass — 5 FPS visual features, started
2026-10-28 ~17:33 UTC (see section 4's 10fps entry for the first pass,
which finished 18/18 on 2026-10-28) — is now also **complete: 18 of 18
halves present**. All 9 matches (117092, 117093, 118575, 118576, 118577,
118578, 128057, 128058, 132877) have both `H1.npz` and `H2.npz` in the
folder; no `checkpoint.json` was present, so completeness was confirmed by
direct enumeration of the 18 distinct `<match>_<half>.npz` filenames rather
than a checkpoint log. Last file written: `132877_H2.npz`, modified
2026-10-29T09:00:27.970Z — taken as the completion timestamp.

This gives the vault a fully v1.2-native feature set (both 5fps and 10fps)
for all 9 matches for the first time. Previously, 8 of the 9 matches'
5fps features were reused from the older v1.0 extraction track (only the
10fps pass had been fully re-run under v1.2 for all matches) — see
section 4 above and `memory/areas/v12_track.md`'s historical note (via
[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28|this file's
own section 2]]) for that prior state. `FILE_INTEGRITY_SHA256.txt`
regenerated and this file / `_meta/progress.json` updated same day.

## History

Written in full by one CLI session, then briefly collapsed into a pointer
stub at [[00_project_governance/MASTER_STATE_2026-10-28]] by a second,
concurrently-running CLI session that independently arrived at the same
synthesis and judged this location (alongside the protocol/source-map notes
it extends) the better home — then the file was accidentally deleted by a
third pass and restored here verbatim from what had already been read into
context, same day, 2026-10-28. No content was lost; this is the convergent,
single copy both sessions settled on.
