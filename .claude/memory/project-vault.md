# Project Vault — Thesis_Project

Seeded once from the project's own governance docs (Release 05). This is a
convenience summary, not a new source of truth — spot-check against the
linked files before relying on it, especially as releases advance past 05.

**Recovered 2026-10-27** from the local `master` branch onto `main`/
`vault-reconciliation` (see `_meta/conflicts.md`); links below were updated
only to match the vault's current flat layout (Release 06/07 moved files out
of the old `Thesis_Research_Project_Release_05_.../` prefix — see
`17_migration/MIGRATION_MANIFEST.md`). **Everything below is still frozen at
its original Release 05 content and is now even more stale** — the project
has since run Gate H/E, the N1–N4 pipeline, and the full B0–B5 model matrix
with real results (`29_results_and_evidence/`), and match 132877 was also
quarantined (`14_decisions/2026-09-22 - Match 132877 Quarantined In N1.md`),
making "9 of 10 matches usable" below wrong — it's 9,928 cleaned windows
across 9 matches after both quarantines, per `00_project_governance/CURRENT_STATE.md`.
Treat every claim below as Release-05-vintage history, not current state.

## Model matrix (B0–B5)

Sole authoritative spec: [13_execution/ROADMAP.md](../../13_execution/ROADMAP.md) and [08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md](../../08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX.md).
B0 = statistical floor, B1 = visual-only, B2 = game-state-only, B3 = simple
fusion, B4 = flat-relations, B5 = relation-aware fusion. None implemented
yet as of Release 05 — the GO decision covers pipeline buildability only,
no model has been trained.

## Match 132831 quarantine

Confirmed calibration defect (source: SoccerTrack v2 maintainers' own
`data_corrections`): faulty calibration RMS ≈1260.95px vs corrected
≈18.07px (~70x error). This project's distributed dataset copy has **not**
had GSR regenerated from the corrected calibration. Match 132831 is
excluded from training/evaluation/the ten-match benchmark until a
corrected GSR revision is verified. Full detail: [22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md](../../22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md).
Enforced mechanically by a hook in `.claude/settings.json` that blocks
Edit/Write on any file mentioning "132831".

## Usable match count

9 of 10 matches usable (132831 quarantined). Match 117093 already piloted
(feasibility GO, Release 05). Remaining 8 for pipeline extension: 117092,
118575, 118576, 118577, 118578, 128057, 128058, 132877.

## RGB/GSR alignment

A one-second RGB/GSR presentation-offset defect was found and resolved via
timestamp-based alignment in Release 05 — see the decision log entry
[14_decisions/2026-08-20 - Timestamp Based RGB GSR Alignment Rule.md](<../../14_decisions/2026-08-20 - Timestamp Based RGB GSR Alignment Rule.md>).

## Literature anchors

See [04_literature/LITERATURE_FINDINGS.md](../../04_literature/LITERATURE_FINDINGS.md) and the individual `SOURCE - *.md`
files under `04_literature/sources/` (TacticAI 2024, SoccerNet GSR 2024,
FOOTPASS 2025, SoccerRAG 2024, EventGPT/ScoutGPT 2025-2026, and others) —
do not re-derive this list from memory; read the source files directly, as
literature anchors are exactly the kind of fact that changes across releases.

## Spot-check reminder

This vault was seeded once at ECC-integration time (Release 05). Governance
files are authoritative; if this vault and a governance doc ever disagree,
trust the governance doc and flag the vault as stale. Discoverability of
this vault is via `.claude/rules/INDEX.md`, not a pointer inside
`CURRENT_STATE.md` — see `PROPOSED_CURRENT_STATE_ADDITIONS.md`.
