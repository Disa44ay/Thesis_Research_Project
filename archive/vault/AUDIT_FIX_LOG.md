# Thesis Research Project — Audit Fix Log

**Recovered 2026-10-27** from the local `master` branch onto `main`/`vault-reconciliation`
(see `_meta/conflicts.md`). Entries below are historical and describe the old
`Thesis_Research_Project_Release_0N_*/Thesis_Research_Project/` per-release-folder layout that
existed at the time — left exactly as written, not rewritten for the current flat layout.
One item below is still flagged `NEEDS-HUMAN-REVIEW` (the `Thesis_Proposal.pdf` /
`thesis proposal.pdf` pair) and was never resolved in this log or on `main`.

| Date | Repo folder | File(s) | Anomaly | Fix applied | Evidence source |
|---|---|---|---|---|---|
| 2026-09-11 | Thesis_Research_Project_Release_01_Foundation_and_Scope_Formation/Thesis_Research_Project | entire working tree (61 files were HEAD/Release-04-only content) | Working tree was checked out at HEAD (commit eff3c29, Release 04 content) instead of its own Release 01 commit; VERSION_BRIEF.md front matter read `public_release: "Release 04"`. Initial `git checkout 4fcc926 -- .` left 61 Release 02-04-only files behind. | `git read-tree --reset -u 4fcc926` — fully resets working tree + index to match the true Release 01 commit, removing the 61 leftover later-release files and restoring correct front matter across all files. HEAD ref left untouched; full commit history preserved. | commit `4fcc926` ("chore: establish Thesis Research Project Release 01 foundation and scope") |
| 2026-09-11 | Thesis_Research_Project_Release_01_Foundation_and_Scope_Formation/Thesis_Research_Project | 22 files (PROJECT_RULES.md, DATASET_FINDINGS.md, SoccerTrack v2.md, LITERATURE_FINDINGS.md, RESEARCH_GAPS.md, TOPIC_LOCK_STATUS.md, Candidate 01/03 notes, EXPERIMENT_STATUS.md, IMPLEMENTATION_STATUS.md, ONE_MONTH_EXECUTION.md, DECISION_LOG.md, APPLIED_AI_RESEARCH_CONFIGURATION.md, SESSION_LOG.md, PUBLIC_RELEASE_RECONSTRUCTION_NOTE.md, README_BEFORE_RELEASE_RECONSTRUCTION.md, ARCHITECTURE.md, GRAPH_AUDIT.md, KNOWLEDGE_GRAPH.md, README.md, VERSION_BRIEF.md, CURRENT_STATE.md) | Same autocrlf/stat-cache defect as the Reusable Research OS repo (see its AUDIT_FIX_LOG.md for root cause): 22 files' on-disk bytes (CRLF) no longer matched FILE_INTEGRITY_SHA256.txt's recorded hashes (computed against LF blob content). | Wrote exact git blob bytes directly via `git cat-file -p 4fcc926:<path> > <path>` for each mismatched file. Re-verified: 0/73 files mismatched against FILE_INTEGRITY_SHA256.txt. | commit `4fcc926`, blob content compared directly via `git cat-file -p` |
| 2026-09-11 | (Release 05 placement) | Thesis_Research_Project_Release_05_Executed_Feasibility_Study/Thesis_Research_Project/ (stale content) vs delivered Thesis_Project_Release_05.zip | Local Release 05 folder existed at the correct path but was behind the delivered zip: missing `17_migration/V01_CONTEXT_RECONSTRUCTION_NOTE.md`, `22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md`, `17_migration/RELATED_WORK_MATRIX_FIX_PENDING.md`; `DATASET_DOCUMENTATION.md`, `ROADMAP.md`, `DECISION_LOG.md`, `SESSION_LOG.md`, `BAA_BENCHMARK_CONSTRUCTION.md`, `FEASIBILITY_REPLICATION_STATUS.md`, `GRAPH_AUDIT.md` were stale versions predating the zip's incorporation of the Q&A-pass findings (match 132831 full sourcing, etc.). | Verified delivered zip's FILE_INTEGRITY_SHA256.txt matches its own contents exactly (0 hash mismatches; only harmless omission is `.obsidian/app.json`). Overwrote local folder content with zip content in place (zip confirmed to be a strict superset/newer version — no local-only content was lost; verified via `diff -rq` before overwrite that every difference was "only in zip", never "only in local"). | Thesis_Project_Release_05.zip (delivered 2026-09-11), diffed against local folder before overwrite |

## Release 05 fact-check pass (Part 3)

