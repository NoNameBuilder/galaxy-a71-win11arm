#!/usr/bin/env python3
"""HEALTH60 harness. Stdlib only, text tokens only.

default   validate HEALTH60-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-status41.py"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 1",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9",
    "b8e4ece84c0993c56f4427569741788a10cbe5e0",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=77 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 42 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 160/160",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "FAIL remote-eq-HEAD remote=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 HEAD=b8e4ece84c0993c56f4427569741788a10cbe5e0 COMMIT=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9",
    "FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'",
    "scripts/test-health59.py",
    "scripts/test-health58.py",
    "scripts/test-push122.py",
    "scripts/test-push123.py",
    "scripts/test-devsess3.py",
    "scripts/test-hangsynth36.py",
    "scripts/test-release32.py",
    "scripts/test-assets37.py",
    "scripts/test-tmpimage26.py",
    "scripts/test-status41.py",
    "scripts/test-phoneready3.py",
    "scripts/test-guide45.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS41-AUDIT.md",
    "HANGSYNTH36-AUDIT.md",
    "acpi/HANGSYNTH36-AUDIT.md",
    "RELEASE32-AUDIT.md",
    "scripts/test-assets38.py",
    "ASSETS38-AUDIT.md",
    "scripts/test-tmpimage27.py",
    "TMPIMAGE27-AUDIT.md",
    "GUIDE45-AUDIT.md",
    "PUSH123-AUDIT.md",
    "PUSH122-AUDIT.md",
    "ASSETS37-AUDIT.md",
    "TMPIMAGE26-AUDIT.md",
    "DEVSESS3-AUDIT.md",
    "PHONEREADY3-AUDIT.md",
    "GUIDE44-AUDIT.md",
    "PHONE-READY.md",
    "HEALTH59-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH60-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
