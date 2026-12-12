#!/usr/bin/env python3
"""HEALTH41 harness. Stdlib only, text tokens only.

default   validate HEALTH41-AUDIT.md counts/HEAD/harness names.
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
    "cfaed56c3095fb202d6ed5aeda1cf3788b495ca4",
    "9fec3005707ef52f2b2e74ff91ef5d7262f15b67",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD",
    "scripts/test-health40.py",
    "scripts/test-health39.py",
    "scripts/test-push105.py",
    "scripts/test-guide41.py",
    "scripts/test-webstock1.py",
    "scripts/test-status27.py",
    "scripts/test-assets18.py",
    "scripts/test-tmpimage10.py",
    "scripts/test-release21.py",
    "scripts/test-hangsynth23.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide40.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status28.py",
    "STATUS28-AUDIT.md",
    "scripts/test-release22.py",
    "RELEASE22-AUDIT.md",
    "scripts/test-hangsynth24.py",
    "HANGSYNTH24-AUDIT.md",
    "acpi/HANGSYNTH24-AUDIT.md",
    "scripts/test-assets19.py",
    "ASSETS19-AUDIT.md",
    "scripts/test-push106.py",
    "PUSH106-AUDIT.md",
    "scripts/test-tmpimage11.py",
    "TMPIMAGE11-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH41-AUDIT.md"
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
