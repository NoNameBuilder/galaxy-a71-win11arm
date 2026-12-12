#!/usr/bin/env python3
"""HEALTH94 harness. Stdlib only, text tokens only.

default   validate HEALTH94-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "be06d14c86055b5476bb9d2747a003d036633f9b",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "833de04f4028ba68b1c5e0a9177dd7489f63cb5b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 147/147",
    "RESULT PASS: 0 failure(s), 51 checks",
    "RESULT PASS",
    "PASS",
    "scripts/test-health93.py",
    "scripts/test-health92.py",
    "scripts/test-push168.py",
    "scripts/test-push169.py",
    "scripts/test-pitgate10.py",
    "scripts/test-hangrc2.py",
    "scripts/test-hangsynth66.py",
    "scripts/test-hangsynth67.py",
    "scripts/test-release67.py",
    "scripts/test-assets83.py",
    "scripts/test-tmpimage80.py",
    "scripts/test-status75.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS75-AUDIT.md",
    "RELEASE67-AUDIT.md",
    "HANGSYNTH67-AUDIT.md",
    "acpi/HANGSYNTH67-AUDIT.md",
    "ASSETS83-AUDIT.md",
    "TMPIMAGE80-AUDIT.md",
    "PITGATE10-AUDIT.md",
    "PUSH169-AUDIT.md",
    "PUSH168-AUDIT.md",
    "HANGRC2-AUDIT.md",
    "HANGSYNTH66-AUDIT.md",
    "acpi/HANGSYNTH66-AUDIT.md",
    "HEALTH93-AUDIT.md",
    "HEALTH92-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH94-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