| Row | Result |
|---|---|
| FEASIBILITY_STUDY_REPORT.md — 2,252 events | CONFIRMED exact (soccertrack_v2_feasibility_01.py L702; notebook) |
| FEASIBILITY_STUDY_REPORT.md — 41 unique players | CONFIRMED exact (notebook: "Unique player IDs: 41", "Unique BAS player IDs: 41") |
| FEASIBILITY_STUDY_REPORT.md — 67,650 / 70,475 GSR frames | CONFIRMED exact (.py L545,L1055,L2877/2883) |
| FEASIBILITY_STUDY_REPORT.md — 1,092 windows, 535/557 half split | CONFIRMED exact (notebook: "1  535", "2  557" x3 occurrences; .py L4562 samples=1092) |
| FEASIBILITY_STUDY_REPORT.md — 233 negative / 144 single-action / 715 multi-action | 233 and 715 CONFIRMED exact printed values (.py L4568-4569); 144 not printed under that label but arithmetically forced (1092-233-715=144) and consistent with printed "Uncovered BAA-compatible events: 33" and 2,197 target total — CONFIRMED by derivation |
| FEASIBILITY_STUDY_REPORT.md — 2,197 BAA-compatible target assignments | CONFIRMED exact (.py L4567; notebook) |
| FEASIBILITY_STUDY_REPORT.md — 67,625 decoded RGB frames | CONFIRMED exact (notebook: "Frame count: 67625", "nb_frames: 67625", "Decoded timestamped frames: 67625") |
| FEASIBILITY_STUDY_REPORT.md — RGB PTS begins 1.000s | CONFIRMED exact (notebook: "start_time: 1.000000") |
| FEASIBILITY_STUDY_REPORT.md — visual feature shape (150, 512) | CONFIRMED exact (notebook: "Visual feature shape: (150, 512)") |
| FEASIBILITY_STUDY_REPORT.md — max RGB timestamp error ~1.07e-13s | CONFIRMED (notebook: "Maximum RGB timestamp error: 1.0658141036401503e-13 seconds", rounds to 1.07e-13) |
| FEASIBILITY_STUDY_REPORT.md — PASS(951)/DRIVE(889)/HIGH PASS(150), rarest HEADER(3)/GOAL(5) | CONFIRMED exact (notebook cell outputs) |
| FEASIBILITY_STUDY_REPORT.md — 22 video / 20 GSR / 11 BAS files | CONFIRMED exact (.py L77) |
| FEASIBILITY_STUDY_REPORT.md — actor identity coverage 23/23 first half, 27/27 second half | CONFIRMED exact (notebook: "FIRST HALF Found in GSR: 23 Missing: 0", "SECOND HALF Found in GSR: 27 Missing: 0") |
| DATASET_DOCUMENTATION.md — image_id zero-based rule, BAS position min/max ms (680-2,694,000 / 2,700,760-5,506,280) | CONFIRMED exact (.py L589, L922-926) |
| MATCH_132831_CALIBRATION_DEFECT.md — swapped keypoints, RMS 1260.95px vs 18.07px, GSR not regenerated | CONFIRMED exact, byte-consistent with local CITATION_AND_SOURCE_AUDIT.md §7 |
| 04_literature/RELATED_WORK_MATRIX.md | **FIX APPLIED** — the delivered Release 05 zip shipped the pre-fix garbled version (9 unresolved wikilinks) again, reintroducing a defect already fixed once in an earlier session pass. Replaced with byte-identical content copied from the local Release 04 file. Verified via diff (no output) and wikilink script (0 unresolved, down from 9). `17_migration/RELATED_WORK_MATRIX_FIX_PENDING.md` updated to status: resolved. |
| 17_migration/V01_CONTEXT_RECONSTRUCTION_NOTE.md — commit hash 4fcc926 | CONFIRMED resolvable (`git show 4fcc926:VERSION_BRIEF.md` succeeds; front matter matches quoted content) |
| 08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md — B0-B5, no redefinition anywhere in Release 05 | CONFIRMED — no other Release 05 file defines a conflicting variant list |
| 8-matches arithmetic (ROADMAP.md, BAA_BENCHMARK_CONSTRUCTION.md) | CONFIRMED by set check: 10 known matches − {117093, 132831} = exactly the 8 named IDs, no double-count/omission |

## Release 05 Thesis-repo cleanup (Part 5)

| Item | Result |
|---|---|
| `Feasibility_Report_main.pdf` vs `SoccerTrack_BAA_Feasibility_Report.pdf` | Diffed via `pdftotext` — text-identical except the title line (earlier working title "Multimodal Ball Action Anticipation Using SoccerTrack v2" vs current "Evaluating Game-State Fusion..."). `Feasibility_Report_main.pdf` is the one referenced by `22_feasibility/FEASIBILITY_STUDY_REPORT.md`'s `source:` front matter. Moved the other to `22_feasibility/archive/SoccerTrack_BAA_Feasibility_Report_superseded_title.pdf` with an `ARCHIVE_NOTE.md` explaining why (not deleted; renamed from an initial `README.md` after the wikilink script flagged a duplicate-stem collision with the repo root `README.md`). |
| `Thesis_Proposal.pdf` vs `thesis proposal.pdf` | **NEEDS-HUMAN-REVIEW.** Not a simple duplicate/superseded pair: `Thesis_Proposal.pdf` (470,794 B, 3301 words) contains real, filled-in student names/IDs/supervisor and a slightly different title ("Player Game-State Fusion"); `thesis proposal.pdf` (303,606 B, 2492 words) uses unfilled placeholder fields ("Student name:, Student ID:") and the current exact title. Neither is referenced by filename anywhere in the repo, so there is no technical basis to pick one as canonical, and the choice touches personally-identifying content that shouldn't be archived on a guess. Left both in place, untouched. |
| `Thesis_Project_Release_05A_*` / `05B_*` draft folders/zips | Checked — none found anywhere locally. Nothing to port or archive. |
| In-repo `*_Context.txt` / `*COMPLETE_CONTEXT.txt` export files | Checked — none exist inside the git-tracked repo folders (they live only in `E:/Thesis/files/`, outside the repo). Nothing to relocate. |
| README.md update | Added one line noting `22_feasibility/archive/` and its contents. |
| FILE_INTEGRITY_SHA256.txt | Regenerated in full post-cleanup: 143 entries, 0 mismatches, 0 only-on-disk/only-in-manifest. |

| 2026-09-11 | .gitignore | Delivered Release 05 zip omitted .gitignore entirely (present in every prior release, byte-identical to Release 01/HEAD). Discovered only after the Release 05 worktree commit showed `delete mode 100644 .gitignore`. | Restored the real file from Release 04 (confirmed byte-identical to Release 01/HEAD in the prior audit pass), regenerated FILE_INTEGRITY_SHA256.txt, committed as a small forward-fix commit rather than amending. | local Release 04 .gitignore |
