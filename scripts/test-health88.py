#!/usr/bin/env python3
"""HEALTH88 harness. Stdlib only, text tokens only.

default   validate HEALTH88-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=cfdbd53255a7923924e467483b7e52ccb9d1950f HEAD=cfdbd53255a7923924e467483b7e52ccb9d1950f COMMIT=cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "RESULT PASS: 0 failure(s), 56 checks",
    "RESULT PASS: 0 failure(s), 51 checks",
    "RESULT PASS 195/195",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health87.py",
    "scripts/test-health86.py",
    "scripts/test-push160.py",
    "scripts/test-push161.py",
    "scripts/test-devsess10.py",
    "scripts/test-pitgate8.py",
    "scripts/test-hangsynth60.py",
    "scripts/test-release60.py",
    "scripts/test-assets75.py",
    "scripts/test-tmpimage69.py",
    "scripts/test-status68.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status68.py",
    "STATUS68-AUDIT.md",
    "scripts/test-release60.py",
    "RELEASE60-AUDIT.md",
    "scripts/test-hangsynth60.py",
    "HANGSYNTH60-AUDIT.md",
    "acpi/HANGSYNTH60-AUDIT.md",
    "scripts/test-assets75.py",
    "ASSETS75-AUDIT.md",
    "scripts/test-tmpimage69.py",
    "TMPIMAGE69-AUDIT.md",
    "scripts/test-devsess10.py",
    "DEVSESS10-AUDIT.md",
    "scripts/test-push161.py",
    "PUSH161-AUDIT.md",
    "scripts/test-push160.py",
    "PUSH160-AUDIT.md",
    "scripts/test-pitgate8.py",
    "PITGATE8-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health87.py",
    "HEALTH87-AUDIT.md",
    "scripts/test-health86.py",
    "HEALTH86-AUDIT.md",
    "scripts/test-stockready2.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH88-AUDIT.md"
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
