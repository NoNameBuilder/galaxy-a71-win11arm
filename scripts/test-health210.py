#!/usr/bin/env python3
"""HEALTH210 harness. Stdlib only, text tokens only.

default   validate HEALTH210-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 7",
    "TOTAL: 13",
    "cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502",
    "45a46e7e0153881456d57857bda42b5ddef50dfe",
    "264f7b626ea32d810e3d61b95503499060a5b7e9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (7): scripts/test-push271.py, scripts/test-devsess40.py, scripts/test-hangsynth160.py, scripts/test-release196.py, scripts/test-assets219.py, scripts/test-tmpimage231.py, scripts/test-status176.py",
    "PASS6 FAIL-STATE2 release195,status174 ABSENT4",
    "PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229",
    "PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 HEAD=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 COMMIT=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push271.py absent at turn",
    "ABSENT-SKIP scripts/test-devsess40.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth160.py absent at turn",
    "ABSENT-SKIP scripts/test-release196.py absent at turn",
    "ABSENT-SKIP scripts/test-assets219.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage231.py absent at turn",
    "ABSENT-SKIP scripts/test-status176.py absent at turn",
    "seed: flipped count PASS: 5->3 rejected",
    "ok   seed: flipped count PASS: 5->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS176/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE231/DEVSESS40/PUSH271",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health209.py",
    "scripts/test-health208.py",
    "scripts/test-push270.py",
    "scripts/test-push271.py",
    "scripts/test-shafix89.py",
    "scripts/test-devsess40.py",
    "scripts/test-hangsynth160.py",
    "scripts/test-release196.py",
    "scripts/test-assets219.py",
    "scripts/test-tmpimage231.py",
    "scripts/test-status176.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH209-AUDIT.md",
    "HEALTH208-AUDIT.md",
    "PUSH270-AUDIT.md",
    "PUSH271-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS40-AUDIT.md",
    "HANGSYNTH160-AUDIT.md",
    "RELEASE196-AUDIT.md",
    "ASSETS219-AUDIT.md",
    "TMPIMAGE231-AUDIT.md",
    "STATUS176-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH210-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
