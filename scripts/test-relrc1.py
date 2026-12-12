#!/usr/bin/env python3
"""test-relrc1.py — stdlib harness for RELRC1-AUDIT.md (RELEASE49 re-validation post SHAFIX56).
Tokens `APPLICABLE-4096` line 528 + PRESENT-L1-L5; live RELEASE49:153, TEST-GUIDE:528,
RELEASE50 snapshot-or-absent gates, release49 harness sha. --seed flips APPLICABLE token in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import hashlib, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELRC1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-relrc1"
REL49_SHA = "7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10"
TOKENS = [
 'VERDICT: RELEASE49-CURRENT','RELEASE49-CURRENT','STALE-LIST: none',
 '`APPLICABLE-4096` line 528','PRESENT-L1-L5','READINESS-CHAIN: PRESENT-L1-L5',
 'PASS: 0 BLOCKED: 7','CHANGED: 0','UNCHANGED: 7',
 'RELEASE49-AUDIT.md:153','TEST-GUIDE.md:528','35232 B','319 lines',
 'RESULT PASS','RC=0',
 "FAIL  token '`APPLICABLE-4096` line 528' present",'RESULT FAIL: 1 checks failed',
 '35232-35223 = 9',"len(' line 528') = 9", REL49_SHA,
 'RELEASE50-AUDIT.md','snapshot-or-absent','`RELEASE49-AUDIT.md` PRESENT 35232 B 319 lines',
 'tmp/phase-relrc1/','scripts/test-relrc1.py','scripts/test-release49.py',
]
def live_checks(chk):
    r49 = ROOT / "RELEASE49-AUDIT.md"
    if r49.exists():
        lines = r49.read_text(errors="replace").splitlines(); text = "\n".join(lines)
        chk(len(lines) >= 153 and "`APPLICABLE-4096` line 528" in lines[152], "live RELEASE49:153 `APPLICABLE-4096` line 528 token")
        chk("PASS: 0 BLOCKED: 7" in text and "READINESS-CHAIN: PRESENT-L1-L5" in text, "live RELEASE49 PASS0 BLOCKED7 PRESENT-L1-L5 tokens")
    else: chk(False, "live RELEASE49-AUDIT.md exists")
    tg = ROOT / "TEST-GUIDE.md"
    if tg.exists():
        lines = tg.read_text(errors="replace").splitlines()
        chk(len(lines) >= 528 and "APPLICABLE-4096" in lines[527], "live TEST-GUIDE:528 APPLICABLE-4096 token")
    else: chk(False, "live TEST-GUIDE.md exists")
    r50 = ROOT / "RELEASE50-AUDIT.md"
    if r50.exists():
        text = r50.read_text(errors="replace")
        chk("PASS: 0 BLOCKED: 7" in text and "READINESS-CHAIN: PRESENT-L1-L5" in text and "snapshot-or-absent" in text, "live RELEASE50 gates 0/7 PRESENT-L1-L5 snapshot-or-absent tokens")
        chk("`RELEASE49-AUDIT.md` PRESENT 35232 B 319 lines" in text, "live RELEASE50 quotes RELEASE49 PRESENT 35232 B 319 lines")
    else:
        print("info live RELEASE50-AUDIT.md absent (snapshot-or-absent, printed only)")
    try:
        sha = hashlib.sha256((ROOT / "scripts" / "test-release49.py").read_bytes()).hexdigest()
        chk(sha == REL49_SHA, f"live test-release49.py sha untouched ({sha})")
    except OSError as e: chk(False, f"live test-release49.py sha ({e})")
    try:
        head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=20).stdout.strip()
        print(f"info live HEAD {head} (volatile, printed not asserted)")
    except Exception as e: print(f"info live HEAD unavailable ({e})")
def verify(text):
    fails = []
    def chk(c, m):
        print(f"{'ok  ' if c else 'FAIL'}  {m}")
        if not c: fails.append(m)
    for tok in TOKENS: chk(tok in text, f"token {tok[:70]!r} present")
    live_checks(chk); return fails
def main():
    if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        before = AUDIT.read_bytes(); seeded = text.replace("`APPLICABLE-4096` line 528", "`APPLICABLE-4096` line 529"); flipped = seeded != text
        TMP.mkdir(parents=True, exist_ok=True); seed = TMP / "seed-RELRC1-AUDIT.md"; seed.write_text(seeded)
        print(f"seed: flipped `APPLICABLE-4096` line 528 token in {seed}")
        try:
            fails = verify(seed.read_text()) if flipped else ["seed flip APPLICABLE-4096 line 528 -> line 529 did not apply"]
            if AUDIT.read_bytes() != before: fails.append("production audit changed during seed")
            if fails: print(f"RESULT FAIL (seed expected): {len(fails)} checks failed"); return 1
            print("RESULT PASS (seed UNEXPECTED)"); return 0
        finally: seed.unlink(missing_ok=True)
    fails = verify(text); print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed"); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
