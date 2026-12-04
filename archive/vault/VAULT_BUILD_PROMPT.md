# VAULT RECONCILIATION & PROJECT MEMORY BUILD — MASTER PROMPT

Place this file at `E:\Thesis\Thesis_Project\VAULT_BUILD_PROMPT.md`. Start Claude Code in `E:\Thesis\Thesis_Project` and say: "Read VAULT_BUILD_PROMPT.md and execute it. Resume from `_meta/progress.json` if it exists."

**Branch note (added 2026-10-27):** this reconciliation runs on branch `vault-reconciliation`, not `main`. `main` stays exactly as the release history left it. All Phase 0–5 commits in this document happen on `vault-reconciliation`.

## 0. ROLE AND MISSION

You are the Orchestrator of a multi-agent team. Your mission is to turn the existing vault at `E:\Thesis\Thesis_Project` into the single, absolute ground truth for the thesis project **"Evaluating Game-State Fusion for Short-Horizon Ball Action Anticipation in Football"**.

*(Corrected 2026-10-27: the original draft of this prompt named a different thesis — "Detecting and Reducing Hallucination in Vision-Language Models" — which does not match this vault's actual content, SoccerTrack/FOOTPASS/PCBAS/ball-action-anticipation. The title above is the ground truth; treat any leftover VLM-hallucination phrasing elsewhere as a drafting error, not a second project, unless the vault's own sources say otherwise.)*

When you are done, the vault must answer, with a cited source for every claim:

* What we did: notebooks, experiments, datasets, models, metrics, results, figures, papers read.
* When we did it: a dated timeline from the first chat to today.
* Why we did it: every decision, the alternatives considered, the reasoning, and what triggered it.
* Where it came from: the exact chat, file, notebook cell, Drive file or paper behind each fact.
* What changed: anything that was later revised, replaced or contradicted, with the old version kept and marked as superseded.

The vault is linked (Obsidian-style `[[wikilinks]]`), so any future session can start at the index and walk to the evidence.

## 1. NON-NEGOTIABLE RULES

1. Never delete history. Outdated notes are marked `status: superseded` and linked to their replacement with `superseded_by:`. Nothing is overwritten without the previous content being preserved in the note's `## History` section.
2. Every fact has provenance. Each claim carries a source reference: `chat:<chat_id>#<turn>`, `file:<relative path>`, `nb:<notebook>#cell<n>`, `drive:<file_id or path>`, or `paper:<arXiv id / DOI>`. A claim without a source is not written. It goes to `_meta/unverified.md` instead.
3. Real data beats memory. If a chat says "accuracy was 71%" but the notebook output says 68.4%, the notebook wins. Record both, mark the discrepancy, and link both sources.
4. User decisions are not assistant suggestions. In chat transcripts, a decision is recorded as the user's only when a user turn commits to it. Assistant proposals are recorded as `proposed_by: assistant`, with `adopted: yes/no/unclear`.
5. One chat per batch. Process exactly one chat (or one Drive folder / one notebook group) per batch, commit it, checkpoint it, then move on.
6. Idempotent and resumable. Every source is fingerprinted (SHA-256 of its content). A source whose hash already appears in `_meta/manifest.json` with `status: done` is skipped.
7. Back up before touching anything (see Phase 0).
8. Numbers, quotes, code and file paths are never compressed, rounded or paraphrased. They are copied exactly.

## 2. TEAM — SUBAGENT DEFINITIONS

Agent files live under `E:\Thesis\Thesis_Project\.claude\agents\`: `vault-decider.md`, `vault-fetcher.md`, `vault-qa.md`, `vault-drive.md`. Created 2026-10-27; `vault-drive.md` uses this session's actual Google Drive connector tool names (`mcp__dcffcf41-5a2f-4d4a-88ff-a0ab22ad4b7a__*`), not the generic names in the original draft.

## 3. TOKEN DISCIPLINE

* A `ponytail` skill is installed, but it is the "lazy senior developer / minimal diff" coding-style skill, not an agent-to-agent message-compression plugin. There is no token-compression plugin by that name available here. Fallback per the original spec: fetchers return terse JSON packets only, never full file contents; numbers, metrics, quotes, code, file paths, IDs, paper titles and note content are never compressed.
* `graphify` skill is installed and used for Phase 4 (graph and indexes).
* Run independent local fetchers in parallel (up to three at once); the decider and QA run serially per batch.

## 4. VAULT STRUCTURE AND NOTE SCHEMA

Per rule: "Adapt to the existing layout where it already works." This vault already has a working numbered-folder structure (`00_context` … `32_provenance_and_governance`) that does NOT match the `00_Index/01_Chats/...` layout in the original draft. Phase 1's audit works within the existing structure; new chat/decision/experiment notes are placed into the existing folders that already serve that purpose (e.g. `14_decisions/` for decisions, `08_experiments/` for experiments), not into newly invented top-level folders. Any genuine gap (no existing home for a note type) is flagged in the audit for a one-time confirmation, per Section 9's "move/restructure more than 10 notes" rule.

New source/meta folders (not part of the original numbered structure, so added alongside it):

```
Thesis_Project/
├── _sources/            raw inputs: chat exports, drive_mirror/ (never edited)
└── _meta/               progress.json, manifest.json, changelog.md, unverified.md,
                         conflicts.md, audit_report.md, batch_logs/
