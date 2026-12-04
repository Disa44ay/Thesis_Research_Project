# Question and scope

[Roadmap](../README.md) | [Next: Feasibility](02-feasibility.md)

The task is ball action anticipation: a model observes 30 seconds of a match and predicts every ball action of 10 classes in the next 5 seconds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/journey-dark.svg">
  <img alt="Timeline of the thesis from 10 August to 16 November 2026" src="../assets/diagrams/journey.svg">
</picture>

## How the scope narrowed

| Date | Decision | Why |
|---|---|---|
| 10 Aug | [Stay inside football](../archive/vault/14_decisions/2026-08-10%20-%20Football%20Scope%20Locked.md) | A two-day title deadline favoured depth in one domain over another broad survey |
| 10 Aug | [Prefer data that can be downloaded now](../archive/vault/14_decisions/2026-08-10%20-%20Dataset%20Access%20Preference.md) | The schedule could not absorb an uncertain approval |
| 10 Aug | [Cap manual annotation at 100 to 150 samples](../archive/vault/14_decisions/2026-08-10%20-%20Annotation%20Ceiling.md) | Only two people could be assumed to work continuously |
| 10 Aug | [Multimodality is a preference](../archive/vault/14_decisions/2026-08-10%20-%20Multimodality%20Is%20Preference%20Not%20Requirement.md) | A second input has to add measurable information |
| 10 Aug | [Pay for some research compute, none for hosting](../archive/vault/14_decisions/2026-08-10%20-%20Research%20Compute%20Expanded%20Deployment%20Still%20Free.md) | Enough to train, within the budget |
| 12 Aug | [Observe 30 s, predict 5 s](../archive/vault/14_decisions/2026-08-12%20-%20BAA%20Benchmark%20Protocol%2030s%20to%205s.md) | Keeps the several-actions form of earlier anticipation work |
| 12 Aug | [Narrow to relation-aware anticipation](../archive/vault/14_decisions/2026-08-12%20-%20Candidate%2001%20Narrowed%20to%20Relation%20Aware%20Multimodal%20BAA.md) | The broader game-state ideas already existed in the literature we found |
| 12 Aug | [No end-to-end training on raw 4K](../archive/vault/14_decisions/2026-08-12%20-%20Raw%204K%20End%20to%20End%20Training%20Rejected.md) | Too expensive. Extract frozen features once, train on them many times |
| 12 Aug | [Use SoccerTrack v2](../archive/vault/14_decisions/2026-08-12%20-%20SoccerTrack%20v2%20Primary%20Feasibility%20Dataset.md) | Direct access to the full public release |
| 11 Nov | [Final title](../archive/vault/14_decisions/2026-11-11%20-%20Title%20Changed%20To%20Positions%20Over%20Pixels%20And%20Anticipation%20Framing.md) | Reframed around what a fused model uses to anticipate |

## Process decisions from the first week

- [Keep several candidate titles open](../archive/vault/14_decisions/2026-08-10%20-%20Candidate%20Title%20Strategy.md) until the topic survived checking.
- [Related work and proposal first](../archive/vault/14_decisions/2026-08-12%20-%20Strategic%20Related%20Work%20and%20Proposal%20Sprint.md), exploration paused.
- [External AI helpers](../archive/vault/14_decisions/2026-08-12%20-%20External%20AI%20Helper%20Strategy.md), with every finding checked against a primary source before it counted.

---

[Roadmap](../README.md) | [Next: Feasibility](02-feasibility.md)
