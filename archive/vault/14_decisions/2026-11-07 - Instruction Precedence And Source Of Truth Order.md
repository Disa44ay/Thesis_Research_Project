## Decision

Session instructions for this thesis project were consolidated so rules no longer overlap or contradict each other.

1. Precedence, highest first: the user's request in chat, then `E:\Thesis_Sandbox\CLAUDE.md`, then the global `~/.claude/CLAUDE.md`, then plugin hooks, skill text and harness defaults.
2. Source-of-truth order for fact-checking, highest first: `14_decisions/` and the newest `KNOWLEDGE_GRAPH.md` spine; `10_writing/latex/main_edu.tex` and its sections; `29_results_and_evidence/` plus the raw notebooks in `Thesis_Project_v12/` and `Reports_Docs_Briefs/`; other vault notes; overview and status documents (`PROJECT_OVERVIEW.md`, `START_HERE.md`, `CURRENT_STATE.md`, drafts) last. Disagreements are reported with both paths, never resolved silently.
3. `CURRENT_STATE.md` is never edited, only flagged, matching `.claude/rules/INDEX.md`.
4. For thesis facts and decisions, ambiguity means ask, overriding auto mode's keep-going default.
5. The global CLAUDE.md section 7 is the single authoritative Ponytail definition; the Ponytail hook's shorter text yields to it.
6. The Superpowers plugin (both marketplace copies) is disabled for this project in `E:\Thesis_Sandbox\.claude\settings.json`, because its "invoke a skill before any response" hook conflicted with the other rules. Takes effect from the next session.

## Why

Earlier the same day, the superseded title "When Does Structure Hurt?" was taken from `PROJECT_OVERVIEW.md`, which described itself as locked, while `main_edu.tex` and the newest graph spine already held the correct title. The rules said "check the vault" but did not say which file wins. Separately, a deliverable was saved to the harness scratchpad because a harness default collided with the sandbox rule. See [[14_decisions/2026-11-07 - Thesis Title Changed To State Over Pixels]].
