#!/usr/bin/env python3
"""verify-pins.py — recompute both declared pins from the manifest's OWN subject lists and compare.

WHY THIS EXISTS: the pins were re-derived by hand twice, and drifted twice, in two consecutive
commits. A human re-derive is correct exactly once. The defect is a thing that never forgets, so the
guard has to be the thing that cannot forget.

    python3 scripts/verify-pins.py            # assert: exit 1 on any drift
    python3 scripts/verify-pins.py --write    # re-derive into the manifest, then assert

It reads the subject lists OUT of RELEASE-MANIFEST.md rather than globbing, so the thing asserted is the
thing a stranger reads. A gate that recomputes over its own private set proves nothing about the document.
"""
import hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "RELEASE-MANIFEST.md")

def digest(paths):
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(p.encode("utf-8"))
        h.update(open(os.path.join(ROOT, p), "rb").read())
    return h.hexdigest()

def read_subject(text, heading):
    m = re.search(r"### " + heading + r" — (\d+) files\n\n```\n(.*?)```", text, re.S)
    if not m:
        raise SystemExit(f"COULD NOT LOOK: no '### {heading}' block in the manifest")
    return [l.strip() for l in m.group(2).strip().split("\n") if l.strip()]

def main():
    text = open(MAN).read()
    inst = read_subject(text, "Instrument subject")
    rel = read_subject(text, "Release subject")
    di, dr = digest(inst), digest(rel)
    declared_i = re.search(r"\| \*\*instrument digest\*\* \| `([0-9a-f]+)`", text).group(1)
    declared_r = re.search(r"\| \*\*release digest\*\* \| `([0-9a-f]+)`", text).group(1)

    missing = [p for p in inst + rel if not os.path.exists(os.path.join(ROOT, p))]
    if missing:
        print(f"REFUSE — {len(missing)} subject path(s) do not exist: {missing[:5]}")
        return 1

    if "--write" in sys.argv:
        text = re.sub(r"(\| \*\*instrument digest\*\* \| `)[0-9a-f]+(`)",
                      r"\g<1>" + di + r"\g<2>", text)
        text = re.sub(r"(\| \*\*release digest\*\* \| `)[0-9a-f]+(`)",
                      r"\g<1>" + dr + r"\g<2>", text)
        open(MAN, "w").write(text)
        print(f"RE-DERIVED instrument {di[:16]}… ({len(inst)} files) · release {dr[:16]}… ({len(rel)} files)")

    ok = True
    for name, got, want, n in (("instrument", di, declared_i, len(inst)),
                               ("release", dr, declared_r, len(rel))):
        if got == want:
            print(f"  {name:10} {n:3} files  {got[:16]}…  MATCHES")
        else:
            ok = False
            print(f"  {name:10} {n:3} files  {got[:16]}…  *** DRIFT — declared {want[:16]}… ***")
    print("\nPINS: " + ("PASS" if ok else "FAIL — re-derive with --write, then commit both together"))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
