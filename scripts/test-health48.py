#!/usr/bin/env python3
"""HEALTH48 harness. Stdlib only, text tokens only.

default   validate HEALTH48-AUDIT.md counts/HEAD/harness names.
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
    "b6042383062a6455b8b85cbc05b0f2b918824f1a",
    "2bc972ca1fc2d0df02424020ba29d56ebafee0e0",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD",
    "STOCK-READY.md:40 GUIDE41 L40 verbatim live",
    "scripts/test-health47.py",
    "scripts/test-health46.py",
    "scripts/test-push111.py",
    "scripts/test-push112.py",
    "scripts/test-hangsynth25.py",
    "scripts/test-release24.py",
    "scripts/test-assets26.py",
    "scripts/test-tmpimage13.py",
    "scripts/test-devsess1.py",
    "scripts/test-guide42.py",
    "scripts/test-stockzip1.py",
    "scripts/test-status31.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status32.py",
    "STATUS32-AUDIT.md",
    "scripts/test-release25.py",
    "RELEASE25-AUDIT.md",
    "scripts/test-hangsynth28.py",
    "HANGSYNTH28-AUDIT.md",
    "acpi/HANGSYNTH28-AUDIT.md",
    "scripts/test-assets27.py",
    "ASSETS27-AUDIT.md",
    "scripts/test-tmpimage14.py",
    "TMPIMAGE14-AUDIT.md",
    "scripts/test-devsess2.py",
    "DEVSESS2-AUDIT.md",
    "PUSH112-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH48-AUDIT.md"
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
