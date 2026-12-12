#!/usr/bin/env python3
"""HEALTH45 harness. Stdlib only, text tokens only.

default   validate HEALTH45-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth25.py"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "a44c0df1e006649f9793c61c4b75dedd2299fe07",
    "cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "remote-eq-HEAD",
    "STOCK-READY.md:40 GUIDE41 L40 verbatim live",
    "scripts/test-health44.py",
    "scripts/test-health43.py",
    "scripts/test-push108.py",
    "scripts/test-push109.py",
    "scripts/test-stockzip1.py",
    "scripts/test-status29.py",
    "scripts/test-assets22.py",
    "scripts/test-hangsynth25.py",
    "scripts/test-devsess1.py",
    "scripts/test-guide41.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready.py",
    "scripts/test-guide42.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status30.py",
    "STATUS30-AUDIT.md",
    "scripts/test-release23.py",
    "RELEASE23-AUDIT.md",
    "scripts/test-hangsynth26.py",
    "HANGSYNTH26-AUDIT.md",
    "acpi/HANGSYNTH26-AUDIT.md",
    "scripts/test-assets23.py",
    "ASSETS23-AUDIT.md",
    "GUIDE42-AUDIT.md",
    "PUSH109-AUDIT.md",
]
FAIL_HARNESSES = ["scripts/test-hangsynth25.py"]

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
    path = Path(arg) if arg else ROOT / "HEALTH45-AUDIT.md"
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
