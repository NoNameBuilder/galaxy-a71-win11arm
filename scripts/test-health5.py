#!/usr/bin/env python3
"""HEALTH5 harness. Stdlib only, text tokens only.

default   validate HEALTH5-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "TRANSIENT: 0",
    "ENV: 0",
    "TOTAL: 12",
    "78a3132d3d6293d75abafd00be13c21b53386f35",
    "fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd",
    "scripts/test-readme6.py",
    "scripts/test-readme7.py",
    "scripts/test-scmdiag.py",
    "scripts/test-fd12spec2.py",
    "scripts/test-specx2.py",
    "scripts/test-runbook5.py",
    "scripts/test-hangsynth6.py",
    "scripts/test-web730.py",
    "scripts/test-lz4web.py",
    "scripts/test-stockready4.py",
    "scripts/test-guide16.py",
    "scripts/test-guide19.py",
]
# FAIL harnesses in HEALTH5-AUDIT.md; each must be named in audit.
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
    path = Path(arg) if arg else ROOT / "HEALTH5-AUDIT.md"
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
