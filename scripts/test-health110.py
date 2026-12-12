#!/usr/bin/env python3
"""HEALTH110 harness. Stdlib only, text tokens only.

default   validate HEALTH110-AUDIT.md counts/HEAD/harness names.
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
    "8f8701d67909d456afa73c868cc72b939420fab1",
    "8f7c5182865b59b64c8642c014e6b6817e86bc23",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 76 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 202/202",
    "RESULT passes=91 fails=0",
    "PASS",
    "scripts/test-health109.py",
    "scripts/test-health108.py",
    "scripts/test-push179.py",
    "scripts/test-push180.py",
    "scripts/test-photorec13.py",
    "scripts/test-devsess15.py",
    "scripts/test-hangsynth78.py",
    "scripts/test-release80.py",
    "scripts/test-assets99.py",
    "scripts/test-tmpimage99.py",
    "scripts/test-status87.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH109-AUDIT.md",
    "HEALTH108-AUDIT.md",
    "PUSH179-AUDIT.md",
    "PUSH180-AUDIT.md",
    "PHOTOREC13-AUDIT.md",
    "DEVSESS15-AUDIT.md",
    "HANGSYNTH78-AUDIT.md",
    "acpi/HANGSYNTH78-AUDIT.md",
    "RELEASE80-AUDIT.md",
    "ASSETS99-AUDIT.md",
    "TMPIMAGE99-AUDIT.md",
    "STATUS87-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH110-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
