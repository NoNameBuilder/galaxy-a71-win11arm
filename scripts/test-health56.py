#!/usr/bin/env python3
"""HEALTH56 harness. Stdlib only, text tokens only.

default   validate HEALTH56-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-phoneready2.py"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "6623a28dc3429570888c9027a68548c1d25acddb",
    "7c05f151f2e9d278df7400ed230eb3ccae8faa78",
    "3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL live PHONE SUPPLY-SOURCE-FOUND count 0 (absent)",
    "FAIL live PHONE CP_A715F count 0 (absent)",
    "FAIL live PHONE token: It is not present locally yet",
    "scripts/test-health55.py",
    "scripts/test-health54.py",
    "scripts/test-push118.py",
    "scripts/test-push119.py",
    "scripts/test-phoneready2.py",
    "scripts/test-guide44.py",
    "scripts/test-hangsynth33.py",
    "scripts/test-release29.py",
    "scripts/test-assets34.py",
    "scripts/test-tmpimage23.py",
    "scripts/test-status38.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status39.py",
    "STATUS39-AUDIT.md",
    "scripts/test-release30.py",
    "RELEASE30-AUDIT.md",
    "scripts/test-hangsynth34.py",
    "HANGSYNTH34-AUDIT.md",
    "acpi/HANGSYNTH34-AUDIT.md",
    "scripts/test-assets35.py",
    "ASSETS35-AUDIT.md",
    "TMPIMAGE23-AUDIT.md",
    "GUIDE44-AUDIT.md",
    "PHONE-READY.md",
    "PUSH119-AUDIT.md",
    "PUSH118-AUDIT.md",
]
FAIL_HARNESSES = ["scripts/test-phoneready2.py"]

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
    path = Path(arg) if arg else ROOT / "HEALTH56-AUDIT.md"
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
    flipped = text.replace("PASS: 10", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
