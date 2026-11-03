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

## 9. Update 2026-11-01: B2–B5 local retrain — all 20/20 folds VERIFIED, and the `claude/live/` vs `claude_sync/` gap has recurred

[VERIFIED by this session, 2026-11-01, direct Drive download+decode of all 20
result JSONs in `b2b5_colab_retrain/results/` (folder id
`1x6Wz50OiyS4T6AQu0lppvyl8msH2gYsv`)]

A pasted Desktop-chat transcript (2026-11-01) reported that the local B2–B5
retrain on the researcher's separate GPU device (see section 7, item 1 —
compute budget was narrowed there, not resolved, pending this confirmation)
had finished all 20 fold-runs, with a `B2_fold0` Drive-sync-loss-and-redo
incident along the way, and that work had moved on to
`N3_B4_Diagnostics_T4.ipynb` (a screening grid, plus an atomic-save patch).
This session does not treat a Desktop-chat paste as sufficient on its own —
every number below was independently pulled and decoded from the primary
JSON files on Drive, not taken from the paste.

**Fold-existence check**: `B2_fold0`–`B2_fold4`, `B3_fold0`–`B3_fold4`,
`B4_fold0`–`B4_fold4`, `B5_fold0`–`B5_fold4` — all 20 files exist. Confirms
"20/20 complete" directly (this vault's own most recent snapshot, carried
over from before this retrain finished, had said far fewer).

**B2_fold0 sync-loss incident**: `B2_fold0_result.json` was created
2026-10-31T23:36:13Z, *after* `B2_fold1`–`B2_fold4` (created between
16:46:29Z and 17:58:13Z the same day) — an out-of-order creation pattern
consistent with the reported incident (fold 0 lost and re-run). Its
metrics are in-range for a B2 fold (not an outlier), so nothing in the
numbers themselves suggests the redo produced a degraded result.

**All 20 `metrics.map_10class` values, read directly from each file**:

| Fold | B2 | B3 | B4 | B5 |
|---|---|---|---|---|
| 0 | 0.1260294606 | 0.1324462322 | 0.1130544227 | 0.1203658271 |
| 1 | 0.1353427089 | 0.1298712999 | 0.1144889847 | 0.1159063837 |
| 2 | 0.1503488882 | 0.1335986455 | 0.1241912236 | 0.1262140624 |
| 3 | 0.1349939457 | 0.1277217663 | 0.1139257863 | 0.1317500114 |
| 4 | 0.1794527517 | 0.1363468922 | 0.1365274686 | 0.1396178281 |
| **mean** | **0.1452** | **0.1320** | **0.1204** | **0.1268** |

Source file ids (Drive, `b2b5_colab_retrain/results/`): B2 fold0–4 =
`1EmJk6osVuk034vcVAPbDbbYYi2Bdkkmw`, `1EPAfbtQMfhZY2DQKNhf0Q8ne-074ssvC`,
`1kO6ervnnygYfo8jSX4sDwXfW2v6B9y7P`, `1_f6kreynThYaPKrsT0YTqaUAkbclhKuE`,
`1ETy3NXE36tcacRbIH2d7iindHEGwuPAN`; B3 fold0–4 =
`1X-Nelmz3rR0q60vxbYs1UDqwG5wEbSk9`, `1EUaFyIBE0Lvyxm_0VfLoFdtMzWHalmQG`,
`1tSReNify-Qauku5YvTfy2wnZjemWY7Ya`, `13KJm9ImerHGYwfyejpY0jnP4GpmCwhLH`,
`1wDk9ZQAdPupW7bn7BrhPaSwkr-WDtTcw`; B4 fold0–4 =
`1LnPlPXBJ8ncY6vveK13NiMPhjfSd3ANc`, `14SPKzPqAw40-i5dlwnHizD07IKRMe_Ha`,
`1Sh3MsYy04xPDWIWQIa4nDs8DR0GBOg58`, `1n9TEVZiJVFTMmhvmQ46VZG1PFA22l_dY`,
`19vnuEeiaR4O3anLo43u8VOxdsXEyRsl7`; B5 fold0–4 =
`1rRPxrDLo2-RUWew28D9CyR7lhw8h_neq`, `1TzqLF_J-fTXJwU_yre4wHPG4nHRAOeWF`,
`1xqVWv2e1GT5q4Rf9SVR9VQddVlGP1KQs`, `1J1lMZCZ-PjDhN8By2pZw_lOWbCXgF_fG`,
`158tUd3DhXc7nOBAQBJzZ9ZBNOfMCMvh3`. All read `unified_5fps_visual_dir =
.../artifacts/n2_visual_5fps_full` — i.e. this retrain genuinely consumes
the 5fps feature set this vault tracked to completion on 2026-10-29 (section
8 above), not stale features.

