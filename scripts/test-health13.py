#!/usr/bin/env python3
"""HEALTH13 harness. Stdlib only, text tokens only.

default   validate HEALTH13-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 4",
    "TRANSIENT: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "4d903151c80664a52c03a27ea4cd289f67d14fad",
    "ABSENT-SKIP",
    "scripts/test-shafix34.py",
    "scripts/test-shafix35.py",
    "scripts/test-feedrestore7.py",
    "scripts/test-tmprm4.py",
    "scripts/test-diskguard2.py",
    "scripts/test-release6.py",
    "scripts/test-status5.py",
    "scripts/test-health10.py",
    "scripts/test-health11.py",
    "scripts/test-push76.py",
    "scripts/test-push78.py",
    "scripts/test-safety1.py",
    "scripts/test-push74.py",
]
# FAIL harnesses in HEALTH13-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-feedrestore7.py",
    "scripts/test-release6.py",
    "scripts/test-push76.py",
    "scripts/test-push78.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH13-AUDIT.md"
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
    flipped = text.replace("PASS: 7", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
