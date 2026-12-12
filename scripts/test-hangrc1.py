#!/usr/bin/env python3
"""test-hangrc1.py — stdlib harness for HANGRC1-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangrc1.py [--seed]"""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"HANGRC1-AUDIT.md"; V60 = ROOT/"acpi/HANGSYNTH60-AUDIT.md"; V61 = ROOT/"acpi/HANGSYNTH61-AUDIT.md"
TMP = ROOT/"tmp/phase-hangrc1"
TOKENS=["HANGSYNTH60-CURRENT","OUTCOME-CURRENT","PASS-L5","READINESS-CHAIN: PASS-L5","1db44097609afe6109cc32107ea1bf1286632d1846a171850461b0a666b07219","34573-34482 = 91 B","RESULT PASS"]
def check(text,label):
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  {m}")
        if not c: fails.append(m)
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    req("STALE: none" in text,f"{label}: STALE none")
    return fails
def live():
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  live: {m}")
        if not c: fails.append(m)
    try:
        lines=V60.read_text(errors="replace").splitlines()
        req(len(lines)>=279 and "OUTCOME-CURRENT" in lines[278],f"HANGSYNTH60:279 OUTCOME-CURRENT ({lines[278][:80] if len(lines)>=279 else 'missing'})")
        req(any("READINESS-CHAIN: PASS-L5" in l for l in lines),"HANGSYNTH60 READINESS-CHAIN PASS-L5")
    except OSError as e: req(False,f"HANGSYNTH60 read ({e})")
    if V61.is_file():
        try:
            t=V61.read_text(errors="replace")
            req("READINESS-CHAIN: PASS-L5" in t and "acpi/HANGSYNTH60-AUDIT.md" in t,"HANGSYNTH61 snapshot PASS-L5 base v60")
            print(f"snapshot: HANGSYNTH61 PRESENT {V61.stat().st_size} B tmp61={os.path.lexists(ROOT/'tmp/phase-hangsynth61')}")
        except OSError as e: req(False,f"HANGSYNTH61 read ({e})")
    else:
        print("snapshot-only: HANGSYNTH61 absent at live check (snapshot-or-absent, not asserted)")
    return fails
def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith("--") else AUDIT
    text = path.read_text(errors="replace")
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGRC1-AUDIT.md"; seeded=text.replace("OUTCOME-CURRENT","OUTCOME-STALE!")
        seed.write_text(seeded); print(f"seed: flipped OUTCOME-CURRENT->OUTCOME-STALE! in {seed}")
        fails=check(seeded,"seed")
        try: seed.unlink()
        except OSError: pass
        try: TMP.rmdir()
        except OSError: pass
        if fails: print(f"RESULT FAIL (seed expected): {len(fails)}"); return 1
        print("RESULT PASS (seed UNEXPECTED)"); return 0
    fails=check(text,"audit")+live()
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)}"); return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
