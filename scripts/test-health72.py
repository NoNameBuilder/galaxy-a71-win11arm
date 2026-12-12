#!/usr/bin/env python3
"""HEALTH72 harness. Stdlib only, text tokens only.

default   validate HEALTH72-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "e3180cbcbdeb660c7423fb1886c77937876f5751",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=81c8971ca81dbc9c36ba66bb6abccfe7f995abc1",
    "PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751",
    "RESULT PASS 164/164",
    "RESULT PASS: 0 failure(s), 48 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 159/159",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS",
    "scripts/test-health71.py",
    "scripts/test-health70.py",
    "scripts/test-push139.py",
    "scripts/test-push140.py",
    "scripts/test-push141.py",
    "scripts/test-pitgate4.py",
    "scripts/test-hangsynth45.py",
    "scripts/test-release42.py",
    "scripts/test-assets54.py",
    "scripts/test-tmpimage46.py",
    "scripts/test-status52.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS52-AUDIT.md",
    "scripts/test-release43.py",
    "RELEASE43-AUDIT.md",
    "HANGSYNTH45-AUDIT.md",
    "acpi/HANGSYNTH45-AUDIT.md",
    "scripts/test-assets55.py",
    "ASSETS55-AUDIT.md",
    "scripts/test-tmpimage47.py",
    "TMPIMAGE47-AUDIT.md",
    "scripts/test-devsess6.py",
    "DEVSESS6-AUDIT.md",
    "PUSH141-AUDIT.md",
    "PUSH139-AUDIT.md",
    "PUSH140-AUDIT.md",
    "PITGATE4-AUDIT.md",
    "RELEASE42-AUDIT.md",
    "ASSETS54-AUDIT.md",
    "TMPIMAGE46-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH71-AUDIT.md",
    "HEALTH70-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH72-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 11")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->11 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
