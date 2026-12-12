#!/usr/bin/env python3
"""HEALTH83 harness. Stdlib only, text tokens only.

default   validate HEALTH83-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): `scripts/test-status63.py`"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "c0e2c639188cbcc371b5e4228f37469c50739356",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=c0e2c639188cbcc371b5e4228f37469c50739356 HEAD=c0e2c639188cbcc371b5e4228f37469c50739356 COMMIT=c0e2c639188cbcc371b5e4228f37469c50739356",
    "FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'",
    "RESULT FAIL (1 fails)",
    "RESULT PASS 108/108",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT passes=100 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health82.py",
    "scripts/test-health81.py",
    "scripts/test-push153.py",
    "scripts/test-push154.py",
    "scripts/test-stockready7.py",
    "scripts/test-phoneready8.py",
    "scripts/test-hangsynth53.py",
    "scripts/test-release54.py",
    "scripts/test-assets68.py",
    "scripts/test-tmpimage61.py",
    "scripts/test-status63.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "PUSH153-AUDIT.md",
    "scripts/test-push154.py",
    "PUSH154-AUDIT.md",
    "STOCKREADY7-AUDIT.md",
    "PHONEREADY8-AUDIT.md",
    "scripts/test-hangsynth53.py",
    "HANGSYNTH53-AUDIT.md",
    "acpi/HANGSYNTH53-AUDIT.md",
    "scripts/test-release54.py",
    "RELEASE54-AUDIT.md",
    "scripts/test-assets68.py",
    "ASSETS68-AUDIT.md",
    "scripts/test-tmpimage61.py",
    "TMPIMAGE61-AUDIT.md",
    "scripts/test-status63.py",
    "STATUS63-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
    "HEALTH82-AUDIT.md",
    "HEALTH81-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH83-AUDIT.md"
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
