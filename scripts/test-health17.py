#!/usr/bin/env python3
"""HEALTH17 harness. Stdlib only, text tokens only.

default   validate HEALTH17-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 2",
    "TRANSIENT: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "8cd976b6dcdb02047c42cb3d1fbf5422646d4262",
    "61f97bdb203a8fbcf61cbb2268f463f811d12f4b",
    "ABSENT-SKIP",
    "scripts/test-health15.py",
    "scripts/test-health16.py",
    "scripts/test-push81.py",
    "scripts/test-push82.py",
    "scripts/test-guide33.py",
    "scripts/test-tmpimage5.py",
    "scripts/test-fd12spec4.py",
    "scripts/test-assets6.py",
    "scripts/test-release8.py",
    "scripts/test-status7.py",
    "scripts/test-shafix34.py",
    "scripts/test-shafix35.py",
    "scripts/test-safety1.py",
]
# FAIL harnesses in HEALTH17-AUDIT.md; each must be named in audit.
FAIL_HARNESSES = [
    "scripts/test-push81.py",
    "scripts/test-release8.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH17-AUDIT.md"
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
