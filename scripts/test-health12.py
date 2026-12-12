#!/usr/bin/env python3
"""HEALTH12 harness. Stdlib only, text tokens only.

default   validate HEALTH12-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT: 1",
    "TOTAL: 13",
    "165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec",
    "c8772353a42a45680e0e2192825bd9189b33508e",
    "4d903151c80664a52c03a27ea4cd289f67d14fad",
    "ABSENT-SKIP",
    "scripts/test-health10.py",
    "scripts/test-health11.py",
    "scripts/test-push76.py",
    "scripts/test-push77.py",
    "scripts/test-genfw2.py",
    "scripts/test-hangsynth9.py",
    "scripts/test-release5.py",
    "scripts/test-feedrestore6.py",
    "scripts/test-status4.py",
    "scripts/test-guide32.py",
    "scripts/test-shafix33.py",
    "scripts/test-safety1.py",
    "scripts/test-tmpimage4.py",
]
# FAIL harnesses in HEALTH12-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-push76.py",
    "scripts/test-genfw2.py",
    "scripts/test-feedrestore6.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH12-AUDIT.md"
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
