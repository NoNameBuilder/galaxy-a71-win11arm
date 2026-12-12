#!/usr/bin/env python3
"""HEALTH98 harness. Stdlib only, text tokens only.

default   validate HEALTH98-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 8",
    "TOTAL: 13",
    "d6082534691f6b80a3ef6f6f07087d28ff6b56cb",
    "d4e3dd061f59b11c9003feb315d0917d55b0ca76",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "OVERALL PASS (0 fail)",
    "RESULT FAIL",
    "PASS",
    "scripts/test-health97.py",
    "scripts/test-health96.py",
    "scripts/test-push170.py",
    "scripts/test-push171.py",
    "scripts/test-shafix62.py",
    "scripts/test-shafix63.py",
    "scripts/test-stockready11.py",
    "scripts/test-hangsynth70.py",
    "scripts/test-release71.py",
    "scripts/test-assets87.py",
    "scripts/test-tmpimage85.py",
    "scripts/test-status78.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH97-AUDIT.md",
    "HEALTH96-AUDIT.md",
    "PUSH170-AUDIT.md",
    "PUSH171-AUDIT.md",
    "SHAFIX62-AUDIT.md",
    "SHAFIX63-AUDIT.md",
    "STOCKREADY11-AUDIT.md",
    "HANGSYNTH70-AUDIT.md",
    "acpi/HANGSYNTH70-AUDIT.md",
    "RELEASE71-AUDIT.md",
    "ASSETS87-AUDIT.md",
    "ASSETS86-AUDIT.md",
    "scripts/test-assets86.py",
    "TMPIMAGE85-AUDIT.md",
    "STATUS78-AUDIT.md",
    "STATUS77-AUDIT.md",
    "RELEASE69-AUDIT.md",
    "ASSETS85-AUDIT.md",
    "TMPIMAGE83-AUDIT.md",
    "scripts/test-stocksess12.py",
    "STOCKSESS12-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH98-AUDIT.md"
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
