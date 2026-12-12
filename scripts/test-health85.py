#!/usr/bin/env python3
"""HEALTH85 harness. Stdlib only, text tokens only.

default   validate HEALTH85-AUDIT.md counts/HEAD/harness names.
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
    "ac4bf5bff93ac13dc7669b9856747d065c78863f",
    "45e85b69841dcbdc028d101bf7cfe6bd4cc573d9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=ac4bf5bff93ac13dc7669b9856747d065c78863f HEAD=ac4bf5bff93ac13dc7669b9856747d065c78863f COMMIT=45e85b69841dcbdc028d101bf7cfe6bd4cc573d9",
    "RESULT passes=77 fails=0 scratch_absent=True",
    "RESULT passes=28 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health84.py",
    "scripts/test-health83.py",
    "scripts/test-push156.py",
    "scripts/test-push157.py",
    "scripts/test-photorec7.py",
    "scripts/test-outcomerc4.py",
    "scripts/test-hangsynth56.py",
    "scripts/test-release57.py",
    "scripts/test-assets72.py",
    "scripts/test-tmpimage65.py",
    "scripts/test-status65.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status65.py",
    "STATUS65-AUDIT.md",
    "scripts/test-release57.py",
    "RELEASE57-AUDIT.md",
    "scripts/test-hangsynth56.py",
    "HANGSYNTH56-AUDIT.md",
    "acpi/HANGSYNTH56-AUDIT.md",
    "scripts/test-assets72.py",
    "ASSETS72-AUDIT.md",
    "scripts/test-tmpimage65.py",
    "TMPIMAGE65-AUDIT.md",
    "scripts/test-photorec7.py",
    "PHOTOREC7-AUDIT.md",
    "scripts/test-push157.py",
    "PUSH157-AUDIT.md",
    "scripts/test-push156.py",
    "PUSH156-AUDIT.md",
    "scripts/test-outcomerc4.py",
    "OUTCOMERC4-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health84.py",
    "HEALTH84-AUDIT.md",
    "scripts/test-health83.py",
    "HEALTH83-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH85-AUDIT.md"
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
