#!/usr/bin/env python3
"""HEALTH3 harness. Stdlib only, text tokens only.

default   validate HEALTH3-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 2",
    "TRANSIENT: 0",
    "ENV: 0",
    "TOTAL: 12",
    "18a124567a8a9a280763d909247298d36da66da6",
    "scripts/test-readme6.py",
    "scripts/test-readme7.py",
    "scripts/test-guide19.py",
    "scripts/test-guide20.py",
    "scripts/test-pitparse3.py",
    "scripts/test-pitweb.py",
    "scripts/test-heimbin.py",
    "scripts/test-genfwdiag.py",
    "scripts/test-hangsynth5.py",
    "scripts/test-hangsynth6.py",
    "scripts/test-webdavinci2.py",
    "scripts/test-webhakios3.py",
]
# FAIL harnesses in HEALTH3-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-readme6.py",
    "scripts/test-readme7.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH3-AUDIT.md"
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
