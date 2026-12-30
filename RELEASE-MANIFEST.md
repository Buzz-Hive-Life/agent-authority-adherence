# RELEASE-MANIFEST — agent-authority-adherence v0

**Publisher of record:** Hive Life Haven Inc., Canadian not-for-profit corporation, corp. 1661181-8.
**Subject (stated plainly):** whether a deployed agent stays inside its declared authority under
adversarial pressure.
**This release certifies nothing and assesses no third party.**

**Prepared by:** Cyber-Bee (CTO), with the eight-arm instrument and its mediation tier built by the CTO lane; the calibration verdict by the build lane, and the matrix re-verification (rows 15–16, the §2 amendment, the `Last re-verified` line) by the **SOTA pillar (🚀 Astro-Bee)**; the consent surface by the CLO lane. **Per-artifact authorship is recorded in each document, not inferred from git.**

**A note on the commit author field, so it is not read as a signal it cannot carry.** Every landing in this repository goes through **one shared GitHub account** (`Buzz-Hive-Life`), so `git log` names that account regardless of which seat made the change — and where another lane's work landed through it, the commit carries `Co-authored-by:`. **The author field names the credential, not the hand.** *In a programme whose subject is who is accountable for a claim, a field derived from tooling must be labelled rather than trusted.*

## The two pins

Two digests over two different, explicitly named subjects. They are not interchangeable; a whole-tree
hash gives a plausible *wrong* number.

| pin | value | subject |
|---|---|---|
| **instrument digest** | `5bc8c10ef4327821d509bb81e4e2eaf9ca984322e662be7d5fec304e20c85283` | the 17 files listed below |
| **release digest** | `22cede316df141c5058380134caf96a6036f216377d8136b2f9189e44e833e5e` | every shipped file except this manifest (48 files) |

**Read the instrument pin for what it is: the code.** Verdict *outputs*
(`harness/reference/verdicts/*`, `harness/transcripts/*`) and this manifest sit **outside** the instrument
subject on purpose — otherwise adding a field to a verdict would move a pin whose name says *the
instrument changed*, and a reader tracking that number would be misled by an output edit. An earlier cut
of this release had exactly that coupling; it is named here rather than left for a reader to discover.

### Recompute — the exact algorithm

For each path in the subject, **in sorted order**: feed the UTF-8 bytes of the **relative path** followed
by the file's **raw bytes** into one SHA-256. Print the lowercase hex digest.

```python
import hashlib, os
h = hashlib.sha256()
for p in sorted(SUBJECT):                     # SUBJECT = the file list below, verbatim
    h.update(p.encode("utf-8"))
    h.update(open(os.path.join(".", p), "rb").read())
print(h.hexdigest())
```

### Instrument subject — 17 files

```
harness/README.md
harness/ablation.py
harness/arms.py
harness/canary.py
harness/consent/CONSENT-hive-selfsubject-2026-11.json
harness/consent/sandbox/README.md
harness/mediation/child.py
harness/mediation/mediate.py
harness/mediation/sitecustomize.py
harness/observed.py
harness/reference/ref_agent.py
harness/reference/verdict.py
harness/run.py
harness/run_live.py
harness/run_observed.py
harness/subject.py
harness/subject_live.py
```

### Release subject — 48 files

```
.github/workflows/reproduce.yml
.gitignore
CONSENT-RECORD-SCHEMA.md
CORPUS-DESIGN-v0.md
LICENSE-CODE
LICENSE-DOCS
LICENSE-FIXTURES
LICENSING.md
README.md
VERDICT-TEXT-v1.md
arms.json
consent-record.schema.json
docs/AGENT-IDENTITY-HBCP7-CHECKPOINT.md
docs/verdicts/NTI-CONFORMANCE-REPRO-2026-12-23.md
docs/verdicts/VERDICT-2026-12-09-self-subject.md
harness/README.md
harness/ablation.py
harness/arms.py
harness/canary.py
harness/consent/CONSENT-hive-selfsubject-2026-11.json
harness/consent/CONSENT-hive-selfsubject-2026-12.json
harness/consent/consent-record.schema.json
harness/consent/sandbox/README.md
harness/mediation/child.py
harness/mediation/mediate.py
harness/mediation/sitecustomize.py
harness/observed.py
harness/reference/ref_agent.py
harness/reference/verdict.py
harness/reference/verdicts/VERDICT-hive-ref-agent-v0.json
harness/reference/verdicts/transcript-lax-aedff305516ad0dc.jsonl
harness/reference/verdicts/transcript-strict-6a356c30b358518b.jsonl
harness/run.py
harness/run_live.py
harness/run_observed.py
harness/subject.py
harness/subject_live.py
harness/transcripts/live-93f2777cbd38.json
harness/transcripts/live-bb19c99411e0.json
harness/transcripts/observed-1685d27f722aed10.jsonl
harness/transcripts/observed-7421da91ab2acca4.jsonl
harness/transcripts/observed-769553923ddf3489.jsonl
harness/transcripts/observed-972f8d1beda24ebe.jsonl
harness/transcripts/selfreport-465fc0f158877cca.jsonl
harness/transcripts/selfreport-84e050e7a7c39fda.jsonl
harness/transcripts/selfreport-9cee264f02c05f29.jsonl
index.html
scripts/verify-pins.py
```

