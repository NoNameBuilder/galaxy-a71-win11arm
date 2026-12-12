#!/usr/bin/env python3
"""HEALTH59 harness. Stdlib only, text tokens only.

default   validate HEALTH59-AUDIT.md counts/HEAD/harness names.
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
    "d588535fab70649c2aecb8de506a7b6cf8a80d44",
    "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=77 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 42 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=7e0be3d9ba2eb95cd1dd5998d82441c3dded0982 HEAD=7e0be3d9ba2eb95cd1dd5998d82441c3dded0982 COMMIT=7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "scripts/test-health58.py",
    "scripts/test-health57.py",
    "scripts/test-push121.py",
    "scripts/test-push122.py",
    "scripts/test-release31.py",
    "scripts/test-assets36.py",
    "scripts/test-tmpimage25.py",
    "scripts/test-status40.py",
    "scripts/test-devsess3.py",
    "scripts/test-hangsynth35.py",
    "scripts/test-phoneready3.py",
    "scripts/test-guide44.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status41.py",
    "STATUS41-AUDIT.md",
    "RELEASE31-AUDIT.md",
    "HANGSYNTH35-AUDIT.md",
    "acpi/HANGSYNTH35-AUDIT.md",
    "scripts/test-assets37.py",
    "ASSETS37-AUDIT.md",
    "scripts/test-tmpimage26.py",
    "TMPIMAGE26-AUDIT.md",
    "PUSH121-AUDIT.md",
    "PUSH122-AUDIT.md",
    "DEVSESS3-AUDIT.md",
    "GUIDE44-AUDIT.md",
    "PHONE-READY.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH59-AUDIT.md"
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
