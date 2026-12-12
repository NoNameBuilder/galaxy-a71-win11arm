#!/usr/bin/env python3
"""HEALTH112 harness. Stdlib only, text tokens only.

default   validate HEALTH112-AUDIT.md counts/HEAD/harness names.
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
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "de3948362bd730439c2c831342b6714c22606d04",
    "8f7c5182865b59b64c8642c014e6b6817e86bc23",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 HEAD=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 COMMIT=de3948362bd730439c2c831342b6714c22606d04",
    "PASS remote-eq-HEAD remote=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 HEAD=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 COMMIT=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 50 checks",
    "RESULT PASS 251/251",
    "PASS",
    "scripts/test-health111.py",
    "scripts/test-health110.py",
    "scripts/test-push181.py",
    "scripts/test-push182.py",
    "scripts/test-pitgate14.py",
    "scripts/test-stocksess15.py",
    "scripts/test-hangsynth79.py",
    "scripts/test-release84.py",
    "scripts/test-assets102.py",
    "scripts/test-tmpimage102.py",
    "scripts/test-status88.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH111-AUDIT.md",
    "HEALTH110-AUDIT.md",
    "PUSH181-AUDIT.md",
    "PUSH182-AUDIT.md",
    "PITGATE14-AUDIT.md",
    "STOCKSESS15-AUDIT.md",
    "HANGSYNTH79-AUDIT.md",
    "acpi/HANGSYNTH79-AUDIT.md",
    "RELEASE84-AUDIT.md",
    "ASSETS102-AUDIT.md",
    "TMPIMAGE102-AUDIT.md",
    "STATUS88-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH112-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 13")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->13 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
