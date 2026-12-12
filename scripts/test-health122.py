#!/usr/bin/env python3
"""HEALTH122 harness. Stdlib only, text tokens only.

default   validate HEALTH122-AUDIT.md counts/HEAD/harness names.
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
    "d89975f1b3abdb7c7eabf63c33137f122be85991",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=d89975f1b3abdb7c7eabf63c33137f122be85991 HEAD=d89975f1b3abdb7c7eabf63c33137f122be85991 COMMIT=d89975f1b3abdb7c7eabf63c33137f122be85991",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 50 checks",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS hangsynth86: chain PASS-L5",
    "PASS",
    "scripts/test-health121.py",
    "scripts/test-health120.py",
    "scripts/test-push187.py",
    "scripts/test-push188.py",
    "scripts/test-pitgate16.py",
    "scripts/test-stocksess17.py",
    "scripts/test-hangsynth86.py",
    "scripts/test-release93.py",
    "scripts/test-assets111.py",
    "scripts/test-tmpimage112.py",
    "scripts/test-status95.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH121-AUDIT.md",
    "HEALTH120-AUDIT.md",
    "PUSH187-AUDIT.md",
    "PUSH188-AUDIT.md",
    "PITGATE16-AUDIT.md",
    "STOCKSESS17-AUDIT.md",
    "HANGSYNTH86-AUDIT.md",
    "acpi/HANGSYNTH86-AUDIT.md",
    "RELEASE93-AUDIT.md",
    "ASSETS111-AUDIT.md",
    "TMPIMAGE112-AUDIT.md",
    "STATUS95-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH122-AUDIT.md"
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
