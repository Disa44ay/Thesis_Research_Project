---
type: audit
status: complete
date: 2026-11-01
evidence: "every judgment below cites AUDIT_TIMELINE_2026-11-01.md; no new numbers introduced"
related:
  - "[[AUDIT_TIMELINE_2026-11-01]]"
  - "[[INSTRUCTOR_CRITIQUE_2026-11-01]]"
  - "[[TWO_DAY_PLAN_2026-11-01]]"
---

# Publisher/Reviewer Value Review

Written as an anonymous peer reviewer for a sports-analytics/multimodal-ML
venue, or a SoccerNet-challenge-paper reviewer specifically, assessing the
work as reconstructed in `AUDIT_TIMELINE_2026-11-01.md` — not an
aspirational version of it.

## Is this a contribution, or infrastructure/replication?

Mostly the latter, honestly assessed, with one real empirical result
sitting inside it.

The data pipeline (§3-4 of the timeline), the bug-fixing discipline (§5),
and the two independent model-training runs (§6, §12) are substantial
engineering work, correctly executed, and well-documented — but none of
that, on its own, is a contribution a venue would accept. It is the
infrastructure a contribution needs to stand on, done competently.

The one piece that *is* a genuine empirical result: **a controlled
comparison of explicit game-state fusion against visual-only short-horizon
ball-action anticipation, on a public dataset nobody else has used for
this exact task, with a result that replicates on a second, independent
training run with a fixed input pipeline (§12).** That the B2>B3>B5>B4
ranking held, with every delta inside noise, across two separate runs
(original 5-fold CV, then a full retrain with a corrected normalization
bug and a unified feature set) is a real robustness check most single-run
thesis results never get. That part is reviewer-defensible as presented.

## The single most publishable finding so far, and why

**State-only and simple fusion beat visual-only, directionally and
consistently, and that direction survives a second independent run.**
B2 (state) and B3 (fusion) beat B1 (visual-only) on 4 of 5 folds each in
the original run (§6); the retrain's B2 moved further ahead, not away,
from that story (+0.0102, §12); match-level bootstrap CIs at n=9 exclude
zero for both comparisons (§8). None of this clears a formal significance
threshold — and the project's own documentation is honest about exactly
why (the n=5-fold Wilcoxon ceiling of p=0.0625 was known in advance,
§6) — but a *consistent, replicated directional effect with CIs excluding
zero, honestly labeled as directional*, is a publishable framing at a
workshop or a dataset-focused venue. It is not a SOTA claim and should
never be framed as one.

**What makes it defensible**: two independent training runs, a
pre-registered and disclosed statistical ceiling rather than a post-hoc
excuse for it, a dataset-revision-drift problem caught and handled rather
than ignored (the v1.0→v1.2 transition, timeline §3), and a documented
chain of caught-and-fixed bugs that could each have silently inflated or
deflated a result (§5) — a reviewer who checks the methodology section
will find the project checking its own work, not asserting it.

**What makes it not-yet-defensible, or risks a desk reject if overstated**:
(1) nine matches is a genuinely small evaluation set for any claim stronger
than "directional" — this project already knows that and says so, which is
the right call, but a venue reviewer will still flag it; (2) the official
scorer and the main protocol *disagree* on where B4 ranks (§6) — any paper
draft needs to pick one framing and disclose the other, not quietly drop
the inconvenient one; (3) the GSR zero-offset alignment question is still
open after a month of partial evidence (§9, §13) — if a reviewer asks "how
do you know your game-state inputs are actually time-aligned with the
video," the honest answer today is "mostly, with two documented
counterexamples," which is a real weakness in a fusion paper specifically,
since the entire contribution depends on that alignment being real; (4)
the relation-aware result (B4/B5 vs. B3) is explicitly, correctly, not
yet a defensible claim in either direction (§12) — any paper draft that
tries to say something definitive about RQ2 right now would be making
exactly the claim the researcher already refused to let stand.

## The cheapest, highest-leverage addition to move toward a real contribution

**Finish the multi-fold confirmation of the relation-branch-dropout finding
(§13) and, if it holds, reframe RQ2's answer around it.** This is concrete
and effort-scoped: the fold-0 screening grid already ran on free-tier
CPU/T4 compute and already shows a specific, named mechanism (dropout
p=0.4, 0.1121→0.1497 mAP10, smaller not larger train/test gap) — running
the same single configuration across the remaining 4 folds is a few hours
of compute on infrastructure that already exists, not a new experiment
design. If it replicates, the paper's RQ2 answer stops being "relations
didn't help, we don't know why" and becomes something closer to "relations
only help once the branch is regularized against dominating the fused
representation by raw scale" — a mechanistic finding about multimodal
fusion with relational features, which is a genuinely citable
contribution for a venue focused on model behavior, not just accuracy
leaderboards. If it does *not* replicate across folds, that is still
useful and cheap to know before the write-up locks in a framing around it.

The second-cheapest addition, lower priority: resolve the GSR
zero-offset question's scope explicitly in the write-up rather than
adding a fifth round of partial evidence — state plainly, once, "pixel-
and overlay-based checks are directionally supportive with two documented
counterexamples on night halves; this is a known limitation of this
dataset release, not of the fusion method" and move on. That costs zero
new compute and directly removes a point a reviewer would otherwise press
on repeatedly.
