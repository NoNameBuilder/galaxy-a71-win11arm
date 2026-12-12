#!/usr/bin/env python3
"""HEALTH38 harness. Stdlib only, text tokens only.

default   validate HEALTH38-AUDIT.md counts/HEAD/harness names.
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
    "bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82",
    "47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD",
    "scripts/test-health37.py",
    "scripts/test-health36.py",
    "scripts/test-safety1.py",
    "scripts/test-guide39.py",
    "scripts/test-status22.py",
    "scripts/test-hangsynth20.py",
    "scripts/test-push103.py",
    "scripts/test-guide40.py",
    "scripts/test-status24.py",
    "scripts/test-status25.py",
    "scripts/test-hangsynth21.py",
    "scripts/test-hangsynth22.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status26.py",
    "STATUS26-AUDIT.md",
    "scripts/test-release21.py",
    "RELEASE21-AUDIT.md",
    "scripts/test-hangsynth23.py",
    "HANGSYNTH23-AUDIT.md",
    "acpi/HANGSYNTH23-AUDIT.md",
    "scripts/test-assets16.py",
    "ASSETS16-AUDIT.md",
    "scripts/test-push104.py",
    "PUSH104-AUDIT.md",
    "scripts/test-webstock1.py",
    "WEBSTOCK1-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH38-AUDIT.md"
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
