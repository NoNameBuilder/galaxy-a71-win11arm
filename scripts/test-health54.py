#!/usr/bin/env python3
"""HEALTH54 harness. Stdlib only, text tokens only.

default   validate HEALTH54-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-push116.py"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "d70d53af101727418b31ff8ac7774d4b31f17714",
    "3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263",
    "77aab12020539101096e68872dcdd302ceebc2d6",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD remote=d70d53af101727418b31ff8ac7774d4b31f17714 HEAD=3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 COMMIT=d70d53af101727418b31ff8ac7774d4b31f17714",
    "scripts/test-health53.py",
    "scripts/test-health52.py",
    "scripts/test-push116.py",
    "scripts/test-push117.py",
    "scripts/test-hangsynth30.py",
    "scripts/test-pitgate2.py",
    "scripts/test-phoneready2.py",
    "scripts/test-stocksess3.py",
    "scripts/test-release28.py",
    "scripts/test-assets32.py",
    "scripts/test-tmpimage21.py",
    "scripts/test-status36.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status37.py",
    "STATUS37-AUDIT.md",
    "scripts/test-release29.py",
    "RELEASE29-AUDIT.md",
    "scripts/test-hangsynth33.py",
    "HANGSYNTH33-AUDIT.md",
    "acpi/HANGSYNTH33-AUDIT.md",
    "scripts/test-assets33.py",
    "ASSETS33-AUDIT.md",
    "scripts/test-tmpimage22.py",
    "TMPIMAGE22-AUDIT.md",
    "PHONEREADY2-AUDIT.md",
    "PUSH117-AUDIT.md",
]
FAIL_HARNESSES = ["scripts/test-push116.py"]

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
    path = Path(arg) if arg else ROOT / "HEALTH54-AUDIT.md"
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
