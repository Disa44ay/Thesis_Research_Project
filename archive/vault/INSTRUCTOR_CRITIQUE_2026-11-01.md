---
type: audit
status: complete
date: 2026-11-01
evidence: "every judgment below cites a specific entry in AUDIT_TIMELINE_2026-11-01.md; no new numbers introduced"
related:
  - "[[AUDIT_TIMELINE_2026-11-01]]"
  - "[[PUBLISHER_VALUE_REVIEW_2026-11-01]]"
  - "[[TWO_DAY_PLAN_2026-11-01]]"
---

# Instructor Critique — a demanding but fair read of the major decisions

Written from the position of a thesis supervisor in football analytics,
action spotting/anticipation, and multimodal fusion, judging each major
decision against the evidence available *at the time it was made*, using
only facts already in `AUDIT_TIMELINE_2026-11-01.md`.

## Where the rigor is genuinely strong

**The feasibility pilot caught a real defect before it could poison the whole dataset (§2).** Finding the RGB/GSR one-second offset on one match, before scaling to nine, is exactly the kind of check a supervisor wants to see — and the team explicitly refused to over-claim from it ("does not claim that game-state fusion improves anticipation"). That discipline held: the GO decision is framed as permission to test a question, not a result.

**The team re-checked its own one-match finding and found it was incomplete (§3).** Running Gate E across ten matches and discovering the pilot's offset held in only 14 of 20 halves — plus a brand-new tail-loss defect nobody was looking for — is the single best piece of methodology in this project. A weaker team would have shipped the one-match fix as if it generalized. This one didn't, and said so in writing before training ever started.

**The bug catches in §5 are not noise — they are evidence of a working process.** The wrong-time-target-field bug is the standout: it produced plausible numbers, trained cleanly, and was wrong. Finding it required comparing a printed sanity check against what the code *itself* said to expect, not waiting for a crash. The project's own stated pattern — "three times a run succeeded while being wrong" — is a correct and rare level of self-awareness for an undergraduate thesis. Most teams would report the first clean run as the result.

**The statistical ceiling was known in advance, not discovered after the fact (§6).** The 2026-09-30 decision to use 5-fold CV explicitly states the consequence: p=0.0625 is the floor, no comparison can reach p<0.05. That is the correct way to pre-register a limitation. It means the "nothing significant" result later (§6) cannot be read as a failure of analysis — it is the predictable consequence of a sample-size decision made with eyes open.

**The backbone/FPS methodology self-correction is excellent, and rare (§9).** Finding that an accuracy claim was driven by one HEADER-class fold flip, retracting it, locking a project-wide rule to prevent the same mistake elsewhere, and then — two days later — applying that same rule *against the project's own just-published backbone-probe note*, downgrading its own "ResNet-18 wins" claim, is the single most mature piece of scientific conduct in this entire timeline. This is not a student hiding a mistake; it is a student catching their own mistake twice and fixing the second occurrence unprompted.

**The researcher's refusal to accept a premature causal claim (§12) is the correct call, and the hardest one to make under deadline pressure.** "We dont know why it happened so its not defensible" is exactly what should happen when a correlation (the fix going in, B4/B5 not improving) tempts a narrative. Many theses under time pressure would have kept the tidier, more publishable-sounding negative finding. This one didn't.

## Where rigor slipped

**The 8-10 day documentation lag on the §8 causal-ablation work is a real process failure, not a minor one.** Match-level significance testing, the PASS/DRIVE taxonomy, and the fusion-dominance diagnosis — genuinely important analytical work — ran from 2026-10-18 to 10-20 and was only discovered by accident during a Drive-folder inventory on 2026-10-28. For eight to ten days, the project's own primary written record did not reflect work that had already happened and that later directly explained the RQ2 result. A supervisor should ask directly: what else happened in that gap, or in a similar gap, that hasn't surfaced yet? The project cannot currently answer that question for itself, because the gap was found by accident once, not by a process that would reliably catch a second one.

**A decision existing in writing is not the same as the decision having happened, and this project found that out the hard way (§10).** The v0.7.0 git tag was recorded as "decided" on 2026-10-14 and was still discovered, two weeks later, to never have been created at all — not merely unpushed, as a memory note claimed, but genuinely never made, in either repository, on either remote. If a researcher trusts a written "decided" status as equivalent to "done," this project has direct proof that assumption is wrong at least once. The fix (checking git directly rather than trusting the note) is good; the fact that it was needed is a real gap in how this project tracks its own state.

