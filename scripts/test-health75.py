#!/usr/bin/env python3
"""HEALTH75 harness. Stdlib only, text tokens only.

default   validate HEALTH75-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-status54.py"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "8544b4bd45734b124bad122a0ddce7279c72b3f9",
    "a1ac6c99b64872cabd0f8de4dc9bfa31a1553161",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'",
    "RESULT FAIL (1 fails)",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=8544b4bd45734b124bad122a0ddce7279c72b3f9",
    "RESULT PASS 135/135",
    "RESULT passes=84 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS",
    "scripts/test-health74.py",
    "scripts/test-health73.py",
    "scripts/test-push141.py",
    "scripts/test-push142.py",
    "scripts/test-stockready5.py",
    "scripts/test-hangsynth47.py",
    "scripts/test-release45.py",
    "scripts/test-assets56.py",
    "scripts/test-tmpimage49.py",
    "scripts/test-status54.py",
    "scripts/test-safety1.py",
    "scripts/test-phoneready6.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS54-AUDIT.md",
    "scripts/test-release46.py",
    "RELEASE46-AUDIT.md",
    "scripts/test-release45.py",
    "RELEASE45-AUDIT.md",
    "scripts/test-hangsynth47.py",
    "HANGSYNTH47-AUDIT.md",
    "acpi/HANGSYNTH47-AUDIT.md",
    "scripts/test-assets57.py",
    "ASSETS57-AUDIT.md",
    "scripts/test-assets56.py",
    "ASSETS56-AUDIT.md",
    "scripts/test-tmpimage49.py",
    "TMPIMAGE49-AUDIT.md",
    "scripts/test-stockready5.py",
    "STOCKREADY5-AUDIT.md",
    "PHONEREADY6-AUDIT.md",
    "PUSH142-AUDIT.md",
    "PUSH141-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH74-AUDIT.md",
    "HEALTH73-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH75-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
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
