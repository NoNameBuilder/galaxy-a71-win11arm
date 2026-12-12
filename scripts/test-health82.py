#!/usr/bin/env python3
"""HEALTH82 harness. Stdlib only, text tokens only.

default   validate HEALTH82-AUDIT.md counts/HEAD/harness names.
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
    "e03038d972bb46fe2891ed22a5241445754d254d",
    "c0e2c639188cbcc371b5e4228f37469c50739356",
    "ccc4109dce5d96328411ab428ec9b1c6d59e8169",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=c0e2c639188cbcc371b5e4228f37469c50739356 HEAD=c0e2c639188cbcc371b5e4228f37469c50739356 COMMIT=e03038d972bb46fe2891ed22a5241445754d254d",
    "RESULT PASS 104/104",
    "RESULT passes=100 fails=0 scratch_absent=True",
    "RESULT passes=76 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "scripts/test-health81.py",
    "scripts/test-health80.py",
    "scripts/test-push152.py",
    "scripts/test-push153.py",
    "scripts/test-phoneready8.py",
    "scripts/test-photorec6.py",
    "scripts/test-hangsynth53.py",
    "scripts/test-release53.py",
    "scripts/test-assets67.py",
    "scripts/test-tmpimage60.py",
    "scripts/test-status62.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "PUSH152-AUDIT.md",
    "scripts/test-push153.py",
    "PUSH153-AUDIT.md",
    "scripts/test-phoneready8.py",
    "PHONEREADY8-AUDIT.md",
    "scripts/test-photorec6.py",
    "PHOTOREC6-AUDIT.md",
    "scripts/test-hangsynth53.py",
    "HANGSYNTH53-AUDIT.md",
    "acpi/HANGSYNTH53-AUDIT.md",
    "scripts/test-release53.py",
    "RELEASE53-AUDIT.md",
    "scripts/test-assets67.py",
    "ASSETS67-AUDIT.md",
    "scripts/test-tmpimage60.py",
    "TMPIMAGE60-AUDIT.md",
    "scripts/test-status62.py",
    "STATUS62-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
    "HEALTH81-AUDIT.md",
    "HEALTH80-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH82-AUDIT.md"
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