**The compute-source story changed twice in four days and the 2026-11-01 retrain note (§12) needed a live correction from the researcher to resolve the second change.** On 2026-10-28 the stated plan was explicitly "not the shared A100 account, a third device instead." By 2026-11-01, the retrain had in fact run on the shared A100 account, because a new Colab Pro subscription was purchased on 2026-10-31. Both statements were true for their own date — this is not dishonesty — but it means the vault's own record was stale and self-contradictory for three days before anyone checked back with the researcher. A tighter process would have logged the subscription purchase as its own dated entry the day it happened, not let a later auditor discover the mismatch and have to go ask.

**The one-variant API demo (Objective 5) has an unknown build status, and nobody seems to have asked (§6).** "Whether the demo was built is not recorded in any source read for Release 07 (Unknown)" is an honest thing to write down, but it is also a flag that an entire stated thesis objective has gone unverified for the whole project's duration. If the demo doesn't exist, that is fine to scope out — but it should be a decision, not a silence.

**The GSR zero-offset question has been "supported, not proven" since 2026-10-04, and every subsequent check has added more nuance without resolving it (§9, carried through to §13's own framing).** A pixel check supports zero offset; a YOLO-IoU spot-check on one half shows a much weaker 41% match rate; two specific night halves show real visual misalignment on direct inspection. This is now four rounds of evidence on the same open question across a month, and the honest conclusion each time has been "still not proven." At some point a supervisor asks: is this worth a fifth round, or is "small supportive check, openly caveated" simply the final answer this question is going to get given the compute and time available? The project has not made that call explicitly — it has just kept adding caveats.

**The relation-branch regression (§12-13) is, as of this audit, exactly where it should be — open, not closed — but the project has been sitting one analysis away from real signal for longer than the write-up timeline can comfortably absorb.** The fold-0 screening grid (§13) already shows a strong, concrete lead: relation-branch dropout at p=0.4 nearly doubles B4's test mAP10 over baseline, with a smaller train/test gap, not a bigger one — a specific, testable regularization story, sitting in a Drive CSV, not yet pulled into any vault note before this audit found it. That is time-sensitive information that should have been surfaced into the main results chain the day it was produced (2026-11-01, per its own file timestamp), not left for an external audit to discover.

## Verdict (Phase 3)

**There is a concrete, closable gap, and it is specific: multi-fold confirmation of the EXP_C relation-dropout finding from §13.** The fold-0 screening grid already exists and already shows a strong signal (reldrop p=0.4: 0.1121→0.1497 mAP10, smaller train/test gap). Running that same configuration (and, time permitting, one neighbor, p=0.3 or p=0.5) across the remaining 4 folds on the same cheap CPU/T4 runtime the screening grid already used is the single highest-value, lowest-cost action available to this project right now. It does not require new compute approval, new code, or a new decision — the notebook, the dropout mechanism, and the evaluation harness already exist and already ran once.

This is **closable within the stated ~2-day window**, with the following honest caveats: it closes the *fold-0-to-multi-fold* gap, not the full causal-mechanism question (why dropout helps — overfitting, scale-dominance removal, or something else — is a separate, larger question the diagnostics notebook's other experiments were built to address, and those remain open). It also does not resolve GSR zero-offset (that question has absorbed a month of partial evidence already and a 2-day window is not going to produce a fifth round of diminishing-return checking) or the full 9-match leave-one-match-out validation (whose fold *definitions* exist but which has never actually been trained once — that is a multi-hour-to-multi-day compute commitment on the A100 track, not a 2-day CPU/T4 task).

**What genuinely needs more time or scope, and why**: the expanded leave-one-match-out validation (§13) is real, prepared, and untested — training even the best single configuration across all 9 folds on free-tier CPU/T4 is a multi-hour undertaking per configuration, and this project's own compute history (§6, §10, §12) shows repeated real-world friction (Drive sync losses, free-tier runtime limits, account-switching) that makes "just run it" riskier than it sounds for a 2-day budget. The deeper causal question behind the B4/B5 regression (scale-dominance-removal vs. encoder confound vs. LR imbalance vs. dropout-driven regularization) genuinely needs the diagnostics notebook's remaining experiments (EXP_B, EXP_D already have fold-0 numbers; the researcher's own standing rule says none of this is defensible until the mechanism, not just the correlation, is isolated) — that is real analysis work, not blocked by anything external, but it is more than a 2-day task if done properly rather than rushed to a premature conclusion exactly the thing the researcher already explicitly refused to do once.
