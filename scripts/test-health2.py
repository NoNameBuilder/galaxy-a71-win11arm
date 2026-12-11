#!/usr/bin/env python3
"""HEALTH2 harness. Stdlib only, text tokens only.

default   validate HEALTH2-AUDIT.md counts/HEADs/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 3",
    "TRANSIENT: 0",
    "ENV: 0",
    "TOTAL: 12",
    "cdf131e57fe0677df196d11bda4c353bb37bf728",
    "b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89",
    "scripts/test-readme6.py",
    "scripts/test-readme7.py",
    "scripts/test-readme8.py",
    "scripts/test-outcome.py",
    "scripts/test-outcome3.py",
    "scripts/test-guide16.py",
    "scripts/test-guide17.py",
    "scripts/test-stockready2.py",
    "scripts/test-stockready3.py",
    "scripts/test-apentries.py",
    "scripts/test-push57.py",
    "scripts/test-push58.py",
]
# FAIL harnesses in HEALTH2-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-readme6.py",
    "scripts/test-push57.py",
    "scripts/test-push58.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH2-AUDIT.md"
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
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
