#!/usr/bin/env python3
"""HEALTH117 harness. Stdlib only, text tokens only.

default   validate HEALTH117-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "fd10e1ea54a120cda0bdddc00d653707e3d911b4",
    "f126b665e9719c4106ae0d35727b0cf772b92724",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "PASS remote-eq-HEAD remote=fd10e1ea54a120cda0bdddc00d653707e3d911b4 HEAD=fd10e1ea54a120cda0bdddc00d653707e3d911b4 COMMIT=fd10e1ea54a120cda0bdddc00d653707e3d911b4",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 50 checks",
    "RESULT PASS 183/183",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health116.py",
    "scripts/test-health115.py",
    "scripts/test-push185.py",
    "scripts/test-push186.py",
    "scripts/test-pitgate15.py",
    "scripts/test-stocksess16.py",
    "scripts/test-hangsynth83.py",
    "scripts/test-release88.py",
    "scripts/test-assets106.py",
    "scripts/test-tmpimage107.py",
    "scripts/test-status92.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH116-AUDIT.md",
    "HEALTH115-AUDIT.md",
    "PUSH185-AUDIT.md",
    "PUSH186-AUDIT.md",
    "PITGATE15-AUDIT.md",
    "STOCKSESS16-AUDIT.md",
    "HANGSYNTH83-AUDIT.md",
    "acpi/HANGSYNTH83-AUDIT.md",
    "RELEASE88-AUDIT.md",
    "RELEASE89-AUDIT.md",
    "ASSETS106-AUDIT.md",
    "TMPIMAGE107-AUDIT.md",
    "STATUS92-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH117-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 12")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->12 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
