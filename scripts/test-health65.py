#!/usr/bin/env python3
"""HEALTH65 harness. Stdlib only, text tokens only.

default   validate HEALTH65-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "67ce7cfc66987afd50232f12793205ddcb69a432",
    "ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618",
    "db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe",
    "6fddf1ff67c655cfd2b5851734c6d0db7f347e01",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=67ce7cfc66987afd50232f12793205ddcb69a432",
    "PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618",
    "RESULT passes=83 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "scripts/test-health64.py",
    "scripts/test-health63.py",
    "scripts/test-push133.py",
    "scripts/test-push134.py",
    "scripts/test-status45.py",
    "scripts/test-shafix54.py",
    "scripts/test-statusrc2.py",
    "scripts/test-phoneready4.py",
    "scripts/test-stockready2.py",
    "scripts/test-stocksess4.py",
    "scripts/test-hangsynth40.py",
    "scripts/test-release36.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status47.py",
    "STATUS47-AUDIT.md",
    "scripts/test-release37.py",
    "RELEASE37-AUDIT.md",
    "scripts/test-hangsynth41.py",
    "acpi/HANGSYNTH41-AUDIT.md",
    "scripts/test-assets47.py",
    "ASSETS47-AUDIT.md",
    "scripts/test-tmpimage38.py",
    "TMPIMAGE38-AUDIT.md",
    "scripts/test-pitgate3.py",
    "PITGATE3-AUDIT.md",
    "PUSH134-AUDIT.md",
    "PUSH133-AUDIT.md",
    "SHAFIX54-AUDIT.md",
    "STATUSRC2-AUDIT.md",
    "PHONEREADY4-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "STOCKSESS4-AUDIT.md",
    "STATUS45-AUDIT.md",
    "RELEASE36-AUDIT.md",
    "acpi/HANGSYNTH40-AUDIT.md",
    "HANGSYNTH40-AUDIT.md",
    "HEALTH64-AUDIT.md",
    "HEALTH63-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH65-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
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
