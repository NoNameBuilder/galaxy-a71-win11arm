#!/usr/bin/env python3
"""HEALTH62 harness. Stdlib only, text tokens only.

default   validate HEALTH62-AUDIT.md counts/HEAD/harness names.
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
    "18c2c157e88fc3a32bead2d06fbc8dc8801627df",
    "ff56483d7290681bc24d6e169fa31a1ce10124b4",
    "66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=29 fails=0 scratch_absent=True",
    "RESULT passes=9 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 46 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 174/174",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=18c2c157e88fc3a32bead2d06fbc8dc8801627df",
    "scripts/test-health61.py",
    "scripts/test-health60.py",
    "scripts/test-push128.py",
    "scripts/test-push129.py",
    "scripts/test-outcome2.py",
    "scripts/test-guide46.py",
    "scripts/test-devsess4.py",
    "scripts/test-hangsynth38.py",
    "scripts/test-release34.py",
    "scripts/test-assets43.py",
    "scripts/test-tmpimage32.py",
    "scripts/test-status44.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status44.py",
    "STATUS44-AUDIT.md",
    "scripts/test-release35.py",
    "RELEASE35-AUDIT.md",
    "scripts/test-hangsynth39.py",
    "HANGSYNTH39-AUDIT.md",
    "acpi/HANGSYNTH39-AUDIT.md",
    "scripts/test-assets43.py",
    "ASSETS43-AUDIT.md",
    "scripts/test-tmpimage32.py",
    "TMPIMAGE32-AUDIT.md",
    "scripts/test-guide46.py",
    "GUIDE46-AUDIT.md",
    "scripts/test-push128.py",
    "PUSH128-AUDIT.md",
    "scripts/test-push129.py",
    "PUSH129-AUDIT.md",
    "scripts/test-outcome2.py",
    "OUTCOME2-AUDIT.md",
    "OUTCOME-AUDIT.md",
    "DEVSESS4-AUDIT.md",
    "RELEASE34-AUDIT.md",
    "acpi/HANGSYNTH38-AUDIT.md",
    "HEALTH61-AUDIT.md",
    "HEALTH60-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH62-AUDIT.md"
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
