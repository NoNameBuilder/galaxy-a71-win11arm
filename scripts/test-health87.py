#!/usr/bin/env python3
"""HEALTH87 harness. Stdlib only, text tokens only.

default   validate HEALTH87-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "8c766bfb89689084da9d1e55b34c3a530088ac76",
    "88539c51d96bc075d0d8d3593b4fab2a32d5b63c",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=88539c51d96bc075d0d8d3593b4fab2a32d5b63c HEAD=88539c51d96bc075d0d8d3593b4fab2a32d5b63c COMMIT=8c766bfb89689084da9d1e55b34c3a530088ac76",
    "RESULT passes=106 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health86.py",
    "scripts/test-health85.py",
    "scripts/test-push158.py",
    "scripts/test-push159.py",
    "scripts/test-stockready8.py",
    "scripts/test-phoneready9.py",
    "scripts/test-hangsynth58.py",
    "scripts/test-release58.py",
    "scripts/test-assets74.py",
    "scripts/test-tmpimage67.py",
    "scripts/test-status67.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status67.py",
    "STATUS67-AUDIT.md",
    "scripts/test-release58.py",
    "RELEASE58-AUDIT.md",
    "scripts/test-hangsynth58.py",
    "HANGSYNTH58-AUDIT.md",
    "acpi/HANGSYNTH58-AUDIT.md",
    "scripts/test-assets74.py",
    "ASSETS74-AUDIT.md",
    "scripts/test-tmpimage67.py",
    "TMPIMAGE67-AUDIT.md",
    "scripts/test-stockready8.py",
    "STOCKREADY8-AUDIT.md",
    "scripts/test-push159.py",
    "PUSH159-AUDIT.md",
    "scripts/test-push158.py",
    "PUSH158-AUDIT.md",
    "scripts/test-phoneready9.py",
    "PHONEREADY9-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health86.py",
    "HEALTH86-AUDIT.md",
    "scripts/test-health85.py",
    "HEALTH85-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH87-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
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
