#!/usr/bin/env python3
"""HEALTH29 harness. Stdlib only, text tokens only.

default   validate HEALTH29-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 12",
    "05e684c9c88101872cb9221e7a3dfe5c769779d7",
    "240ce0004e26efe61e7883767b38ca3c11e7f55e",
    "5e6dd2632961290f9612cbd513736c1de51dea1e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "scripts/test-health28.py",
    "scripts/test-health27.py",
    "scripts/test-push95.py",
    "scripts/test-status18.py",
    "scripts/test-hangsynth17.py",
    "scripts/test-release14.py",
    "scripts/test-assets10.py",
    "scripts/test-tmpimage7.py",
    "scripts/test-guide38.py",
    "scripts/test-safety1.py",
    "scripts/test-pitgate1.py",
    "scripts/test-diskgrowth1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status19.py",
    "scripts/test-release15.py",
    "scripts/test-hangsynth18.py",
    "scripts/test-webpit1.py",
    "scripts/test-tmpreclaim1.py",
    "scripts/test-push96.py",
]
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
    path = Path(arg) if arg else ROOT / "HEALTH29-AUDIT.md"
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
