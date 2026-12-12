#!/usr/bin/env python3
"""HEALTH97 harness. Stdlib only, text tokens only.

default   validate HEALTH97-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (2): scripts/test-release69.py, scripts/test-assets85.py"
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "d6082534691f6b80a3ef6f6f07087d28ff6b56cb",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT FAIL: 8 checks failed",
    "RESULT FAIL 128/164",
    "RESULT passes=79 fails=0",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS",
    "PASS",
    "scripts/test-health96.py",
    "scripts/test-health95.py",
    "scripts/test-push170.py",
    "scripts/test-push171.py",
    "scripts/test-phoneready12.py",
    "scripts/test-photorec10.py",
    "scripts/test-hangsynth69.py",
    "scripts/test-release69.py",
    "scripts/test-assets85.py",
    "scripts/test-tmpimage83.py",
    "scripts/test-status77.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH96-AUDIT.md",
    "HEALTH95-AUDIT.md",
    "PUSH170-AUDIT.md",
    "PUSH171-AUDIT.md",
    "PHONEREADY12-AUDIT.md",
    "PHONEREADY11-AUDIT.md",
    "PHOTOREC10-AUDIT.md",
    "HANGSYNTH69-AUDIT.md",
    "acpi/HANGSYNTH69-AUDIT.md",
    "HANGSYNTH68-AUDIT.md",
    "acpi/HANGSYNTH68-AUDIT.md",
    "RELEASE69-AUDIT.md",
    "ASSETS85-AUDIT.md",
    "TMPIMAGE83-AUDIT.md",
    "TMPIMAGE82-AUDIT.md",
    "STATUS77-AUDIT.md",
    "SAFETY1-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH97-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
