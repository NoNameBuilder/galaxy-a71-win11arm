#!/usr/bin/env python3
"""HEALTH21 harness. Stdlib only, text tokens only.

default   validate HEALTH21-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 1",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "f50df086f2993c50c8ab26fca62e0d833c62973a",
    "ABSENT-SKIP",
    "FAIL harnesses (1): scripts/test-safety1.py",
    "scripts/test-outcome3.py",
    "scripts/test-guide37.py",
    "scripts/test-release10.py",
    "scripts/test-guide36.py",
    "scripts/test-push87.py",
    "scripts/test-health20.py",
    "scripts/test-hangsynth13.py",
    "scripts/test-status11.py",
    "scripts/test-guide22.py",
    "scripts/test-guide23.py",
    "scripts/test-fd12build.py",
    "scripts/test-safety1.py",
]
# FAIL harnesses in HEALTH21-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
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
    path = Path(arg) if arg else ROOT / "HEALTH21-AUDIT.md"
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
    flipped = text.replace("PASS: 11", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