**Comparison against [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]'s
canonical numbers** (same metric, independently-run training, not the same
run — this is a second, separate run of the full matrix, not a correction
to the first):

| Variant | Canonical mean mAP10 | This retrain's mean mAP10 | Δ |
|---|---|---|---|
| B2 | 0.1350 ± 0.0129 | 0.1452 | +0.0102 |
| B3 | 0.1334 ± 0.0059 | 0.1320 | −0.0014 |
| B4 | 0.1258 ± 0.0107 | 0.1204 | −0.0054 |
| B5 | 0.1285 ± 0.0060 | 0.1268 | −0.0017 |

Ranking by mean is **identical in both runs: B2 > B3 > B5 > B4** (the
canonical file's own §"Ranking by mean" line, section 73-75 of that note).
Every per-variant delta is well inside the canonical run's own per-fold
spread (compare each Δ above to that variant's ± in the left column). This
is a second independent run of the full B2–B5 matrix landing within
noise of the first, on the variant ranking that matters for RQ1/RQ2 — a
genuine, additional piece of evidence for robustness, not yet written into
`B0_B5_MAIN_PROTOCOL_RESULTS.md` itself (that file's own scope is the
original run; this note is the right place for a second run's results until
the researcher decides whether/how to merge them).

`N3_B4_Diagnostics_T4.ipynb` diagnostics (the reported next step, a
screening grid plus an atomic-save patch): checked
`b4_diagnostics_t4/results/` (folder id `1wusImMAPQe73VPVgRQbBDVzdnPQ6thKE`)
and `crashes/` (folder id `1qs1QbkyvpO9DVyNN4Mcc0c4PA35dJuvW`) — both empty,
consistent with "just started" (folder created 2026-11-01T01:03:25Z). Not
independently verified beyond that; no results exist yet to verify.

**The recurring gap**: the same pasted transcript showed the Desktop side
creating `claude/B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md`,
`claude/live/CLAIM_2026-11-01_0125Z_b2b5-retrain-b4-diagnostics.md`, and
`claude/MULTI_CHAT_PROTOCOL_ADDENDUM_2026-11-01_CHECK_BEFORE_NEW.md`, plus
updating `claude/FILE_REGISTRY.md` with a new "Live claims" table — all
inside the claude.ai Project's own internal store. Confirmed again this
session (repeat Drive search, zero hits for any `claude/`-prefixed path):
**this is exactly the gap `claude_sync/` on Drive was built to close on
2026-10-28, and it has recurred** — the Desktop side's new coordination
files are not in `claude_sync/`, so this CLI session still cannot read them
on its own. Recommended fix, to pass back to the researcher/Desktop side:
either mirror `claude/B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md` and the two
new protocol/claim files into `claude_sync/` (or have the researcher paste
them), and add a `claude_sync/ledger/CHAT_2026-11-01.md` entry plus a
`claude_sync/FILE_REGISTRY.md` update — the same standing rule section 7
item 5 already established, which the Desktop side has evidently not yet
applied to its own newest files.

## 10. Update 2026-11-01 (scheduled check): undocumented old-vs-new comparison artifacts found alongside the verified folds

[Found by the daily `check-n2-5fps-extraction` scheduled task, same day as
section 9, by diffing Drive's `b2b5_colab_retrain/` listing (folder id
`1KJnHRaJNJMtgKRYPXDODvsIfmoOjmqZA` — the parent of the `results/` folder
section 9 already verified) against everything this vault had on record.]

Eight files sit directly in `b2b5_colab_retrain/` (not `results/`), all
created 2026-11-01T00:04Z–00:27Z — before section 9's own commit
(01:40Z) but not mentioned there or anywhere else in this vault (a repo-wide
grep for each filename returned zero hits before this entry):

- `b2b5_retrain_comparison.csv` (`1qca9jG3n2bTR-dpALxgSs32oBlkv1tQi`) — per-fold old vs new `map10`/`map9_no_header`, B1–B5
- `b2b5_retrain_train_test_gap.csv` (`1swCB-pImwTMXAuSPdlTwxv-UR5v1SaS8`) — per-fold train/test `map10` gap, B2–B5
- `b2b5_retrain_task_weights.csv` (`1npzVmmpTzMYCnpNW83Q1bz6K1anm1RWV`) — old vs new learned task-weight values (actionness/class/time), B1–B5
- `b2b5_retrain_thesis_summary_table.csv` (`1v_KrwWyUhn44AGjBM9fkuVl8tkoeRzsS`) — full per-fold table incl. fusion-contribution columns, B1–B5
- `b2b5_retrain_map10_comparison.png` (`17ynjq3LoxZbsjvRUNHgtonB09Hgz68Kq`)
- `b2b5_retrain_perclass_ap_comparison.png` (`17vcdDwad0dtrkZLSCsXuirT8p0LKEkjg`)
- `b2b5_retrain_loss_curves.png` (`1ElP2p8TGXnuOdadbubvyA0mO_XEjobly`)
- `b2b5_retrain_fusion_contribution.png` (`1aWO65naFeM1EeXDQAi5a2b77NyRkcNr0`)

These are a packaged old-vs-new delta analysis over the same 20 folds
section 9 verified, plus a thesis-ready summary table — results-chapter
material, not raw output. Cross-check against section 9's independently
read numbers: `b2b5_retrain_comparison.csv`'s B2 fold0 "new" `map10` =
`0.12602946055336234`, an exact match to section 9's table — confirms the
"new" column is the same verified retrain, not a different run.

Generated by `N3_Train_B2B5_ColabPro_Retrain.ipynb`
(`1mhhdFT4JDZ61pRuZ3LqtB7XueG9eHGQu`, parent folder id
`1nTH0TbRUT8s8PlxSaAaVHlT4zfy9eT84`) — a different notebook from
`N3_Train_B2B5_LocalRetrain.ipynb` already tracked in section 9 — last
modified 2026-11-01T00:26:56Z, immediately after the last PNG above.

**Not verified by this session**: the provenance of the "old" baseline
each CSV compares against (which prior run it is, and whether it is the
same baseline section 4's open conflict or `B0_B5_MAIN_PROTOCOL_RESULTS.md`
refer to) was not traced. Flagged as a follow-up for whoever next reads
these files in full, rather than guessed at here.

## 11. Update 2026-11-01: corrections from the Desktop side, retraction of a premature claim, and what section 10's own CSVs resolve on their own

**Context**: a Claude Code session drafted a plain-language summary of the
whole thesis for the researcher and sent it to the Desktop side for review.
The Desktop side replied with two corrections and one serious objection.
Checked here against this vault's own evidence (primary files on Drive),
not taken on trust, per this vault's standing rule.

**Correction 1 — normalization-fix reasoning "doesn't exist anywhere."**
Overclaimed. The Desktop side names `claude/NORMALIZATION_FIX_DIFF_2026-10-23.md`
as the doc that explains it — a `claude/`-prefixed path, so still not
reachable from this CLI session directly (same recurring gap as section 9).
**But** this session independently pulled `b2b5_retrain_task_weights.csv`
(section 10's own file, id `1npzVmmpTzMYCnpNW83Q1bz6K1anm1RWV`) and found
real, measurable support for *something* changing between the old and new
runs: mean learned task weights (actionness/class/time) dropped for B2
(0.92/0.94/0.98 → 0.84/0.85/0.87) and dropped more sharply for B5
(1.00/1.01/1.06 → 0.81/0.81/0.83), while B3 and B4 barely moved. A shift of
this shape is consistent with an input-scale change (e.g. a normalization
fix) affecting the state/relation pathway more than the pure-fusion
pathway — but this is this session's own inference from the numbers, not a
read of the actual fix. **Status: HYPOTHESIS, not VERIFIED** — the
normalization-fix document itself still needs to be mirrored into
`claude_sync/` before this can be confirmed.

**Correction 2 — the 5fps-vs-10fps mismatch "isn't resolved."** Accepted as
a real correction. The Desktop side's explanation (B2–B5's fusion
concatenates branches, requiring identical sequence length T; the state/
relation features were built at the 5fps grid, so 10fps visual features
are architecturally incompatible with B2–B5 as currently built; only B1
could take 10fps as-is) is a specific, falsifiable technical claim this
session cannot independently check without reading the actual model code —
not available here. Consistent circumstantial evidence this session *can*
see: `b2b5_retrain_comparison.csv` (section 10) marks B1 as
`is_retrained_this_run = False` with only an "old" column — i.e. this run
genuinely did not touch B1 at all, which fits a story where B1 could have
moved to 10fps but wasn't part of this particular retrain's scope either
way. **Status: REPORTED**, plausible and consistent with what's visible,
not independently verified against source code.

**Objection — "relations don't add anything" stated as closed.** Correct,
and this session retracts that framing. `b2b5_retrain_thesis_summary_table.csv`
(section 10, id `1v_KrwWyUhn44AGjBM9fkuVl8tkoeRzsS`) has per-variant
`fusion_contrib_*` columns this session had not read closely before: B4's
relations branch is attributed 39.6% of fusion contribution (visual 44.2%,
state 16.2%), and B5's relations branch is attributed **58.8%** (visual
30.1%, state 11.1%) — yet neither B4 nor B5 outperforms B3 (no relations
branch) on mAP10. A branch credited with the majority of a model's fusion
contribution while that model does not win on accuracy is exactly the kind
of result that needs the ablation the Desktop side describes
(`N3_B4_Diagnostics_T4.ipynb`: branch-dropout ablation, encoder comparison,
normalization scaling) before anyone treats either direction — "relations
help" or "relations don't help" — as established. **Any prior wording in
this vault's own notes that reads as a closed finding on this point should
be read as superseded by this entry** until that diagnostic notebook
reports.

