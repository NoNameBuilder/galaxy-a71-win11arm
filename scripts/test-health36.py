#!/usr/bin/env python3
"""HEALTH36 harness. Stdlib only, text tokens only.

default   validate HEALTH36-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = (
    "FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, "
    "scripts/test-status22.py, scripts/test-hangsynth20.py"
)
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 4",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "4957a0e296c01e4cf7a63f2428174331b262ce6c",
    "c33cb634b9b46a817c299c46d4bbd1c5ae936d6d",
    "4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "post-GUIDE40",
    "remote-eq-HEAD",
    "scripts/test-health35.py",
    "scripts/test-health34.py",
    "scripts/test-push100.py",
    "scripts/test-guide40.py",
    "scripts/test-guide39.py",
    "scripts/test-safety1.py",
    "scripts/test-webpit3.py",
    "scripts/test-status22.py",
    "scripts/test-release19.py",
    "scripts/test-hangsynth20.py",
    "scripts/test-assets12.py",
    "scripts/test-tmpimage9.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status23.py",
    "STATUS23-AUDIT.md",
    "scripts/test-release20.py",
    "RELEASE20-AUDIT.md",
    "scripts/test-hangsynth21.py",
    "HANGSYNTH21-AUDIT.md",
    "acpi/HANGSYNTH21-AUDIT.md",
    "scripts/test-assets13.py",
    "ASSETS13-AUDIT.md",
    "scripts/test-push101.py",
    "PUSH101-AUDIT.md",
    "scripts/test-shafix47.py",
    "SHAFIX47-AUDIT.md",
    "PUSH100-AUDIT.md",
    "scripts/test-webpit3.py",
    "WEBPIT3-AUDIT.md",
    "GUIDE40-AUDIT.md",
]
FAIL_HARNESSES = [
    "scripts/test-guide39.py",
    "scripts/test-safety1.py",
    "scripts/test-status22.py",
    "scripts/test-hangsynth20.py",
]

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
    path = Path(arg) if arg else ROOT / "HEALTH36-AUDIT.md"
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
