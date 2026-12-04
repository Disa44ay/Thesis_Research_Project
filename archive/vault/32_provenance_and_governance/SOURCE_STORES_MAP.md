---
type: reference
status: active
release: "Release 07"
updated: 2026-10-28
sources:
  - "claude/DRIVE_INVENTORY_2026-10-04.md, governance findings"
  - "claude/CURRENT_STATE_ADDENDUM_2026-10-04_CATCHUP.md"
  - "Researcher instruction 2026-10-14 (vault holds evidence, not binary result files)"
  - "This CLI session, 2026-10-28: direct Drive search confirming the claude.ai Project docs/memory rows are unreachable from Drive; researcher instruction to design the claude_sync/ bridge"
related:
  - "[[32_provenance_and_governance/PROVENANCE_INDEX]]"
  - "[[START_HERE]]"
---

# Source stores map

The project's knowledge lives in five places. They are **not** mirrors of each
other.

| Store | What lives there | Authoritative for |
|---|---|---|
| **This vault** (`E:\Thesis\Thesis_Project`, git `Disa44ay/Thesis_Research_Project`) | linked notes: decisions, runs, results, failures, limitations | the curated research record and its history |
| **Google Drive `Thesis_Project_v12`** | code (`common_v12.py` etc.), run artifacts, result JSONs, checkpoints, figures, release lock, decision log `hold_decisions.jsonl` | primary numbers |
| **Google Drive `Thesis_Project`** (other account) | v1.0 track: `common.py` 0.4.0, N1/N2 v1.0 outputs | v1.0 history only |
| **claude.ai Project docs** (`claude/…`) | chat summaries, addenda, ledger, limitations, handout text, the results workbook, the two PDFs | working records between vault releases — **confirmed 2026-10-28: these paths do NOT exist on Drive**, they live only inside the claude.ai Project's own knowledge store, unreachable by this vault's tooling |
| **claude.ai Project memory** | short stated facts per area (`overview.md`, `areas/*.md`, `ways-of-working.md`) | standing rules and decisions as stated by the researcher — same unreachability as above until bridged |
| **Google Drive `Thesis_Project_v12/claude_sync/`** (new, 2026-10-28) | the Drive-side bridge for the two rows above: `CURRENT_STATE.md`, `memory/`, `CHAT_LEDGER.md`, `ledger/CHAT_*.md`, `SYNC_WATERMARK.md` — see [[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]] v3 | the only way claude.ai Project content becomes reachable by this vault; **LIVE since 2026-10-28T07:42Z**, initial backfill read and ingested into [[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]] |

Not stored anywhere searchable: Colab notebooks themselves (except as files on
Drive), chat transcripts, and (until `claude_sync/` is populated) everything
in the two claude.ai Project rows above.

## Rules

- A number in this vault is VERIFIED only if it was read from a Drive primary
  file; otherwise SECONDARY with the document cited.
- When a document and a Drive file disagree, the Drive file wins; the
  disagreement is recorded, not silently fixed.
- Binary result files (e.g. `BAA_B0-B5_Results.xlsx`) stay in the Project files
  and Drive; the vault records their content and location only
  ([[29_results_and_evidence/RESULTS_WORKBOOK]]).
- Drive's `vault/` folder is a **dataset mirror**, not an Obsidian vault.
  Drive's `docs/` holds figures and manifests only.
- The Reusable Research OS vault (`E:\Thesis\Reusable_Research_OS`) is a
  separate vault. Refer to its notes in plain text, never with a wikilink.
