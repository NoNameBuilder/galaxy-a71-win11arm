#!/usr/bin/env python3
"""HEALTH109 harness. Stdlib only, text tokens only.

default   validate HEALTH109-AUDIT.md counts/HEAD/harness names.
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
    "8f8701d67909d456afa73c868cc72b939420fab1",
    "edfd92234d65c254de5f243a84cb297ac6d8d1f9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 76 checks",
    "RESULT PASS: 0 failure(s), 52 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS",
    "scripts/test-health108.py",
    "scripts/test-health107.py",
    "scripts/test-push178.py",
    "scripts/test-push179.py",
    "scripts/test-devsess15.py",
    "scripts/test-pitgate13.py",
    "scripts/test-hangsynth77.py",
    "scripts/test-release80.py",
    "scripts/test-assets99.py",
    "scripts/test-tmpimage98.py",
    "scripts/test-status86.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH108-AUDIT.md",
    "HEALTH107-AUDIT.md",
    "PUSH178-AUDIT.md",
    "PUSH179-AUDIT.md",
    "DEVSESS15-AUDIT.md",
    "PITGATE13-AUDIT.md",
    "HANGSYNTH77-AUDIT.md",
    "acpi/HANGSYNTH77-AUDIT.md",
    "RELEASE80-AUDIT.md",
    "ASSETS99-AUDIT.md",
    "TMPIMAGE98-AUDIT.md",
    "STATUS86-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH109-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 11")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->11 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
