#!/usr/bin/env python3
"""HEALTH35 harness. Stdlib only, text tokens only.

default   validate HEALTH35-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9",
    "4957a0e296c01e4cf7a63f2428174331b262ce6c",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-push99.py",
    "post-SHAFIX46",
    "safety1 PASS confirmed",
    "remote-eq-HEAD",
    "scripts/test-health34.py",
    "scripts/test-health33.py",
    "scripts/test-push99.py",
    "scripts/test-push100.py",
    "scripts/test-safety1.py",
    "scripts/test-status21.py",
    "scripts/test-release18.py",
    "scripts/test-assets11.py",
    "scripts/test-guide39.py",
    "scripts/test-webpit2.py",
    "scripts/test-hangsynth19.py",
    "scripts/test-shafix46.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status22.py",
    "scripts/test-release19.py",
    "scripts/test-hangsynth20.py",
    "scripts/test-webpit3.py",
    "scripts/test-assets12.py",
    "STATUS22-AUDIT.md",
    "RELEASE19-AUDIT.md",
    "HANGSYNTH20-AUDIT.md",
    "acpi/HANGSYNTH20-AUDIT.md",
    "WEBPIT3-AUDIT.md",
    "ASSETS12-AUDIT.md",
    "PUSH99-AUDIT.md",
    "PUSH100-AUDIT.md",
    "SHAFIX46-AUDIT.md",
]
FAIL_HARNESSES = ["scripts/test-push99.py"]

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
    path = Path(arg) if arg else ROOT / "HEALTH35-AUDIT.md"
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
