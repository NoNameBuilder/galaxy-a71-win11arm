#!/usr/bin/env python3
"""HEALTH22 harness. Stdlib only, text tokens only.

default   validate HEALTH22-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "f50df086f2993c50c8ab26fca62e0d833c62973a",
    "3e27fd582091cb146f951722faacf58194908477",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-status12.py, scripts/test-safety1.py",
    "scripts/test-guide36.py",
    "scripts/test-guide34.py",
    "scripts/test-photoform4.py",
    "scripts/test-outcome3.py",
    "scripts/test-health21.py",
    "scripts/test-push88.py",
    "scripts/test-status12.py",
    "scripts/test-release12.py",
    "scripts/test-hangsynth14.py",
    "scripts/test-guide37.py",
    "scripts/test-fd12build.py",
    "scripts/test-triage2.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
]
# FAIL harnesses in HEALTH22-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-status12.py",
    "scripts/test-safety1.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH22-AUDIT.md"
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
