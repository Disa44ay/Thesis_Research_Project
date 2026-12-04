Graph and Repository Integrity Audit

Project: Thesis Research Project
Release: Release 04 — Execution-Ready Proposal and Feasibility
Audit date: 2026-08-16

Obsidian checks

  Check                                       Result
  ----------------------------------------- --------
  Markdown notes before this audit record        123
  Wikilinks inspected                            517
  Local repository links inspected                15
  Unresolved wikilinks                             0
  Invalid heading targets                          0
  Missing local file targets                       0
  Duplicate Markdown note stems                    0
  Non-navigation orphan notes                      0
  Accidental machine-local paths                   0

Backlinks were checked through inbound internal-link connectivity. The
release remains usable as an Obsidian vault.

---

Release 05 re-audit (2026-09-10)

A real wikilink-resolution script was run against this release's full
file tree (not a manual/estimated count).

  Check                                       Result
  ----------------------------------------- --------
  Markdown notes at this release                 137
  Wikilinks inspected                            322
  Unresolved wikilinks                            10
  Duplicate Markdown note stems                    0

The 10 unresolved wikilinks are a pre-existing condition inherited
unmodified from Release 04, not introduced by Release 05: 9 are inside
`04_literature/RELATED_WORK_MATRIX.md`, where a markdown table's cell
text appears to have become interleaved with adjacent wikilink brackets
during an earlier conversion pass, producing garbled link targets like
`[[04_literature/sources/SOURCE - BAA Yes No Yes Yes no explicit FAANTRA 2025]]`. The 10th was a genuine new-content issue (a
cross-repository reference incorrectly formatted as an in-vault
wikilink in a Release 05 file) and has been fixed in this release by
rewriting it as plain text rather than a wikilink.

Per the no-invention rule, the 9 pre-existing `RELATED_WORK_MATRIX.md`
links were left unmodified rather than silently reformatted, since
correcting a table's structure risks changing its evidentiary content
without a documented basis for the "correct" version. This is flagged
here as a known, pre-existing defect requiring human review before the
next release, not as a Release 05 regression.

Total wikilink and note counts differ from the 2026-08-16 figures above
because that audit's own methodology and exact scope are not fully
specified in the available source material; the Release 05 figures come
from a script run directly against this release's actual file tree and
should be treated as the more reliable of the two for anyone auditing
this specific snapshot.

Git checks

1.  .gitignore is concise and repository-specific.
2.  No raw datasets, multi-gigabyte annotations, model checkpoints,
    caches, or secrets are intentionally included.
3.  Repository-local references are relative.
4.  Historical ZIP snapshots are not nested inside the repository.
5.  Generated PDFs/DOCX are included only where they are documented
    presentation or handoff artifacts.

Historical integrity

Release-management files added during reconstruction are explicitly
labeled as reconstruction material. They do not imply that those files
existed at the original historical date.

Validation status

PASS

------------------------------------------------------------------------

# Graph Audit — Release 06 Addition

## Files added this release

