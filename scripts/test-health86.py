#!/usr/bin/env python3
"""HEALTH86 harness. Stdlib only, text tokens only.

default   validate HEALTH86-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "ac4bf5bff93ac13dc7669b9856747d065c78863f",
    "8c766bfb89689084da9d1e55b34c3a530088ac76",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=ac4bf5bff93ac13dc7669b9856747d065c78863f HEAD=ac4bf5bff93ac13dc7669b9856747d065c78863f COMMIT=ac4bf5bff93ac13dc7669b9856747d065c78863f",
    "RESULT passes=106 fails=0 scratch_absent=True",
    "RESULT passes=77 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health85.py",
    "scripts/test-health84.py",
    "scripts/test-push157.py",
    "scripts/test-push158.py",
    "scripts/test-phoneready9.py",
    "scripts/test-photorec7.py",
    "scripts/test-hangsynth57.py",
    "scripts/test-release58.py",
    "scripts/test-assets73.py",
    "scripts/test-tmpimage66.py",
    "scripts/test-status66.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status66.py",
    "STATUS66-AUDIT.md",
    "scripts/test-release58.py",
    "RELEASE58-AUDIT.md",
    "scripts/test-hangsynth57.py",
    "HANGSYNTH57-AUDIT.md",
    "acpi/HANGSYNTH57-AUDIT.md",
    "scripts/test-assets73.py",
    "ASSETS73-AUDIT.md",
    "scripts/test-tmpimage66.py",
    "TMPIMAGE66-AUDIT.md",
    "scripts/test-phoneready9.py",
    "PHONEREADY9-AUDIT.md",
    "scripts/test-push158.py",
    "PUSH158-AUDIT.md",
    "scripts/test-push157.py",
    "PUSH157-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health85.py",
    "HEALTH85-AUDIT.md",
    "scripts/test-health84.py",
    "HEALTH84-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH86-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
