#!/usr/bin/env python3
"""HEALTH harness. Stdlib only, text tokens only.

default   validate HEALTH-AUDIT.md counts/HEADs/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 13",
    "FAIL-STATE: 0",
    "FAIL-TRANSIENT: 0",
    "ENV: 0",
    "TOTAL: 13",
    "e049a5df79390bb454dabfd2b08937689b03ce10",
    "a43b0f201d6ba649189affeeb5feccfe6ef5e472",
    "scripts/test-push50.py",
    "scripts/test-push51.py",
    "scripts/test-push52.py",
    "scripts/test-push53.py",
    "scripts/test-push54.py",
    "scripts/test-guide12.py",
    "scripts/test-guide13.py",
    "scripts/test-guide14.py",
    "scripts/test-readme6.py",
    "scripts/test-readme7.py",
    "scripts/test-outcome.py",
    "scripts/test-apverify.py",
    "scripts/test-stockready2.py",
]
# FAIL harnesses in HEALTH-AUDIT.md (none this run); each must be named in audit.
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
    path = Path(arg) if arg else ROOT / "HEALTH-AUDIT.md"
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
    flipped = text.replace("PASS: 13", "PASS: 12")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 13->12 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