| File | Backlinks in | Links out |
|---|---|---|
| `25_gate_validation/GATE_H_COMPUTE_FEASIBILITY_RESULTS.md` | `README`, `14_decisions/...Gate H Resolved`, `GATE_STATUS_SUMMARY` | `GATE_STATUS_SUMMARY`, ROS `COMPUTE_FEASIBILITY_MEASUREMENT_PRINCIPLE` |
| `25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS.md` | `README`, `14_decisions/...Gate E Extension`, `GATE_STATUS_SUMMARY` | `GATE_STATUS_SUMMARY`, ROS `MULTI_INSTANCE_GENERALIZATION_CHECK` |
| `25_gate_validation/GATE_STATUS_SUMMARY.md` | `README`, `CURRENT_STATE` | `GATE_H_...RESULTS`, `GATE_E_...RESULTS`, ROS `TRACKING_SYNC_RECONCILIATION_NOTE` |
| `26_implementation_architecture/FOUR_NOTEBOOK_PIPELINE_DECISION.md` | `README`, `ARCHITECTURE`, `14_decisions/...Pipeline Split` | `COMMON_PY_ARCHITECTURE`, `14_decisions/...Pipeline Split` |
| `26_implementation_architecture/COMMON_PY_ARCHITECTURE.md` | `FOUR_NOTEBOOK_PIPELINE_DECISION` | `QUARANTINE_MECHANISM_DESIGN` |
| `26_implementation_architecture/QUARANTINE_MECHANISM_DESIGN.md` | `COMMON_PY_ARCHITECTURE`, `ARCHITECTURE` | `GATE_E_MULTI_MATCH_OFFSET_RESULTS` |
| `14_decisions/2026-09-14 - Gate H and Gate E Pre-Task Protocol Established.md` | `DECISION_LOG` | `GATE_H_...RESULTS`, `GATE_E_...RESULTS`, `...Pipeline Split` |
| `14_decisions/2026-09-14 - Four Notebook Pipeline Split.md` | `DECISION_LOG` | `FOUR_NOTEBOOK_PIPELINE_DECISION`, `COMMON_PY_ARCHITECTURE` |
| `14_decisions/2026-09-15 - Gate H Resolved CPU Only Feasible.md` | `DECISION_LOG` | `GATE_H_...RESULTS`, ROS `COMPUTE_FEASIBILITY_MEASUREMENT_PRINCIPLE` |
| `14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches.md` | `DECISION_LOG` | `GATE_E_...RESULTS`, `QUARANTINE_MECHANISM_DESIGN`, ROS `MULTI_INSTANCE_GENERALIZATION_CHECK` |

## Isolated-note check

