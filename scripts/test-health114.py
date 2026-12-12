#!/usr/bin/env python3
"""HEALTH114 harness. Stdlib only, text tokens only.

default   validate HEALTH114-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "81a61ef697866bde912abf4cabe3df993bfe2d26",
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=81a61ef697866bde912abf4cabe3df993bfe2d26 HEAD=81a61ef697866bde912abf4cabe3df993bfe2d26 COMMIT=81a61ef697866bde912abf4cabe3df993bfe2d26",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=124 fails=0 scratch_absent=True",
    "RESULT passes=93 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health113.py",
    "scripts/test-health112.py",
    "scripts/test-push183.py",
    "scripts/test-push184.py",
    "scripts/test-phoneready16.py",
    "scripts/test-photorec14.py",
    "scripts/test-hangsynth81.py",
    "scripts/test-release86.py",
    "scripts/test-assets104.py",
    "scripts/test-tmpimage104.py",
    "scripts/test-status90.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH113-AUDIT.md",
    "HEALTH112-AUDIT.md",
    "PUSH183-AUDIT.md",
    "PUSH184-AUDIT.md",
    "PHONEREADY16-AUDIT.md",
    "PHOTOREC14-AUDIT.md",
    "HANGSYNTH81-AUDIT.md",
    "acpi/HANGSYNTH81-AUDIT.md",
    "RELEASE86-AUDIT.md",
    "ASSETS104-AUDIT.md",
    "TMPIMAGE104-AUDIT.md",
    "STATUS90-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH114-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
