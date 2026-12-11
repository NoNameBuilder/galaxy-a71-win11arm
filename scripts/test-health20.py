#!/usr/bin/env python3
"""HEALTH20 harness. Stdlib only, text tokens only.

default   validate HEALTH20-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 5",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "960ecee87b7b72546361a71f92bdba2f47f404a8",
    "ABSENT-SKIP",
    "FAIL harnesses (6): scripts/test-guide36.py, scripts/test-release10.py, scripts/test-guide35.py, scripts/test-outcome4.py, scripts/test-photoform4.py, scripts/test-specx2.py",
    "scripts/test-guide22.py",
    "scripts/test-guide23.py",
    "scripts/test-guide36.py",
    "scripts/test-release10.py",
    "scripts/test-fd12build.py",
    "scripts/test-push85.py",
    "scripts/test-hangsynth12.py",
    "scripts/test-health19.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-photoform4.py",
    "scripts/test-specx2.py",
]
# FAIL harnesses in HEALTH20-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-guide36.py",
    "scripts/test-release10.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-photoform4.py",
    "scripts/test-specx2.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH20-AUDIT.md"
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
    flipped = text.replace("PASS: 6", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