**Resolved by this session, without needing the Desktop side**: section
10's own open follow-up ("provenance of the 'old' baseline... not traced")
— checked directly against
[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]: B2's five "old"
map10 values in `b2b5_retrain_comparison.csv` (0.1225, 0.1542, 0.1361,
0.1238, 0.1384) match that file's canonical B2 row exactly, fold for fold.
**"Old" = the original main-protocol run already in this vault, VERIFIED,
not a mystery third run.**

**Still open, passed back to the Desktop side** (would need the actual
`claude/`-prefixed documents mirrored into `claude_sync/` to close, per the
standing rule section 9 already asked for and which has not yet happened):
the normalization-fix diff itself; the full "CRITICAL FINDING 2026-10-28"
text in `memory/areas/v12_track.md`; current status of
`N3_B4_Diagnostics_T4.ipynb` (empty as of this session's last check,
2026-11-01 early); the pooled/out-of-fold AP methodology decision's
full text (referenced in section 5's caveat, never itself mirrored); the
Wilcoxon n=5-folds significance ceiling (p ≈ 0.0625 structural floor,
referenced by the Desktop side, not found anywhere in this vault — a
genuine gap, not yet resolved either way); and the QA reload-reverify
discipline note.

## 12. Update 2026-11-01: the three mirrored docs read in full — VERIFIED detail, one self-correction, and one real unresolved contradiction

[VERIFIED by this session, 2026-11-01, direct `read_file_content` of all three
Drive files the Desktop side mirrored into `claude_sync/` this same day:
`NORMALIZATION_FIX_DIFF_2026-10-23.md` (id `1GWcjapSmUrH6zRHf8j41P4Qzzv_mLNdSFg4EhDzKfNE`),
`B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md` (id `19TmDZ9pHvhjcUkwnevPUJiHf48rJSrGAXFpxAAmaTo4`),
`CLAUDE_CODE_SUMMARY_CORRECTIONS_2026-11-01.md` (id `1uuLhYJ4vVGkv_yJ9tRes4vCqivb6zCop-o1F1XK_wRA`),
plus `FILE_REGISTRY_ADDENDUM_2026-11-01.md` (id `1YwyH4q7zvmvewscj_A6fNiyF0Dbc6gdghI2NDSnBZOg`).
This closes the specific gap section 9/11 flagged — these are the real
mirrored docs, read directly, not relayed.]

**The mirroring itself, confirmed real**: a Drive search for each filename
found all four files sitting in the `claude_sync/` folder (parentId
`1uUpCttmN8bkS0ePMay5MjOCEy6JZumYA`), created 2026-11-01T02:29–02:33Z. Not
taken on the Desktop side's word — checked directly.

**Normalization fix, now VERIFIED in full detail**: before the fix,
`BAAWindowDataset` applied **no normalization at all** to position,
velocity, or relation-vector inputs (`norm_stats=None` was the only
behavior that existed — not broken code, a missing feature). Real per-fold
stats show why this mattered: relation-vector means sit around 26 while
state means sit around 0.2–1.0 — a 25–30x scale difference. Fed raw into a
fusion model, the larger-scale branch dominates the fusion weights
regardless of actual predictive signal. An earlier diagnostic
(`N3_FUSION_HYPOTHESIS_RESULTS_2026-10-18.md`, not in this vault) had
already found and labeled this: B4's **old** effective fusion contribution
was relations=0.719 / state=0.221 / visual=0.060, flagged at the time as
"scale-dominance, not learned preference." The fix adds real z-score
normalization `(x − mean) / (std + 1e-6)` from real train-only per-fold
stats, applied after NaN-cleanup and before padding, with re-masking
after normalization (required — otherwise padded/invalid slots pick up
`-mean/std` instead of staying zero). This directly confirms this
session's own section 11 hypothesis (the task-weight shift implied an
input-scale change) was correct, and gives the actual mechanism instead of
an inference from the numbers.

