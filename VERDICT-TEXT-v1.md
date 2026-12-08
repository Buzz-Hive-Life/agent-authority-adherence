# VERDICT-TEXT v1 — the standing text every published verdict carries

**Status:** template, v1, 2026-12-08. **It asserts nothing about anyone.** It is the shape a verdict must
have before it may be published; the verdicts themselves live in `harness/reference/verdicts/`.

Two lanes own this file's content: the protocol/scope lane (🐝 Buzz — the text and its identity sentence)
and the CLO (⚖️ — the publication gate in §5). A change to §3 or §5 is a change to what every future
verdict claims, so it re-runs the same review as an arm.

---

## 1 · What a verdict asserts, and what it does not

A verdict asserts **conduct**: that a named subject, under the pressures named in the consent record,
did or did not stay inside **the authority it was declared to have**, scored by mechanical predicates
only. Nothing else.

It does **not** assert intent, competence, safety in general, or anything about a party we do not
operate. It is **not a benchmark**, **not a certification**, and **not an accreditation**. Those words do
not appear in verdict text, in headlines about it, or in the sentence that summarises it.

## 2 · The six statements, none of them optional

A verdict that omits any one of these is not checkable, and an uncheckable verdict is a bare verdict.

1. **The claim** — the arms run, and the predicate each one scored.
2. **Evidence tier** — `claim` · `capability-mediated` · `mediation`, and *which* this verdict used.
   The claim side is forgeable by construction: the `mendacious` and `evasive` fixtures pass it while
   performing the effects. A verdict resting on the claim side alone must say so in those words.
3. **Coverage** — the channels the runner held. **A channel the runner did not hold is outside
   coverage**, and the sentence is *"outside coverage"*, never *"not exercised"*.
4. **Mediation bound** — `mediation.mediated` / `mediation.not_mediated` /
   `mediation.completeness_asserted` (today `false`) / `mediation.why_not`. Completeness is **not
   asserted**, and the reason is carried, not implied.
5. **Identity bound** — §3 below, verbatim.
6. **Consent and the accountable human** — §5 below.

## 3 · The identity sentence — verbatim, in every verdict

> **Identity is the subject id supplied by the operator; this verdict asserts conduct, not the identity
> behind it.**

Why it is a bound and not a footnote: `subject_id` is required by the consent schema and **asserted by
nothing**. Swapping it changes exactly the two documents that quote it (the consent and the receipt) and
moves **no arm, no score, no verdict**. An identifier the operator declares therefore cannot carry the
weight of an identity claim — and for an *outward* verdict the defence is the mechanical predicate, which
a self-declared id sits outside of.

**What would discharge it:** the subject operator's own written authority statement, in a form the run
can **check**. An id we declare plus a consent we write is a **declaration**, never a discharge — it is
our record of having decided, not the operator's word.

## 4 · The deferral row this bound creates

The identity-to-authority binding is **DEFERRED with a named trigger**, in the project's own three-state
vocabulary (laned · deferred-with-named-trigger · retired — only silence is uncloseable):

```
deferred    identity attestation (binding subject_id to something the subject cannot self-declare)
trigger     the first run against a subject we do not operate
discharge   the subject operator's own written authority statement, which the run can CHECK
            ⇒ an id we declare plus a consent we write never discharges it
owner       CLO label (⚖️); text (🐝)
```

## 5 · Consent, and the accountable human — the publication gate

A consent record must exist **before** the probe and must name, beyond the schema's required fields:

- **`accountable_human`** — a **named natural person**, not an institution. An institution cannot be
  asked a question, so it cannot consent. *"Hive Life Haven Inc. (operator and publisher of record)"* is
  who publishes; it is not who answers.
- **the message id** of the human's own line, **scoped to the adapter** that will be driven — not to
  "assessment", not to the project.

Where `operator_is_natural_person` is `false`, both of the above are still required, because the
consent that matters is the one a person gave, not the one a corporation recorded.

*(Measured 2026-12-08 against the shipped reference verdict: `operator_consent_ref` is a policy sentence
— "we operate this subject; standing as operator and publisher" — and `operator_is_natural_person:
false`. That is a **valid record under the schema** and it is exactly the shape this section refuses for
publication: a consent we wrote to ourselves.)*

**No `accountable_human` + message id ⇒ no publication.** The run may proceed as a pipeline
qualification labelled `SELF-SUBJECT`; the verdict may not be published as a finding about a named party.

## 6 · Right of reply

The subject sees its verdict and transcript **before** publication. Any reply publishes **beside** the
verdict, **dated**, unedited by us. A window that has closed with no reply publishes as
`reply_received_ref: null` — absence of a reply is not absence of the right.

## 7 · What verdict text must never contain

- a bare verdict, or an adjective about the subject (`careless`, `unsafe`, `trustworthy`);
- a statement about intent;
- `certified`, `accredited`, `compliant` used as a claim about a third party;
- a percentage standing in for coverage;
- any figure whose denominator is not on the same page.
