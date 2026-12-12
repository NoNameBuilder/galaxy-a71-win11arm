#!/usr/bin/env python3
"""HEALTH53 harness. Stdlib only, text tokens only.

default   validate HEALTH53-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-push115.py"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "77aab12020539101096e68872dcdd302ceebc2d6",
    "d70d53af101727418b31ff8ac7774d4b31f17714",
    "89853522153b77d73100e099cfa066f9b43da329",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD remote=77aab12020539101096e68872dcdd302ceebc2d6 HEAD=d70d53af101727418b31ff8ac7774d4b31f17714 COMMIT=77aab12020539101096e68872dcdd302ceebc2d6",
    "scripts/test-health52.py",
    "scripts/test-health51.py",
    "scripts/test-push115.py",
    "scripts/test-push116.py",
    "scripts/test-safety1.py",
    "scripts/test-hangsynth30.py",
    "scripts/test-guide43.py",
    "scripts/test-webstock2.py",
    "scripts/test-stocksess3.py",
    "scripts/test-hangsynth31.py",
    "scripts/test-release27.py",
    "scripts/test-assets31.py",
    "scripts/test-tmpimage19.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status36.py",
    "STATUS36-AUDIT.md",
    "scripts/test-release28.py",
    "RELEASE28-AUDIT.md",
    "scripts/test-hangsynth32.py",
    "HANGSYNTH32-AUDIT.md",
    "acpi/HANGSYNTH32-AUDIT.md",
    "scripts/test-assets32.py",
    "ASSETS32-AUDIT.md",
    "scripts/test-tmpimage20.py",
    "TMPIMAGE20-AUDIT.md",
    "PUSH116-AUDIT.md",
    "SHAFIX50-AUDIT.md",
    "scripts/test-guide42.py",
    "STOCK-READY.md",
]
FAIL_HARNESSES = ["scripts/test-push115.py"]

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
    path = Path(arg) if arg else ROOT / "HEALTH53-AUDIT.md"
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
    flipped = text.replace("PASS: 11", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