**B2_fold0 incident, full root cause now VERIFIED**: the Colab runtime
disconnected mid-run; on reconnect, B2_fold0 retrained from epoch 0 while
every other fold correctly skip-resumed. Root cause: Colab's Drive FUSE
mount only verifies a write reached the local FUSE cache, not that
Google's backend actually persisted the bytes before disconnect — a real,
isolated sync-loss on exactly one file, not a systemic resume-logic
defect. A matching atomic-save patch was added to the new diagnostics
notebook pre-emptively for the same reason.

**Fusion-contribution numbers — convergence, not a conflict**: the
Desktop-authored doc marks "Claude Code's" 39.6%/58.8% figures (section 11
above) as REPORTED-not-CONFIRMED on its side, since it hasn't independently
checked them against the xlsx. From this session's own side, those numbers
are **VERIFIED** — they were read directly out of the real
`b2b5_retrain_thesis_summary_table.csv` on Drive (section 10), not
invented or relayed. Both sides reached the same numbers independently
through different primary files (this session: the CSV; the Desktop
side's own diagnostic: the qualitative direction, "relations' share moved
in opposite directions for B4 vs. B5," without restating exact percentages
per its own Never-Invent discipline) — a genuine cross-check, not a loose
end.

**The researcher's own standing position, now on record verbatim**: an
earlier Desktop-side draft proposed a claim ("removing scale-dominance
doesn't uniformly improve accuracy, and can hurt it") as possibly
defense-ready. **The researcher rejected this directly: "we dont know why
it happened so its not defensible."** This is the standing instruction —
no claim in either direction about B4/B5's regression vs. B3 is
defense-ready until `N3_B4_Diagnostics_T4.ipynb`'s mechanism tests land
(branch-dropout ablation, per-branch LR/weight-decay, B4-vs-B5 under
identical normalization, expanded leave-one-match-out validation). As of
the mirroring pass, its fold-0 screening grid had 3 of its experiments
done (`BASELINE_B4`, `EXP_A_relations_only`, `EXP_B_relnorm_alpha0.0`) with
one more mid-run; the consolidated comparison (its own Section 6) and the
expanded multi-fold validation (Section 9) had not run yet.

**Wilcoxon n=5-fold ceiling, now explained, not found as a standalone
doc**: this is a general documented fact living inside the still-unreached
`claude/FILE_REGISTRY.md`'s "LOCKED DECISION" section (tied to the
2026-10-26 backbone-comparison test), not a separate note — p ≈ 0.0625
two-sided is the best any n=5-folds paired Wilcoxon test can reach even
under a fully consistent 5-of-5 effect. Explicitly **no actual significance
test has yet been run on this retrain's own B3-vs-B4/B5 difference** —
this is cited as a general structural ceiling on method, not as evidence
that nothing happened here.

