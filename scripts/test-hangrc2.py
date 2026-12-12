#!/usr/bin/env python3
"""test-hangrc2.py — stdlib harness for HANGRC2-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangrc2.py [--seed]"""
import hashlib, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"HANGRC2-AUDIT.md"; V64 = ROOT/"acpi/HANGSYNTH64-AUDIT.md"; V65 = ROOT/"acpi/HANGSYNTH65-AUDIT.md"
TMP = ROOT/"tmp/phase-hangrc2"
SHA64 = "066747849627d2a094cd408cf6bf6bfe0020e0c00448aab81c4da598a9032984"
SHAH64 = "7ca40d23535c3de98195604bddb658de4945011e0a4988a2b5811399d7f1170b"
D64TOK = "DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED"
TOKENS=["HANGSYNTH64-CURRENT","D64-01",D64TOK,"PASS-L5","READINESS-CHAIN: PASS-L5",SHA64,SHAH64,"RESULT PASS"]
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
        lines=V64.read_text(errors="replace").splitlines()
        req(len(lines)>=114 and "D64-01" in lines[113] and D64TOK in lines[113],f"HANGSYNTH64:114 D64-01 verdict ({lines[113][:80] if len(lines)>=114 else 'missing'})")
        req(len(lines)>=50 and lines[49].strip()=="READINESS-CHAIN: PASS-L5","HANGSYNTH64:50 READINESS-CHAIN PASS-L5")
        req(hashlib.sha256(V64.read_bytes()).hexdigest()==SHA64,"HANGSYNTH64 sha256 unchanged")
        req(hashlib.sha256((ROOT/"scripts/test-hangsynth64.py").read_bytes()).hexdigest()==SHAH64,"test-hangsynth64.py sha256 unchanged")
    except OSError as e: req(False,f"HANGSYNTH64 read ({e})")
    if V65.is_file():
        try:
            t=V65.read_text(errors="replace"); lines=t.splitlines()
            req(any(l.strip()=="READINESS-CHAIN: PASS-L5" for l in lines) and "acpi/HANGSYNTH64-AUDIT.md" in t and "40369 B, 441 lines" in t and D64TOK in t,"HANGSYNTH65 snapshot PASS-L5 base v64 D64-01")
            print(f"snapshot: HANGSYNTH65 PRESENT {V65.stat().st_size} B tmp65={os.path.lexists(ROOT/'tmp/phase-hangsynth65')}")
        except OSError as e: req(False,f"HANGSYNTH65 read ({e})")
    else:
        print("snapshot-only: HANGSYNTH65 absent at live check (snapshot-or-absent, not asserted)")
    return fails
def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith("--") else AUDIT
    text = path.read_text(errors="replace")
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGRC2-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9")
        seed.write_text(seeded); print(f"seed: flipped PASS-L5->PASS-L9 in {seed}")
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
