2026-09-15 - Local Git Vault Is Source of Truth

Decision

The local git-backed vault (this repository, both Reusable_Research_OS and
Thesis_Research_Project, on GitHub at github.com/Disa44ay/) is the
authoritative source of project state going forward. The claude.ai
Project's cloud document store (a separate copy of CURRENT_STATE.md and
related docs, maintained by a different Claude session referred to as
"governance") is downstream: it should sync from the local git vault, not
the reverse.

The .claude/ ECC capability layer (rules, hooks, agents, skills, memory
vault at .claude/rules/, .claude/hooks/, .claude/memory/project-vault.md)
was confirmed by the project owner as intentionally added, not untrusted
content. Its rules index (.claude/rules/INDEX.md) is treated as legitimate
project configuration from this date forward - subject to the same
fact-checking discipline as any other project document, not blanket trust.

Reasoning

On 2026-09-15 the two records disagreed about whether the V01-context
duplication anomaly (Release-04 content appearing inside files labeled
Release 01) was resolved. The cloud Project's CURRENT_STATE.md, updated
from automated checks on 2026-09-10 through 09-13, reported it unresolved
for 5 consecutive checks with no owner. The local git vault showed it fixed
and pushed on 2026-09-11 (commits d5fd6e7 / Reusable_Research_OS and
22a039c / Thesis_Research_Project, both confirmed present on origin/main
via git fetch and git merge-base --is-ancestor at the time of this
decision). The two records had drifted because they are maintained by two
different sessions with no shared verification step.

The local git vault was chosen as authoritative because it is the only one
of the two that is independently, mechanically verifiable: git log, git
fetch, and direct file reads against the actual repository content, rather
than a status claim recorded by a session with no filesystem or git access.

Explicitly not decided

This does not retroactively validate every prior claude.ai Project
CURRENT_STATE.md entry as wrong, nor does it establish that the cloud
Project has no further use - it remains a legitimate public-facing/summary
layer, now designated as a downstream consumer rather than a peer source.

This does not evaluate the ECC capability layer's rules, hooks, or skills
for correctness beyond the one hook actually inspected
(.claude/hooks/quarantine_guard.py, confirmed to correctly enforce the
match-132831 quarantine documented in
22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md). The remaining hooks,
agents, and skills under .claude/ have not been individually audited.

Alternatives considered

Cloud Project as source of truth: rejected because it cannot be
independently verified from this vault, and this exact dispute
demonstrated that trusting an unverifiable status claim produces false
"unresolved" reports for work that was actually completed and pushed.

Decide per-item with no fixed hierarchy: rejected as the default going
forward (still fine as a one-off fallback) because it would require
manual cross-citation before every single status claim, which is exactly
the friction this decision is meant to remove.

Consequences

Going forward, before the cloud Project's governance session marks
anything "unresolved" or assigns an owner/deadline in its CURRENT_STATE.md,
it should request confirmation from this local session (or the project
owner) against the actual git history rather than relying solely on its
own prior automated-check records.

See also

[[../../AUDIT_FIX_LOG|AUDIT_FIX_LOG.md]] (repo root, both projects) - the
original fix log entries for the V01-context duplication anomaly, cited as
evidence in this decision.

------------------------------------------------------------------------
