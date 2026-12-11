#!/usr/bin/env python3
"""GUIDE36 harness: GUIDE35 r09rev fold-in present tokens (stdlib only).

Checks 1564672 / 10cd638f-prefix tokens in OUTCOME-AUDIT.md + TEST-GUIDE.md
(plus BISECT-PROTOCOL.md / PHOTO-INTAKE.md rows, GUIDE36-AUDIT.md tokens).
Seed --seed: flips 1564672->1564673 in tmp/phase-guide36/ copies only;
seeded verify must FAIL rc1. Production untouched; seed scratch self-cleans.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
CANON = "R08\u2192R11\u2192R09"
fails = passes = 0


def check(name, ok, detail=""):
    global fails, passes
    if ok:
        passes += 1; print(f"PASS {name} {detail}".rstrip())
    else:
        fails += 1; print(f"FAIL {name} {detail}".rstrip())


def find(text, needle):
    for ln in text.splitlines():
        if needle in ln:
            return ln
    return ""


def verify(outcome, testguide, bisect, photo, audit):
    global fails, passes
    fails = passes = 0
    # OUTCOME: 1564672 token + 10cd638f-prefix/full tokens (O1/O2/O4/O5/O6/O7)
    check("outcome-1564672", "1564672" in outcome)
    check("outcome-o1-delta", "GUIDE35 fold-in / R09FD4" in outcome and IMG_SHA in outcome and FD_SHA in outcome)
    # GUIDE37 R27 bumped live count 26->27; historical GUIDE35 delta text "stays 26" kept verbatim in OUTCOME.
    check("outcome-o1-decision27", "DECISION-ROWS stays 26" in outcome and "DECISION-ROWS: 27" in outcome)
    o2 = find(outcome, "`R09FD4-AUDIT.md` (sibling)")
    check("outcome-o2-present", "PRESENT PASS" in o2 and "1564672 B" in o2 and IMG_SHA in o2 and FD_SHA in o2 and "3145728 B" in o2)
    r26 = find(outcome, "| R26 |")
    check("outcome-r26-present", "present, 1564672 B, sha256 `10cd638f\u202699dd0d`" in r26)
    check("outcome-r26-no-pending", "pending-build" not in r26)
    check("outcome-r26-sequence", "sequence " + CANON in r26)
    check("outcome-r26-diagnostic-kept", "quoted diagnostic order, distinct from flash sequence" in r26)
    check("outcome-r26-oversize", "\u26a0 oversize-flag `out/Mu-a71-boot-r09rev.img` 1564672 B (>1533952 B, fit NOT claimed)" in r26)
    check("outcome-o5-present", "present 1564672 B \u26a0 oversize (>1533952 B, fit NOT claimed); pit gate still required" in outcome)
    o6 = find(outcome, "| `out/Mu-a71-boot-r09rev.img` | 1564672 |")
    check("outcome-o6-row", bool(o6) and IMG_SHA in o6 and "oversize-flag (>1533952 B" in o6)
    check("outcome-o7-present", "+ r09rev present `10cd638f\u2026` R26 (2026-12-12 GUIDE35 fold-in, R09FD4 PASS)" in outcome)
    # TEST-GUIDE: 1564672 + 10cd638f-prefix tokens (T1)
    tg = find(testguide, "Mu-a71-boot-r09rev.img")
    check("testguide-1564672", "1564672" in tg)
    check("testguide-10cd638f-prefix", "10cd638f" in tg)
    check("testguide-full-sha-fd", IMG_SHA in tg and FD_SHA in tg and "(embedded only)" in tg)
    check("testguide-oversize-87", "1564672 B \u26a0 oversize" in tg and "87 desc" in tg and "Heap 2/1" in tg)
    check("testguide-no-pending-row", "pending-build" not in tg)
    check("testguide-sequence", CANON in tg)
    # BISECT B1 + PHOTO P1 present rows
    b = find(bisect, "2-B1c")
    check("bisect-b1-present", "R09FD4 PASS" in b and "1564672 B" in b and IMG_SHA in b and "pending-build" not in b)
    check("bisect-sequence", CANON in b)
    ph = find(photo, "R09-split next-step")
    check("photo-p1-present", "`r09rev` present" in ph and "1564672 B" in ph and "10cd638f\u202699dd0d" in ph and "pending-build" not in ph)
    check("photo-sequence", "(sequence " + CANON + ")" in ph)
    # Audit tokens
    check("audit-1564672", "1564672" in audit)
    check("audit-10cd638f-prefix", "10cd638f" in audit)
    check("audit-img-full-sha", IMG_SHA in audit)
    check("audit-fd-full-sha", FD_SHA in audit)
    check("audit-items", all(t in audit for t in ["O1", "O2", "O4", "O5", "O6", "O7", "B1", "T1", "P1"]))
    check("audit-no-drift-skip", "DRIFT-SKIP" in audit)
    print(f"RESULT passes={passes} fails={fails}")
    return fails


def load():
    def rd(n):
        p = ROOT / n
        return p.read_text() if p.exists() else ""
    return rd("OUTCOME-AUDIT.md"), rd("TEST-GUIDE.md"), rd("BISECT-PROTOCOL.md"), rd("PHOTO-INTAKE.md"), rd("GUIDE36-AUDIT.md")


def main():
    outcome, testguide, bisect, photo, audit = load()
    if "--seed" in sys.argv:
        tmpdir = ROOT / "tmp" / "phase-guide36"
        tmpdir.mkdir(parents=True, exist_ok=True)
        seeds = {}
        for name, text in [("OUTCOME-AUDIT.md", outcome), ("TEST-GUIDE.md", testguide), ("BISECT-PROTOCOL.md", bisect), ("PHOTO-INTAKE.md", photo)]:
            p = tmpdir / f"seed-{name}"
            p.write_text(text.replace("1564672", "1564673"))
            seeds[name] = p.read_text()
        print(f"SEED tmp={tmpdir} flipped 1564672->1564673 in tmp copies only (production untouched)")
        n = verify(seeds["OUTCOME-AUDIT.md"], seeds["TEST-GUIDE.md"], seeds["BISECT-PROTOCOL.md"], seeds["PHOTO-INTAKE.md"], audit)
        for name in seeds:
            try: (tmpdir / f"seed-{name}").unlink()
            except FileNotFoundError: pass
        try: tmpdir.rmdir()
        except OSError: pass
        print(f"SEED-RESULT fails={n} scratch_absent={not tmpdir.exists()}")
        return 1 if n else 0
    if not (ROOT / "GUIDE36-AUDIT.md").exists():
        print("FAIL audit-exists GUIDE36-AUDIT.md missing"); return 1
    return 1 if verify(outcome, testguide, bisect, photo, audit) else 0


if __name__ == "__main__":
    sys.exit(main())
