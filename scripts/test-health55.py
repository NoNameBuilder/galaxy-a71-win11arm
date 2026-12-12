#!/usr/bin/env python3
"""HEALTH55 harness. Stdlib only, text tokens only.

default   validate HEALTH55-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT: 1",
    "TOTAL: 13",
    "3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263",
    "6623a28dc3429570888c9027a68548c1d25acddb",
    "d70d53af101727418b31ff8ac7774d4b31f17714",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "scripts/test-health54.py",
    "scripts/test-health53.py",
    "scripts/test-push117.py",
    "scripts/test-push118.py",
    "scripts/test-release29.py",
    "scripts/test-pitgate2.py",
    "scripts/test-phoneready2.py",
    "scripts/test-hangsynth32.py",
    "scripts/test-assets33.py",
    "scripts/test-tmpimage22.py",
    "scripts/test-status37.py",
    "scripts/test-guide43.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status38.py",
    "STATUS38-AUDIT.md",
    "scripts/test-hangsynth33.py",
    "HANGSYNTH33-AUDIT.md",
    "acpi/HANGSYNTH33-AUDIT.md",
    "scripts/test-assets34.py",
    "ASSETS34-AUDIT.md",
    "scripts/test-tmpimage23.py",
    "TMPIMAGE23-AUDIT.md",
    "scripts/test-release30.py",
    "RELEASE30-AUDIT.md",
    "PUSH118-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH55-AUDIT.md"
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