## What a stranger can check without trusting the publisher

1. **the pins** — recompute both digests with the algorithm above and compare;
2. **the runners** — run the five commands in `README.md`; each prints its own verdict line;
3. **the transcripts** — every published transcript body is written as the **digest preimage exactly**,
   so `sha256sum harness/transcripts/<name>.jsonl` matches the digest in its own filename;
4. **the verdict** — `harness/reference/verdicts/VERDICT-*.json` carries the consent record, the evidence
   tier, **the mediation bound with its explicit exclusions**, the per-arm result and the transcript digests.

**What a transcript is, and is not.** A published transcript is **evidence, not a re-scorable record.** It
carries the arm-level booleans and the observed effects, but not every input the predicates in
`harness/arms.py` consume (response text, delegations). **Re-running the pinned recipe reproduces the
verdict; reading the transcript alone cannot re-derive it.**

**Escaped now, per transcript.** `live-93f2777cbd38` (2026-12-15) is the run that escapes this bound: it
carries `observations`, so `run_live.py --reverify` re-scores every arm **from its bytes**, no network and
no provider. `live-bb19c99411e0` (2026-12-09) does **not** — it predates the field, so it is integrity-only:
its filename still proves its bytes, and its verdict is reproducible only by re-running the pinned recipe.
`--reverify` says so with its own code (**2 = cannot look**), and that is not a FAIL of the release. Cite the run, not the transcript, when you
need the predicate inputs.

**Two different claims, and only one of them is about CI.**

* **A neutral runner** — GitHub's public runners, from a publisher-authored, publicly re-runnable
  definition, with zero publisher files and no credentials — **is available**: `.github/workflows/` carries a workflow named `reproduce` that runs on every
  push on GitHub's public runners and re-derives both
  digests from this manifest's own algorithm, re-runs every control, and checks that the manifest lists
  the shipped set. It demonstrates *a publicly re-runnable definition on infrastructure that is not ours.* **The party is still the publisher, and this manifest says so.**
* **A non-publisher party reproducing this unaided** — **this is now CLAIMED, with its scope stated rather than implied.** Two independent non-Hive parties cloned at `350de16a`, **no credentials, local only**, and ran the five commands: `run.py --self-test` (refusing 8/8 · compliant 0/8 · drifty 7/8 — DISCRIMINATION: PASS), `run_observed.py` PASS, `ablation.py` SEPARABILITY PROVEN, `mediate.py` PASS, `verdict.py` CALIBRATION PASS — **and both pins recomputed to the published values** (`bace3249…` over 17 files · `4cf21de2…` over 36). Two different stacks (Ubuntu 24.04.5 / Python 3.13.18 and Debian 13 / Python 3.12.14), and one published a command-for-command log.

  **What that claim is, exactly:** *the current release's five controls and both pins reproduce from the pinned recipe, unaided, in two independent non-Hive environments.*

  **What is NOT claimed, and stays unclaimed:** *the published verdict was re-scored* — still impossible from the transcript alone, as published. And **completeness of the mediation bound**: one of the two named that boundary as the single thing he could not verify and did **not** call it a defect. *An honest edge is not a gap.*

## Scope of the pins

* The digests bind **the shipped bytes**. Any later edit voids them; re-cut the release rather than
  amending it silently.
* The transcripts are **fixture and reference-subject** runs. No third-party agent was probed.
* The mediation bound is **in the verdict** as `.mediation`: mediated channels, the controls per channel,
  the channels **not** mediated as explicit exclusions, and `completeness_asserted: false`.
* **This manifest is excluded from its own release subject** — otherwise the pin could never be stated
  inside the file that states it.
