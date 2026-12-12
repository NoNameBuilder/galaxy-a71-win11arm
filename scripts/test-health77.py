#!/usr/bin/env python3
"""HEALTH77 harness. Stdlib only, text tokens only.

default   validate HEALTH77-AUDIT.md counts/HEAD/harness names.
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
    "7d50c6777875c35514fdb660418dac860ac672c1",
    "1012d9218b5cd65384d8b5bf00e735eff4133cba",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26",
    "PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1",
    "RESULT passes=26 fails=0 scratch_absent=True",
    "RESULT passes=73 fails=0 scratch_absent=True",
    "RESULT PASS 118/118",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "scripts/test-health76.py",
    "scripts/test-health75.py",
    "scripts/test-push143.py",
    "scripts/test-push144.py",
    "scripts/test-push145.py",
    "scripts/test-photorec5.py",
    "scripts/test-outcomerc2.py",
    "scripts/test-hangsynth49.py",
    "scripts/test-release48.py",
    "scripts/test-assets60.py",
    "scripts/test-tmpimage53.py",
    "scripts/test-status57.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-assets61.py",
    "ASSETS61-AUDIT.md",
    "PUSH145-AUDIT.md",
    "scripts/test-photorec5.py",
    "PHOTOREC5-AUDIT.md",
    "scripts/test-outcomerc2.py",
    "OUTCOMERC2-AUDIT.md",
    "scripts/test-hangsynth49.py",
    "HANGSYNTH49-AUDIT.md",
    "acpi/HANGSYNTH49-AUDIT.md",
    "scripts/test-release48.py",
    "RELEASE48-AUDIT.md",
    "scripts/test-assets60.py",
    "ASSETS60-AUDIT.md",
    "scripts/test-tmpimage53.py",
    "TMPIMAGE53-AUDIT.md",
    "scripts/test-status57.py",
    "STATUS57-AUDIT.md",
    "scripts/test-push144.py",
    "PUSH144-AUDIT.md",
    "scripts/test-push143.py",
    "PUSH143-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
    "HEALTH76-AUDIT.md",
    "HEALTH75-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH77-AUDIT.md"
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
