#!/usr/bin/env python3
"""HEALTH95 harness. Stdlib only, text tokens only.

default   validate HEALTH95-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "be06d14c86055b5476bb9d2747a003d036633f9b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=093a3aec29c966d0f660da13fcca2df228e27078 HEAD=093a3aec29c966d0f660da13fcca2df228e27078 COMMIT=093a3aec29c966d0f660da13fcca2df228e27078",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 164/164",
    "RESULT PASS: 0 failure(s), 64 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "scripts/test-health94.py",
    "scripts/test-health93.py",
    "scripts/test-push169.py",
    "scripts/test-push170.py",
    "scripts/test-outcomerc7.py",
    "scripts/test-devsess12.py",
    "scripts/test-hangsynth68.py",
    "scripts/test-release68.py",
    "scripts/test-assets84.py",
    "scripts/test-tmpimage81.py",
    "scripts/test-status76.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS76-AUDIT.md",
    "RELEASE68-AUDIT.md",
    "HANGSYNTH68-AUDIT.md",
    "acpi/HANGSYNTH68-AUDIT.md",
    "ASSETS84-AUDIT.md",
    "TMPIMAGE81-AUDIT.md",
    "OUTCOMERC7-AUDIT.md",
    "PUSH170-AUDIT.md",
    "PUSH169-AUDIT.md",
    "DEVSESS12-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "HEALTH94-AUDIT.md",
    "HEALTH93-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH95-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
