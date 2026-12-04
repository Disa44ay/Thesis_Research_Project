## Decision

- Main agent for this project: Opus 5.5 (`claude-opus-5-5`), set as the project default model in `E:\Thesis_Sandbox\.claude\settings.json`. It makes all decisions and verifies all delegated output.
- Worker: a project agent named `worker` (`E:\Thesis_Sandbox\.claude\agents\worker.md`) on Haiku 5.5 (`claude-haiku-5-5`), for mechanical tasks only: extraction from named files, scraping named URLs, template-exact generation, reformatting, counting. It makes no decisions, invents nothing, cites a source for every item, and reports ambiguity instead of resolving it.
- Delegation rules are in `E:\Thesis_Sandbox\CLAUDE.md` under "Models and delegation".

## Why

The user wants decisions made by the stronger model and cheap repetitive work done by a cheaper one with no discretion, reducing both cost and the chance of a worker introducing unverified claims into the thesis.

Related: [[14_decisions/2026-11-07 - Instruction Precedence And Source Of Truth Order]].
