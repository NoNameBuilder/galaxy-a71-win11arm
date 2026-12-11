#!/usr/bin/env python3
"""HEALTH10 harness. Stdlib only, text tokens only.

default   validate HEALTH10-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 1",
    "TRANSIENT: 0",
    "ENV: 0",
    "TOTAL: 12",
    "60420237502ef9c4d2612994a6a9f87a0f6368fd",
    "d5e45c14620f6ece996fe91a160fe3c172698473",
    "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec",
    "scripts/test-safety1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide32.py",
    "scripts/test-runbook5.py",
    "scripts/test-guide31.py",
    "scripts/test-feeddecide.py",
    "scripts/test-hangsynth8.py",
    "scripts/test-release4.py",
    "scripts/test-health8.py",
    "scripts/test-health9.py",
    "scripts/test-assets4.py",
    "scripts/test-diskguard.py",
]
# FAIL harnesses in HEALTH10-AUDIT.md; each must be named in audit.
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
    path = Path(arg) if arg else ROOT / "HEALTH10-AUDIT.md"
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
