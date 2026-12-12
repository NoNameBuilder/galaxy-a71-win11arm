#!/usr/bin/env python3
"""HEALTH71 harness. Stdlib only, text tokens only.

default   validate HEALTH71-AUDIT.md counts/HEAD/harness names.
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
    "64d04a4d8df5554e151c28472936edb837608dfd",
    "e3180cbcbdeb660c7423fb1886c77937876f5751",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=64d04a4d8df5554e151c28472936edb837608dfd HEAD=64d04a4d8df5554e151c28472936edb837608dfd COMMIT=64d04a4d8df5554e151c28472936edb837608dfd",
    "RESULT passes=84 fails=0 scratch_absent=True",
    "RESULT PASS 159/159",
    "RESULT PASS 172/172",
    "PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS",
    "scripts/test-health70.py",
    "scripts/test-health69.py",
    "scripts/test-push138.py",
    "scripts/test-push139.py",
    "scripts/test-phoneready5.py",
    "scripts/test-stockready3.py",
    "scripts/test-hangsynth44.py",
    "scripts/test-release41.py",
    "scripts/test-assets52.py",
    "scripts/test-tmpimage44.py",
    "scripts/test-status50.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status50.py",
    "STATUS50-AUDIT.md",
    "scripts/test-release41.py",
    "RELEASE41-AUDIT.md",
    "scripts/test-hangsynth44.py",
    "HANGSYNTH44-AUDIT.md",
    "acpi/HANGSYNTH44-AUDIT.md",
    "scripts/test-assets52.py",
    "ASSETS52-AUDIT.md",
    "scripts/test-tmpimage44.py",
    "TMPIMAGE44-AUDIT.md",
    "scripts/test-stockready3.py",
    "STOCKREADY3-AUDIT.md",
    "scripts/test-push138.py",
    "PUSH138-AUDIT.md",
    "scripts/test-push139.py",
    "PUSH139-AUDIT.md",
    "PHONEREADY5-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH70-AUDIT.md",
    "HEALTH69-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH71-AUDIT.md"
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
