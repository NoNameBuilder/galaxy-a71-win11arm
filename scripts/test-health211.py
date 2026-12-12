#!/usr/bin/env python3
"""HEALTH211 harness. Stdlib only, text tokens only.

default   validate HEALTH211-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "046a34b9228f93cce79e75a876f78657bfd7aa2c",
    "cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502",
    "45a46e7e0153881456d57857bda42b5ddef50dfe",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push272.py, scripts/test-hangsynth160.py, scripts/test-tmpimage232.py, scripts/test-status177.py",
    "PASS5/ABSENT7",
    "PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176",
    "PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 101 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push272.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth160.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage232.py absent at turn",
    "ABSENT-SKIP scripts/test-status177.py absent at turn",
    "seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS177/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE232/DEVSESS40/PUSH271",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health210.py",
    "scripts/test-health209.py",
    "scripts/test-push271.py",
    "scripts/test-push272.py",
    "scripts/test-shafix89.py",
    "scripts/test-devsess40.py",
    "scripts/test-hangsynth160.py",
    "scripts/test-release196.py",
    "scripts/test-assets219.py",
    "scripts/test-tmpimage232.py",
    "scripts/test-status177.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH210-AUDIT.md",
    "HEALTH209-AUDIT.md",
    "PUSH271-AUDIT.md",
    "PUSH272-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS40-AUDIT.md",
    "HANGSYNTH160-AUDIT.md",
    "RELEASE196-AUDIT.md",
    "ASSETS219-AUDIT.md",
    "TMPIMAGE232-AUDIT.md",
    "STATUS177-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH211-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
