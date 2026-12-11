#!/usr/bin/env python3
"""HEALTH18 harness. Stdlib only, text tokens only.

default   validate HEALTH18-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT: 0",
    "TOTAL: 12",
    "61f97bdb203a8fbcf61cbb2268f463f811d12f4b",
    "e0712727e63d37a92d0b02495f60bb5413ca32ac",
    "ABSENT-SKIP",
    "FAIL harnesses (0): (none)",
    "scripts/test-push81.py",
    "scripts/test-release8.py",
    "scripts/test-push79.py",
    "scripts/test-push80.py",
    "scripts/test-guide34.py",
    "scripts/test-guide35.py",
    "scripts/test-hangsynth11.py",
    "scripts/test-release9.py",
    "scripts/test-status9.py",
    "scripts/test-health17.py",
    "scripts/test-fd12spec4.py",
    "scripts/test-r09fd4.py",
]
# FAIL harnesses in HEALTH18-AUDIT.md; each must be named in audit.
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
    path = Path(arg) if arg else ROOT / "HEALTH18-AUDIT.md"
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