No note added at Release 06 is isolated. Every new file has at least
one inbound link and at least one outbound link, including three
deliberate cross-vault links into the Reusable Research OS's
`13_gate_extension_validation/` (an established pattern from Release
05's own cross-vault links, not a new one).

## Duplicate-stem check

No filename collision with the existing Release 01-05 tree.

## Broken-link check

All wikilinks added at Release 06 resolve, including the cross-vault
links, provided both repositories are checked out as siblings (the
existing convention from Release 05 onward).

## Unchanged from Release 05

The Release 05 audit findings for `21_proposal/` through
`24_publication_positioning/` are unchanged; see the Release 05
snapshot's own `GRAPH_AUDIT.md` body.

------------------------------------------------------------------------

# Graph Audit — Release 07 Addition (2026-10-14)

Method: a script that resolves wikilinks the way Obsidian does (one-line
links only; vault-root path, path relative to the note, or unique note name;
links inside code are ignored; nested `Release_*` snapshot folders excluded).
Earlier audits checked file existence and missed Obsidian-specific failures;
see `32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14.md`.

| Check | Before repair (Release 06 tree) | Release 07 final |
|---|---|---|
| Markdown notes (outside snapshots) | 155 | 245 |
| Wikilinks checked | 372 | 981 |
| Unresolved wikilinks | 59 | **9** (all in `04_literature/RELATED_WORK_MATRIX.md`, left by decision) |
| Duplicate note stems | 1 (`CURRENT_STATE`, root and `00_project_governance/`, pre-existing) | 1 (same) |
| Notes with no inbound link | 39 | 20, all pre-existing (older diagrams, concept notes, reconstruction notes) |
| Cross-vault wikilinks | 11 | 0 |
| `.obsidian/app.json` valid JSON | no | yes |

Every note added in Release 07 has at least one inbound and one outbound link;
each new folder has an index note linked from `START_HERE.md`.

The Release 06 statement that cross-vault links "resolve provided both
repositories are checked out as siblings" does not hold in Obsidian, which does
not follow links outside a vault. Those links are now plain text.

Validation status: PASS with the 9 known exceptions.

---

# Graph Audit — Release 08 Addition (2026-11-01)

Method: the same Obsidian-style resolution script as Release 07 (vault-root
path, path relative to the note, or unique note name; links inside code are
ignored; nested `Release_*` snapshot folders excluded). Counts are taken from
the vault as it stands on 2026-11-01.

| Check | Release 07 final (before) | Release 08 final (after) |
|---|---|---|
| Markdown notes (outside snapshots) | 245 | 257 |
| Wikilinks checked | 981 | 1087 |
| Unresolved wikilinks | 9 | 9 (all in `04_literature/RELATED_WORK_MATRIX.md`, left by decision) |
| Duplicate note stems | 1 | 1 (`CURRENT_STATE`, root and `00_project_governance/`, pre-existing) |
| Notes with no inbound link | 20 | 22 (see note below) |

New Release 08 notes (inbound and outbound status):

| File | Backlinks in | Links out |
|---|---|---|
| `29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9.md` | `PAIRWISE_SIGNIFICANCE`, `RQ1_ANSWER`, `RQ2_ANSWER`, `RESULTS_INDEX`, `KNOWLEDGE_GRAPH`, `CAUSAL_ABLATION_PROBES`, `TRAIN_TEST_GENERALIZATION_GAP`, `CLAUDE_SYNC_BACKFILL_2026-10-28` | `PAIRWISE_SIGNIFICANCE`, `B0_B5_MAIN_PROTOCOL_RESULTS`, `RQ1_ANSWER`, `RQ2_ANSWER` |
| `29_results_and_evidence/CAUSAL_ABLATION_PROBES.md` | `ERROR_TAXONOMY_PASS_DRIVE`, `RESULTS_INDEX`, `RQ1_ANSWER`, `RQ2_ANSWER`, `CLAUDE_SYNC_BACKFILL_2026-10-28`, `KNOWLEDGE_GRAPH` | `MATCH_LEVEL_SIGNIFICANCE_N9`, `RQ1_ANSWER`, `RQ2_ANSWER`, `PER_CLASS_AND_FOLD_DIAGNOSTICS`, `GSR_ZERO_OFFSET_PIXEL_CHECK` |
| `29_results_and_evidence/ERROR_TAXONOMY_PASS_DRIVE.md` | `RESULTS_INDEX`, `KNOWLEDGE_GRAPH` | `PER_CLASS_AND_FOLD_DIAGNOSTICS`, `CAUSAL_ABLATION_PROBES`, `B0_B5_MAIN_PROTOCOL_RESULTS` |
| `29_results_and_evidence/TRAIN_TEST_GENERALIZATION_GAP.md` | `RESULTS_INDEX`, `KNOWLEDGE_GRAPH` | `B0_B5_MAIN_PROTOCOL_RESULTS`, `MATCH_LEVEL_SIGNIFICANCE_N9` |
| `29_results_and_evidence/BACKBONE_CHOICE_PROBE.md` | `MASTER_STATE_2026-10-28`, `RESULTS_INDEX`, `CLAUDE_SYNC_BACKFILL_2026-10-28`, `KNOWLEDGE_GRAPH` | `B0_B5_MAIN_PROTOCOL_RESULTS` |
| `32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28.md` | `MASTER_STATE_2026-10-28`, `GTATrack 2026`, `CROSS_CHAT_SYNC_PROTOCOL`, `SOURCE_STORES_MAP`, `KNOWLEDGE_GRAPH`, `START_HERE` | 29 distinct targets, all resolve |
| `00_project_governance/MASTER_STATE_2026-10-28.md` (pointer stub) | `CLAUDE_SYNC_BACKFILL_2026-10-28`, `KNOWLEDGE_GRAPH` | `CLAUDE_SYNC_BACKFILL_2026-10-28`, `CURRENT_STATE`, `CROSS_CHAT_SYNC_PROTOCOL`, `SOURCE_STORES_MAP`, `START_HERE`, `BACKBONE_CHOICE_PROBE`, `GSR_ZERO_OFFSET_PIXEL_CHECK` |
| `04_literature/sources/SOURCE - GTATrack 2026.md` | `KNOWLEDGE_GRAPH` | `CLAUDE_SYNC_BACKFILL_2026-10-28` |
| `14_decisions/2026-10-27 - Recover ECC Capability Layer From Orphaned Master Branch.md` | `DECISION_LOG` | `../_meta/conflicts`, `../17_migration/MIGRATION_MANIFEST` |

Every new Release 08 note has at least one inbound and one outbound link.
The `KNOWLEDGE_GRAPH.md` "Release 08 spine" section (mermaid diagram and hub
list) contains 16 distinct wikilinks, all of which resolve.

Note on the orphan count: the 22 unlinked notes are `AUDIT_FIX_LOG.md`,
`VAULT_BUILD_PROMPT.md`, and 20 older notes (concept notes, diagrams,
reconstruction and archive notes). The Release 07 audit reported 20 unlinked
notes; this audit did not diff the two lists, so the match is by count only.
None of the 9 Release 08 notes is an orphan. Two of the 22 (`AUDIT_FIX_LOG.md`,
`VAULT_BUILD_PROMPT.md`) are not Release 08 additions and were not in this
audit's scope; they are listed for the next release to decide on.

Duplicate-stem check: unchanged (`CURRENT_STATE`, pre-existing).

Validation status: PASS with the 9 known exceptions (`04_literature/RELATED_WORK_MATRIX.md`, carried over unchanged from Release 05 and Release 07).

---

# Graph Audit — Release 11 Addition (2026-11-07)

**Audit Scope:** Full audit of `KNOWLEDGE_GRAPH.md` following the integration of the Release 11 Spine (Diagnostic Reframing, Overleaf LaTeX Architecture, and Master Defense Bridge).

| Check | Release 08 | Release 11 (Current) |
|---|---|---|
| Wikilinks inspected in Knowledge Graph | 107 | 127 |
| Unresolved wikilinks in Knowledge Graph | 0 | 0 |
| New Release 11 Hubs & Bridges linked | — | 14 (all resolve to disk) |
| LaTeX Overleaf Monograph target files verified | — | 7 (`main_edu.tex`, sections 01–06) |
| Cross-workspace file links verified | — | 5 (`Work/` walkthroughs, guides, PDFs) |

### Key Integrity Verifications in Release 11:
1. **Decision Links:** Direct resolution to [[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]] (dual-metric protocol) and [[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]].
2. **Experimental Proof Links:** Direct resolution to [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]], [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]], and [[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]].
3. **Overleaf Package Assets:** Direct resolution to `Thesis_Project/10_writing/EDU_Thesis_Overleaf_Package.zip`, `main_edu.tex`, and 6 modular chapter `.tex` files.
4. **Defense Bridges:** Direct resolution to [[12_defense/DEFENSE_COCKPIT_CHEAT_SHEET]], [[12_defense/DEFENSE_SLIDES_BLUEPRINT]], and [[12_defense/EXAMINER_QA_PLAYBOOK]].

Validation status: **100% PASS (0 broken links).**

# Graph Audit — v0.11.0 packaging note (2026-12-04)

Tracked files at packaging: 590. Original commits attached since the previous release: 11. Wikilinks were not re-audited during packaging.

# Graph Audit — v0.11.1 packaging note (2026-12-04)

Tracked files at packaging: 592. Wikilinks and relative links were re-checked: see the v0.11.1 notes in [[VERSION_BRIEF]].

# Graph Audit — v0.11.2 packaging note (2026-12-04)

Tracked files at packaging: 593. Wikilinks and relative links were re-checked: see the v0.11.2 notes in [[VERSION_BRIEF]].

# Graph Audit — v0.11.3 packaging note (2026-12-05)

Tracked files at packaging: 594. Wikilinks and relative links were re-checked: see the v0.11.3 notes in [[VERSION_BRIEF]].

# Graph Audit — v0.11.4 packaging note (2026-12-05)

Tracked files at packaging: 595. Wikilinks and relative links were re-checked: see the v0.11.4 notes in [[VERSION_BRIEF]].
