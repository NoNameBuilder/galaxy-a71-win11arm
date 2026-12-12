#!/usr/bin/env python3
"""HEALTH219 harness. Stdlib only, text tokens only.

default   validate HEALTH219-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "b87a07d649c86db12d5c660d68a6fdccafe02101",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-hangsynth163.py",
    "FAIL-STATE harnesses (1): scripts/test-hangsynth163.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push276.py, scripts/test-push277.py, scripts/test-stocksess42.py, scripts/test-release202.py, scripts/test-tmpimage239.py",
    "PASS8/ABSENT4",
    "PASS6/ABSENT5",
    "PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180",
    "PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "RESULT FAIL: 2 checks failed",
    "FAIL MISSING token: 7726 B",
    "FAIL MISSING token: 11583 B",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push276.py absent at turn",
    "ABSENT-SKIP scripts/test-push277.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess42.py absent at turn",
    "ABSENT-SKIP scripts/test-release202.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage239.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS180/RELEASE202/HANGSYNTH163/ASSETS227/TMPIMAGE239/STOCKSESS42/PUSH276",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health218.py",
    "scripts/test-health217.py",
    "scripts/test-push276.py",
    "scripts/test-push277.py",
    "scripts/test-shafix89.py",
    "scripts/test-stocksess42.py",
    "scripts/test-hangsynth163.py",
    "scripts/test-release202.py",
    "scripts/test-assets227.py",
    "scripts/test-tmpimage239.py",
    "scripts/test-status180.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH218-AUDIT.md",
    "HEALTH217-AUDIT.md",
    "PUSH276-AUDIT.md",
    "PUSH277-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS42-AUDIT.md",
    "HANGSYNTH163-AUDIT.md",
    "RELEASE202-AUDIT.md",
    "ASSETS227-AUDIT.md",
    "TMPIMAGE239-AUDIT.md",
    "STATUS180-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH219-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
