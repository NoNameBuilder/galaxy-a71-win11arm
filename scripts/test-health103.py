#!/usr/bin/env python3
"""HEALTH103 harness. Stdlib only, text tokens only.

default   validate HEALTH103-AUDIT.md counts/HEAD/harness names.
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
    "32c1a8d8a76c0588da8f17704df887df88386cb4",
    "43107844183c2db253e5dc80dbba13461bbedc7f",
    "d658c63bb6397e1021b272e12fea61d62c19354b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "remote-eq-HEAD remote=32c1a8d8a76c0588da8f17704df887df88386cb4",
    "OVERALL PASS (0 fail)",
    "RESULT PASS 164/164",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "scripts/test-health102.py",
    "scripts/test-health101.py",
    "scripts/test-push174.py",
    "scripts/test-push175.py",
    "scripts/test-stocksess13.py",
    "scripts/test-stockready12.py",
    "scripts/test-hangsynth73.py",
    "scripts/test-release75.py",
    "scripts/test-assets92.py",
    "scripts/test-tmpimage89.py",
    "scripts/test-status81.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH102-AUDIT.md",
    "HEALTH101-AUDIT.md",
    "PUSH174-AUDIT.md",
    "PUSH175-AUDIT.md",
    "STOCKSESS13-AUDIT.md",
    "STOCKREADY12-AUDIT.md",
    "HANGSYNTH73-AUDIT.md",
    "acpi/HANGSYNTH73-AUDIT.md",
    "RELEASE75-AUDIT.md",
    "ASSETS92-AUDIT.md",
    "TMPIMAGE89-AUDIT.md",
    "STATUS81-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH103-AUDIT.md"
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
