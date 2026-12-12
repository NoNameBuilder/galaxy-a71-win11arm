#!/usr/bin/env python3
"""HEALTH76 harness. Stdlib only, text tokens only.

default   validate HEALTH76-AUDIT.md counts/HEAD/harness names.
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
    "4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26",
    "7d50c6777875c35514fdb660418dac860ac672c1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 HEAD=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 COMMIT=a1ac6c99b64872cabd0f8de4dc9bfa31a1553161",
    "PASS remote-eq-HEAD remote=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 HEAD=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 COMMIT=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26",
    "STATUS54 token_count=1 size=50870",
    "RESULT PASS 165/165",
    "RESULT PASS: 0 failure(s), 50 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS (0 fail)",
    "scripts/test-health75.py",
    "scripts/test-health74.py",
    "scripts/test-push142.py",
    "scripts/test-push143.py",
    "scripts/test-statusrc3.py",
    "scripts/test-shafix55.py",
    "scripts/test-status54.py",
    "scripts/test-pitgate5.py",
    "scripts/test-hangsynth48.py",
    "scripts/test-release46.py",
    "scripts/test-assets58.py",
    "scripts/test-tmpimage51.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "STATUS54-AUDIT.md",
    "scripts/test-status56.py",
    "STATUS56-AUDIT.md",
    "scripts/test-release47.py",
    "RELEASE47-AUDIT.md",
    "scripts/test-hangsynth48.py",
    "HANGSYNTH48-AUDIT.md",
    "acpi/HANGSYNTH48-AUDIT.md",
    "scripts/test-assets59.py",
    "ASSETS59-AUDIT.md",
    "scripts/test-tmpimage52.py",
    "TMPIMAGE52-AUDIT.md",
    "scripts/test-devsess7.py",
    "DEVSESS7-AUDIT.md",
    "scripts/test-push143.py",
    "PUSH143-AUDIT.md",
    "scripts/test-statusrc3.py",
    "STATUSRC3-AUDIT.md",
    "scripts/test-shafix55.py",
    "SHAFIX55-AUDIT.md",
    "scripts/test-pitgate5.py",
    "PITGATE5-AUDIT.md",
    "scripts/test-release46.py",
    "RELEASE46-AUDIT.md",
    "scripts/test-assets58.py",
    "ASSETS58-AUDIT.md",
    "scripts/test-tmpimage51.py",
    "TMPIMAGE51-AUDIT.md",
    "PUSH142-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH75-AUDIT.md",
    "HEALTH74-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH76-AUDIT.md"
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
