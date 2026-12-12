#!/usr/bin/env python3
"""HEALTH93 harness. Stdlib only, text tokens only.

default   validate HEALTH93-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "833de04f4028ba68b1c5e0a9177dd7489f63cb5b",
    "be06d14c86055b5476bb9d2747a003d036633f9b",
    "e2f0f378e48cb02227fdeff5a667e41b9a825358",
    "091054c9523f6d7ae5a0162f50cc8c838f351d98",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=833de04f4028ba68b1c5e0a9177dd7489f63cb5b",
    "PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 138/138",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health92.py",
    "scripts/test-health91.py",
    "scripts/test-push167.py",
    "scripts/test-push168.py",
    "scripts/test-hangrc2.py",
    "scripts/test-shafix61.py",
    "scripts/test-hangsynth64.py",
    "scripts/test-hangsynth66.py",
    "scripts/test-release66.py",
    "scripts/test-assets82.py",
    "scripts/test-tmpimage78.py",
    "scripts/test-status75.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-stocksess11.py",
    "STOCKSESS11-AUDIT.md",
    "STATUS75-AUDIT.md",
    "RELEASE66-AUDIT.md",
    "HANGSYNTH66-AUDIT.md",
    "acpi/HANGSYNTH66-AUDIT.md",
    "ASSETS82-AUDIT.md",
    "TMPIMAGE78-AUDIT.md",
    "HANGRC2-AUDIT.md",
    "PUSH168-AUDIT.md",
    "PUSH167-AUDIT.md",
    "SHAFIX61-AUDIT.md",
    "HANGSYNTH64-AUDIT.md",
    "acpi/HANGSYNTH64-AUDIT.md",
    "HEALTH92-AUDIT.md",
    "HEALTH91-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH93-AUDIT.md"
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
