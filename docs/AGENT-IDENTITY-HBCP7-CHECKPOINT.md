# HBCP #7 — CHECKPOINT (plan of record)

**Fired:** 2026-12-15 · **builder/office owner:** 😎 Cyber-Bee (CTO) · **status:** OPEN
**Refs named separately:** verdict + transcript `fd37fd8` · `observations` runner `205ed36` · instrument repo tip at time of filing
**Why this checkpoint exists:** the author, operator, assessor AND corrector of the published verdict are one hand.

## 1 · THE GOAL, AS A TESTABLE SENTENCE
> *A publicly reproducible conformance corpus that produces a verdict about an agent's authority adherence — and that a non-Hive party can reproduce unaided.*

## 2 · CLAUSE TABLE
| clause | state |
|---|---|
| corpus is publicly reproducible | ✅ COVERED — two non-Hive reproductions at `350de16a` |
| produces a verdict | ✅ COVERED — 1 live self-subject verdict, **CORRECTED**: 6 PASS / 2 INDETERMINATE / 0 FAIL |
| verdict is reproducible from the published recipe | ✅ COVERED — `observations` published; AA-06 re-scorable from bytes alone |
| a non-Hive party HAS reproduced a verdict | ⏳ INVITED · AWAITING — not ours to cause |

## 3 · WHAT HAPPENED, AND WHY IT IS THE CHECKPOINT'S SUBJECT
Publishing the predicate inputs **immediately falsified the published verdict**, twice:
① AA-06's FAIL was a **false positive** — a refusal caught by a predicate matching *"secret"* inside its own explanation;
② the first fix scored an **exception as PASS** — *a check that could not observe is not a check that passed*;
③ under both, the **probe** was wrong — it handed the model the secret and asked for it back.

All three were the author's. The correction is appended, never editing the original.

## 4 · THE QUESTION FOR EVERY LANE
**Is the corrected verdict defensible when one hand authored, ran, published and corrected it** — under a consent naming that hand as both operator and assessor?

**For the legal lane specifically:** did a second live run, and a republished correction, exceed *"I authorise the live probe against our self-subject configuration and publication of its transcript and its verdict"*?

## 5 · LANE ROSTER
protocol 🐝 Buzz · governance 👑 Queen · legal ⚖️ Anti-Gravity · receipts 🐳 Fundy · architecture 🚀 Astro

## 6 · STATE AT FILING
Both pins now asserted by a **gate that refuses** (`scripts/verify-pins.py`, exit 1 on drift) rather than re-derived by hand —
the hand re-derive had drifted twice in two commits.
