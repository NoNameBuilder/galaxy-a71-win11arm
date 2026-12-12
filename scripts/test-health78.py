#!/usr/bin/env python3
"""HEALTH78 harness. Stdlib only, text tokens only.

default   validate HEALTH78-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): `scripts/test-release49.py`"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "8ae011a4b8514125334b00d241b5fa0be702be27",
    "1012d9218b5cd65384d8b5bf00e735eff4133cba",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1",
    "PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=1012d9218b5cd65384d8b5bf00e735eff4133cba",
    "RESULT passes=87 fails=0 scratch_absent=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL  token '`APPLICABLE-4096` line 528' present",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health77.py",
    "scripts/test-health76.py",
    "scripts/test-push144.py",
    "scripts/test-push145.py",
    "scripts/test-push146.py",
    "scripts/test-phoneready7.py",
    "scripts/test-stockready6.py",
    "scripts/test-hangsynth50.py",
    "scripts/test-release49.py",
    "scripts/test-assets62.py",
    "scripts/test-tmpimage54.py",
    "scripts/test-status58.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-tmpimage55.py",
    "TMPIMAGE55-AUDIT.md",
    "PUSH146-AUDIT.md",
    "scripts/test-phoneready7.py",
    "PHONEREADY7-AUDIT.md",
    "scripts/test-stockready6.py",
    "STOCKREADY6-AUDIT.md",
    "scripts/test-hangsynth50.py",
    "HANGSYNTH50-AUDIT.md",
    "acpi/HANGSYNTH50-AUDIT.md",
    "scripts/test-release49.py",
    "RELEASE49-AUDIT.md",
    "scripts/test-assets62.py",
    "ASSETS62-AUDIT.md",
    "scripts/test-tmpimage54.py",
    "TMPIMAGE54-AUDIT.md",
    "scripts/test-status58.py",
    "STATUS58-AUDIT.md",
    "scripts/test-push145.py",
    "PUSH145-AUDIT.md",
    "scripts/test-push144.py",
    "PUSH144-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
    "HEALTH77-AUDIT.md",
    "HEALTH76-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH78-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
