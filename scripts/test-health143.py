#!/usr/bin/env python3
"""HEALTH143 harness. Stdlib only, text tokens only.

default   validate HEALTH143-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "8418d2bc6359b623c503d46559228c1565f6ea1f",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push207.py, scripts/test-hangsynth107.py, scripts/test-assets137.py, scripts/test-tmpimage140.py, scripts/test-status115.py",
    "PASS8/ABSENT4-push206,hangsynth106,release115,assets136",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=8418d2bc6359b623c503d46559228c1565f6ea1f",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=128 fails=0 scratch_absent=True",
    "ABSENT-SKIP scripts/test-push207.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth107.py absent at turn",
    "ABSENT-SKIP scripts/test-assets137.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage140.py absent at turn",
    "ABSENT-SKIP scripts/test-status115.py absent at turn",
    "seed: flipped count PASS: 7->5 rejected",
    "PASS",
    "scripts/test-health142.py",
    "scripts/test-health141.py",
    "scripts/test-push206.py",
    "scripts/test-push207.py",
    "scripts/test-shafix72.py",
    "scripts/test-phoneready23.py",
    "scripts/test-hangsynth107.py",
    "scripts/test-release115.py",
    "scripts/test-assets137.py",
    "scripts/test-tmpimage140.py",
    "scripts/test-status115.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH142-AUDIT.md",
    "HEALTH141-AUDIT.md",
    "PUSH206-AUDIT.md",
    "PUSH207-AUDIT.md",
    "SHAFIX72-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHONEREADY23-AUDIT.md",
    "HANGSYNTH107-AUDIT.md",
    "acpi/HANGSYNTH107-AUDIT.md",
    "RELEASE115-AUDIT.md",
    "ASSETS137-AUDIT.md",
    "TMPIMAGE140-AUDIT.md",
    "STATUS115-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH143-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