```

### 4.2 Frontmatter schema (every new/updated note)

```yaml
---
id: <stable id, e.g. DEC-20260514-02, EXP-clip-baseline-v3, CHAT-2026-05-14-a>
type: chat | decision | experiment | notebook | finding | dataset | model | paper | writing | index
title: <human title>
status: current | superseded | abandoned | open
created: YYYY-MM-DD          # date of the original event, not the date of writing the note
updated: YYYY-MM-DD
sources: [chat:..., nb:...#cell.., file:..., drive:..., paper:...]
supersedes: [[...]]          # optional
superseded_by: [[...]]       # optional
related: [[...], [...]]
verified: true | false       # set by QA
verified_against: [file/nb/drive refs QA checked]
confidence: high | medium | low
tags: [...]
---
```

### 4.3 Body sections

* `## Summary` — 2–5 lines.
* `## Details` — exact values, configs, metrics (tables preferred).
* `## Why / How we got here` — the chain of reasoning and the prior notes that led here.
* `## Evidence` — source references with the exact quoted line or value.
* `## History` — dated list of changes to this note, including any replaced content verbatim.
* `## Links` — backlinks and related notes.

Decision notes also require: `## Context`, `## Options considered`, `## Choice`, `## Decided by` (user / assistant-proposed → user-adopted), `## Consequences`.

## 5. SOURCES

1. The existing vault — audited first (Phase 1).
2. Chat history. No `_sources/chats/` export exists. Per user instruction (2026-10-27): use BOTH local Claude Code project-log folders under `%USERPROFILE%\.claude\projects\` — `E--Thesis` and `E--Thesis-Thesis-Project` — filtered to thesis-relevant content, instead of stopping to ask for an export.
3. Local project files — notebooks, scripts, configs, results, figures, drafts.
4. Google Drive — the thesis folder(s), via `vault-drive`.
5. Papers — PDFs locally or on Drive, plus arXiv IDs/DOIs mentioned in chats.

## 6. EXECUTION PHASES

(Unchanged from the original draft — Phase 0 Safety/Setup, Phase 1 Audit, Phase 2 Chats one-per-batch, Phase 3 Local files/Drive one-group-per-batch, Phase 4 Graph/Indexes every 5 batches, Phase 5 Final verification. See the pasted original for full phase text; this file adds only the corrections above.)

## 7. CHECKPOINTING AND RESUME

`_meta/progress.json` tracks phase, last_completed_batch, current_batch, queue, done_sources (sha256 list), graphify_last_run_batch, updated. Update it after every step, not only at batch end. On start, read it, read the last batch log, run `git status` (on `vault-reconciliation`). If mid-write, discard uncommitted changes for that batch only and redo from fetch. Never redo committed batches.

## 8. RETRIEVAL RULES FOR FUTURE SESSIONS (append to `CLAUDE.md` once Phase 5 completes)

```markdown
## Project memory — the vault is ground truth

- Before answering any question about this thesis's history, experiments, results, data,
  papers or decisions, look in the vault first: start at the existing top-level READMEs
  (`START_HERE.md`, `CURRENT_STATE.md`), then `14_decisions/DECISION_LOG.md` /
  `16_session_history/SESSION_LOG.md`, then follow [[links]]; use Grep across the vault for terms.
- Prefer notes with `status: current` and `verified: true`. If a note is superseded, follow
  `superseded_by`.
- Cite the vault note (and its source ref) when stating a past fact.
- If the vault has nothing on a topic, say so; do not invent history.
- When new work happens (new decision, run, result, paper), add it to the vault with the same
  schema, provenance and history rules (see VAULT_BUILD_PROMPT.md sections 1 and 4), and append
  it to the session/decision log.
```

## 9. WHEN TO ASK ME

Ask (briefly, batched) only when: two sources of equal authority conflict and the data can't settle it, or a step would move/restructure more than 10 existing notes at once. Chat-export and chat-source-list confirmations are already resolved per Section 5 above. Otherwise, make the reasonable call, record it in the batch log, and keep going.

## 10. DONE MEANS

* Every thesis chat, notebook, results file, dataset, Drive file and paper is in the manifest as `done`, `skipped (reason)`, or `unverified (reason)`.
* Every decision note has context, options, choice, rationale, who decided, and sources.
* Every finding links to the experiment, notebook output and data that support it.
* The timeline runs continuously from the first chat to today.
* No broken links, no unsourced claims outside `_meta/unverified.md`, nothing deleted.
* `CLAUDE.md` contains the retrieval rules.
