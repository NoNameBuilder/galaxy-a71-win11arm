#!/usr/bin/env python3
"""GUIDE37 harness: FD12BUILD PASS tokens folded into living docs (stdlib only).

Checks 5b82dc20-prefix in TEST-GUIDE.md, 853c87ce-prefix in BISECT-or-TESTGUIDE
(as placed: TEST-GUIDE FD column), R27 token in OUTCOME-AUDIT.md, plus
BISECT 3-FD12 row and GUIDE37-AUDIT.md tokens.
Seed --seed: flips 5b82dc20->5b82dc21 in tmp/phase-guide37/ copies only;
seeded verify must FAIL rc1. Production untouched; seed scratch self-cleans.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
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


def verify(outcome, testguide, bisect, audit):
    global fails, passes
    fails = passes = 0
    # TEST-GUIDE asset row (r09rev form)
    tg = find(testguide, "Mu-a71-boot12-fd12.img")
    check("testguide-5b82dc20-prefix", "5b82dc20" in tg)
    check("testguide-full-sha-fd", IMG_SHA in tg and FD_SHA in tg and "(embedded only)" in tg)
    check("testguide-size-oversize", "1564672 B \u26a0 oversize" in tg and "1533952" in tg)
    check("testguide-89-heap", "89 desc" in tg and "DXE Heap 0x9A917000+0x012E9000" in tg and "embedded byte-equal" in tg)
    check("testguide-pit-gate", "pit-parse BOOT size \u2265 img required" in tg)
    # 853c87ce-prefix in BISECT-or-TESTGUIDE as placed
    check("fd-853c87ce-prefix", "853c87ce" in bisect or "853c87ce" in testguide)
    check("fd-853c87ce-in-testguide", "853c87ce" in tg)
    # BISECT artifact row (2-B1c form)
    b = find(bisect, "3-FD12")
    check("bisect-3fd12-row", "Mu-a71-boot12-fd12.img" in b and "1564672 B" in b and IMG_SHA in b)
    check("bisect-fd12build-pass", "FD12BUILD PASS" in b and "89 desc" in b and "embedded byte-equal" in b)
    check("bisect-stage3-late", "Stage 3 late flash candidate" in b and "not immediate next flash" in b)
    check("bisect-pit-gate", "pit-parse BOOT size \u2265 img size required" in b)
    # OUTCOME R27 row (R22/R25/R26 form)
    r27 = find(outcome, "| R27 |")
    check("outcome-r27-present", bool(r27) and "Mu-a71-boot12-fd12.img" in r27)
    check("outcome-r27-sha", "5b82dc20\u2026ae5db15" in r27 and "1564672 B" in r27)
    check("outcome-r27-device-gated", "device-gated" in r27 and "Stage 3 late flash candidate" in r27)
    check("outcome-r27-words-only", "branches words-only" in r27 and "NO-FLASH" in r27)
    check("outcome-r27-oversize-pit", "\u26a0 oversize-flag `out/Mu-a71-boot12-fd12.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be \u2264 BOOT size else STOP (pit-parse)" in r27)
    m = re.search(r"DECISION-ROWS: (\d+)", outcome)
    check("outcome-decision27", m is not None and m.group(1) == "27" and len(re.findall(r"\| R\d\d \|", outcome)) == 27)
    check("outcome-r27-single", len(re.findall(r"\| R27 \|", outcome)) == 1)
    # Audit tokens
    check("audit-5b82dc20-prefix", "5b82dc20" in audit)
    check("audit-853c87ce-prefix", "853c87ce" in audit)
    check("audit-img-full-sha", IMG_SHA in audit)
    check("audit-fd-full-sha", FD_SHA in audit)
    check("audit-r27-3fd12", "R27" in audit and "3-FD12" in audit)
    check("audit-anchor-drfit", "ANCHOR" in audit and "DRIFT-SKIP" in audit)
    print(f"RESULT passes={passes} fails={fails}")
    return fails


def load():
    def rd(n):
        p = ROOT / n
        return p.read_text() if p.exists() else ""
    return rd("OUTCOME-AUDIT.md"), rd("TEST-GUIDE.md"), rd("BISECT-PROTOCOL.md"), rd("GUIDE37-AUDIT.md")


def main():
    outcome, testguide, bisect, audit = load()
    if "--seed" in sys.argv:
        tmpdir = ROOT / "tmp" / "phase-guide37"
        tmpdir.mkdir(parents=True, exist_ok=True)
        seeds = {}
        for name, text in [("OUTCOME-AUDIT.md", outcome), ("TEST-GUIDE.md", testguide), ("BISECT-PROTOCOL.md", bisect)]:
            p = tmpdir / f"seed-{name}"
            p.write_text(text.replace("5b82dc20", "5b82dc21"))
            seeds[name] = p.read_text()
        print(f"SEED tmp={tmpdir} flipped 5b82dc20->5b82dc21 in tmp copies only (production untouched)")
        n = verify(seeds["OUTCOME-AUDIT.md"], seeds["TEST-GUIDE.md"], seeds["BISECT-PROTOCOL.md"], audit)
        for name in seeds:
            try: (tmpdir / f"seed-{name}").unlink()
            except FileNotFoundError: pass
        try: tmpdir.rmdir()
        except OSError: pass
        print(f"SEED-RESULT fails={n} scratch_absent={not tmpdir.exists()}")
        return 1 if n else 0
    if not (ROOT / "GUIDE37-AUDIT.md").exists():
        print("FAIL audit-exists GUIDE37-AUDIT.md missing"); return 1
    return 1 if verify(outcome, testguide, bisect, audit) else 0


if __name__ == "__main__":
    sys.exit(main())
