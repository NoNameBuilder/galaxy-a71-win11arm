#!/usr/bin/env python3
"""HEALTH61 harness. Stdlib only, text tokens only.

default   validate HEALTH61-AUDIT.md counts/HEAD/harness names.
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
    "66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd",
    "18c2c157e88fc3a32bead2d06fbc8dc8801627df",
    "57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9",
    "b8e4ece84c0993c56f4427569741788a10cbe5e0",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=27 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 46 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 157/157",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd",
    "scripts/test-health60.py",
    "scripts/test-health59.py",
    "scripts/test-push127.py",
    "scripts/test-push128.py",
    "scripts/test-status41.py",
    "scripts/test-bisect3.py",
    "scripts/test-devsess4.py",
    "scripts/test-hangsynth37.py",
    "scripts/test-release33.py",
    "scripts/test-assets42.py",
    "scripts/test-tmpimage31.py",
    "scripts/test-status43.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status44.py",
    "STATUS44-AUDIT.md",
    "scripts/test-release34.py",
    "RELEASE34-AUDIT.md",
    "scripts/test-hangsynth38.py",
    "HANGSYNTH38-AUDIT.md",
    "acpi/HANGSYNTH38-AUDIT.md",
    "scripts/test-assets43.py",
    "ASSETS43-AUDIT.md",
    "scripts/test-tmpimage32.py",
    "TMPIMAGE32-AUDIT.md",
    "scripts/test-outcome2.py",
    "OUTCOME2-AUDIT.md",
    "PUSH128-AUDIT.md",
    "PUSH127-AUDIT.md",
    "STATUS41-AUDIT.md",
    "BISECT3-AUDIT.md",
    "DEVSESS4-AUDIT.md",
    "RELEASE33-AUDIT.md",
    "ASSETS42-AUDIT.md",
    "TMPIMAGE31-AUDIT.md",
    "STATUS43-AUDIT.md",
    "HANGSYNTH37-AUDIT.md",
    "acpi/HANGSYNTH37-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH61-AUDIT.md"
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
