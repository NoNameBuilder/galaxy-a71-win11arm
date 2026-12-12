#!/usr/bin/env python3
"""HEALTH113 harness. Stdlib only, text tokens only.

default   validate HEALTH113-AUDIT.md counts/HEAD/harness names.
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
    "81a61ef697866bde912abf4cabe3df993bfe2d26",
    "de3948362bd730439c2c831342b6714c22606d04",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 HEAD=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 COMMIT=c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 84 checks",
    "RESULT PASS 152/152",
    "RESULT passes=93 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health112.py",
    "scripts/test-health111.py",
    "scripts/test-push182.py",
    "scripts/test-push183.py",
    "scripts/test-photorec14.py",
    "scripts/test-devsess16.py",
    "scripts/test-hangsynth80.py",
    "scripts/test-release85.py",
    "scripts/test-assets103.py",
    "scripts/test-tmpimage103.py",
    "scripts/test-status89.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH112-AUDIT.md",
    "HEALTH111-AUDIT.md",
    "PUSH182-AUDIT.md",
    "PUSH183-AUDIT.md",
    "PHOTOREC14-AUDIT.md",
    "DEVSESS16-AUDIT.md",
    "HANGSYNTH80-AUDIT.md",
    "acpi/HANGSYNTH80-AUDIT.md",
    "RELEASE85-AUDIT.md",
    "ASSETS103-AUDIT.md",
    "TMPIMAGE103-AUDIT.md",
    "STATUS89-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH113-AUDIT.md"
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
