---
type: reference
status: active
release: "Release 07"
updated: 2026-10-14
sources:
  - "claude/DRIVE_INVENTORY_2026-10-04.md, governance findings"
  - "claude/CURRENT_STATE_ADDENDUM_2026-10-04_CATCHUP.md"
  - "Researcher instruction 2026-10-14 (vault holds evidence, not binary result files)"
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
| **claude.ai Project docs** (`claude/…`) | chat summaries, addenda, ledger, limitations, handout text, the results workbook, the two PDFs | working records between vault releases |
| **claude.ai Project memory** | short stated facts per area (`overview.md`, `areas/*.md`, `ways-of-working.md`) | standing rules and decisions as stated by the researcher |

Not stored anywhere searchable: Colab notebooks themselves (except as files on
Drive), chat transcripts.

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
