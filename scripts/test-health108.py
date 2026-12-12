#!/usr/bin/env python3
"""HEALTH108 harness. Stdlib only, text tokens only.

default   validate HEALTH108-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 13",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 0",
    "TOTAL: 13",
    "edfd92234d65c254de5f243a84cb297ac6d8d1f9",
    "a98e535f2469e7af21b3d5e37414e3c68392b586",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "harness-tail race (SHAFIX66 rc0 STOP no-edit)",
    "RESULT PASS 160/160",
    "OVERALL PASS (0 fail)",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS",
    "scripts/test-health107.py",
    "scripts/test-health106.py",
    "scripts/test-push177.py",
    "scripts/test-push178.py",
    "scripts/test-stocksess14.py",
    "scripts/test-stockready13.py",
    "scripts/test-hangsynth76.py",
    "scripts/test-release79.py",
    "scripts/test-assets97.py",
    "scripts/test-tmpimage96.py",
    "scripts/test-status85.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH107-AUDIT.md",
    "HEALTH106-AUDIT.md",
    "PUSH177-AUDIT.md",
    "PUSH178-AUDIT.md",
    "STOCKSESS14-AUDIT.md",
    "STOCKREADY13-AUDIT.md",
    "HANGSYNTH76-AUDIT.md",
    "acpi/HANGSYNTH76-AUDIT.md",
    "RELEASE79-AUDIT.md",
    "ASSETS97-AUDIT.md",
    "TMPIMAGE96-AUDIT.md",
    "STATUS85-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH108-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 13", "PASS: 14")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 13->14 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