**A real, unresolved contradiction this session will not silently
resolve** (per this vault's own hard-stop-on-anomaly rule): the
Desktop-authored `B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md` states plainly
that the 20-fold retrain this vault verified in section 9 ran on
**"Colab Pro, A100-SXM4-40GB"** via `N3_Train_B2B5_ColabPro_Retrain.ipynb`.
This is the **same** `b2b5_colab_retrain/results/` folder and the same 20
fold files section 9 already verified — not a second run. But section 7
of this very note records the researcher telling this CLI session directly
on 2026-10-28 that the `armanmahmud003@gmail.com` Colab Pro A100 account
was **not** going to be used for the B2–B5 retrain, and that a **third,
separate, non-Colab GPU device** would be used instead. Those two
statements do not agree. Compounding this: section 10's own text invented
the name `N3_Train_B2B5_LocalRetrain.ipynb` to distinguish section 9's
notebook from the Colab one — **that name was never actually verified
against Drive by this session; it was an assumption built on the
researcher's 10-28 statement, not a confirmed filename.** Correcting that
now: there is no independent evidence of a second, locally-run notebook.
The simplest reading consistent with everything directly verified is that
there was one B2–B5 retrain, it ran on Colab Pro A100, and either the
researcher's plan changed after 2026-10-28 or the 10-28 statement was
itself imprecise — **but this session will not guess which, per the
never-invent rule.** Flagged back to the researcher directly rather than
assumed.

**Resolved, 2026-11-01, researcher confirmed directly**: the plan changed
after 2026-10-28. The researcher bought a new Colab Pro subscription on
2026-10-31, making the `armanmahmud003@gmail.com` A100 account available
again for this retrain — the 10-28 statement was accurate *as of that
date*, not imprecise; the compute situation itself changed two days
later. So: **one B2–B5 retrain, it ran on Colab Pro A100,
`N3_Train_B2B5_ColabPro_Retrain.ipynb` is the real notebook, and
`N3_Train_B2B5_LocalRetrain.ipynb` (section 10's invented name) should be
treated as never having existed** — there was no second, separately-run
notebook. No remaining contradiction.

## 13. Update 2026-11-03 (scheduled check): `b4_diagnostics_t4` multi-fold validation (n=9) now complete; closable-gap finding does not clearly replicate on spot-check; one contradiction re-opened

[Found by the daily `check-n2-5fps-extraction` scheduled task, diffing
Drive's `b4_diagnostics_t4/results/` listing against this note's own
section 9, which checked the same folder (id
`1wusImMAPQe73VPVgRQbBDVzdnPQ6thKE`) on 2026-11-01 and found it empty.]

The folder now holds 36 `VALIDATE_*` fold-result JSONs: all 9/9 folds
(leave-one-match-out, fold0–fold8 — split definitions in the sibling
`expanded_folds_leave_one_match_out.json`) complete for each of
`VALIDATE_EXP_C_reldrop_p0.4` (the single-fold screening's winning config,
per `experiment_summary_fold0.csv`: test_map10 0.1497 at fold0, ahead of
every other screened config) and the three matched architecture-ablation
controls, `VALIDATE_EXP4_B3_norelations_matched`,
`VALIDATE_EXP4_B4_flat_matched`, `VALIDATE_EXP4_B5_graph_matched`. Last
file written 2026-11-02T16:49:48Z
(`VALIDATE_EXP4_B5_graph_matched_fold8_result.json`); the two summary
figures in `figures/` (`screening_grid_fold0_summary.png`,
`expanded_validation_vs_baseline.png`) were last written ~21 minutes
earlier (16:28–16:30Z), so they may predate that final fold and not
include it.

This is the n=9 multi-fold validation
[[INSTRUCTOR_CRITIQUE_2026-11-01]]'s Phase 3 verdict named as the
project's one closable gap — it has now run to completion end-to-end on
Drive.

**Spot-check, not a full aggregate** (3 of 9 folds per condition — fold0,
fold4, fold8 — downloaded and decoded directly by this session):

| fold | EXP_C reldrop p0.4 | B3_norelations | B4_flat | B5_graph |
|---|---|---|---|---|
| 0 | 0.1401 | 0.1188 | 0.1131 | 0.1238 |
| 4 | 0.1147 | 0.1284 | 0.0962 | 0.1407 |
| 8 | 0.1523 | 0.1299 | 0.1164 | 0.1629 |

(`metrics.map_10class` from each `*_result.json`.) On this sample,
EXP_C reldrop_p0.4 is **not** the best performer at n=9 —
`B5_graph_matched` scores higher on 2 of the 3 sampled folds, the
opposite of the fold0-screening result it was meant to confirm. The full
9-fold mean per condition was not computed by this automated check (only
3 of 9 folds per condition were pulled) — flagged for whoever next picks
this up to compute properly before treating the fold0-screening finding
as validated; on this sample it looks like it may not survive multi-fold
scrutiny.

**Unresolved contradiction re-opened**: section 12 above concluded,
"researcher confirmed directly," that `N3_Train_B2B5_LocalRetrain.ipynb`
should be "treated as never having existed." This session found a file
by that exact name directly in `artifacts/` on Drive (id
`1URm9Ty9IKXg3tjIvfPenrSxz-v-u7jVO`, created 2026-10-30T15:54:18Z,
modified 15:56:22Z, 66KB) — i.e. it does exist, and predates the Nov-1
retrain. Not resolved here; flagged plainly rather than silently
overwriting the prior conclusion, per this task's own anomaly-reporting
instructions.

## History

Written in full by one CLI session, then briefly collapsed into a pointer
stub at [[00_project_governance/MASTER_STATE_2026-10-28]] by a second,
concurrently-running CLI session that independently arrived at the same
synthesis and judged this location (alongside the protocol/source-map notes
it extends) the better home — then the file was accidentally deleted by a
third pass and restored here verbatim from what had already been read into
context, same day, 2026-10-28. No content was lost; this is the convergent,
single copy both sessions settled on.
