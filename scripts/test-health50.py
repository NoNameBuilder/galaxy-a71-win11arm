#!/usr/bin/env python3
"""HEALTH50 harness. Stdlib only, text tokens only.

default   validate HEALTH50-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "379080ff2e25b7c17c1b809ffc3fecaefa3c7af5",
    "2bc972ca1fc2d0df02424020ba29d56ebafee0e0",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD",
    "scripts/test-health49.py",
    "scripts/test-health48.py",
    "scripts/test-push112.py",
    "scripts/test-push113.py",
    "scripts/test-stocksess1.py",
    "scripts/test-devsess2.py",
    "scripts/test-hangsynth29.py",
    "scripts/test-release25.py",
    "scripts/test-assets28.py",
    "scripts/test-tmpimage16.py",
    "scripts/test-status33.py",
    "scripts/test-guide42.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status34.py",
    "STATUS34-AUDIT.md",
    "scripts/test-release26.py",
    "RELEASE26-AUDIT.md",
    "scripts/test-hangsynth30.py",
    "HANGSYNTH30-AUDIT.md",
    "acpi/HANGSYNTH30-AUDIT.md",
    "scripts/test-assets29.py",
    "ASSETS29-AUDIT.md",
    "scripts/test-tmpimage17.py",
    "TMPIMAGE17-AUDIT.md",
    "scripts/test-stocksess2.py",
    "STOCKSESS2-AUDIT.md",
    "STOCKSESS1-AUDIT.md",
    "PUSH113-AUDIT.md",
]
FAIL_HARNESSES = []

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FAIL_HARNESSES:
        if n not in text:
            fails.append(f"missing FAIL harness name: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH50-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in FAIL_HARNESSES:
        print(("ok  " if n in text else "FAIL") + f" fail-harness {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 11")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->11 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
