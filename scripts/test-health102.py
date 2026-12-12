#!/usr/bin/env python3
"""HEALTH102 harness. Stdlib only, text tokens only.

default   validate HEALTH102-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth72.py"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 12",
    "43107844183c2db253e5dc80dbba13461bbedc7f",
    "32c1a8d8a76c0588da8f17704df887df88386cb4",
    "d658c63bb6397e1021b272e12fea61d62c19354b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT FAIL: 13",
    "RESULT PASS 153/153",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "scripts/test-health101.py",
    "scripts/test-health100.py",
    "scripts/test-push174.py",
    "scripts/test-push175.py",
    "scripts/test-stockready12.py",
    "scripts/test-status81.py",
    "scripts/test-hangsynth72.py",
    "scripts/test-release73.py",
    "scripts/test-assets91.py",
    "scripts/test-tmpimage88.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH101-AUDIT.md",
    "HEALTH100-AUDIT.md",
    "PUSH174-AUDIT.md",
    "PUSH175-AUDIT.md",
    "STOCKREADY12-AUDIT.md",
    "STATUS81-AUDIT.md",
    "HANGSYNTH72-AUDIT.md",
    "acpi/HANGSYNTH72-AUDIT.md",
    "RELEASE73-AUDIT.md",
    "ASSETS91-AUDIT.md",
    "TMPIMAGE88-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH102-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
