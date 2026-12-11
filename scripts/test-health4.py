#!/usr/bin/env python3
"""HEALTH4 harness. Stdlib only, text tokens only.

default   validate HEALTH4-AUDIT.md counts/HEAD/harness names.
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
    "f01afbd31759e542d3233267e3cdce2837a1d552",
    "scripts/test-readme8.py",
    "scripts/test-outcome3.py",
    "scripts/test-outcome4.py",
    "scripts/test-guide20.py",
    "scripts/test-guide22.py",
    "scripts/test-photoform4.py",
    "scripts/test-winpechk.py",
    "scripts/test-verify2.py",
    "scripts/test-heimbin.py",
    "scripts/test-feedweb.py",
    "scripts/test-webqaz2.py",
    "scripts/test-assets3.py",
]
# FAIL harnesses in HEALTH4-AUDIT.md; each must be named in audit.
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
    path = Path(arg) if arg else ROOT / "HEALTH4-AUDIT.md"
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
