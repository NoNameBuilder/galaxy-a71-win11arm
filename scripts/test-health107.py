#!/usr/bin/env python3
"""HEALTH107 harness. Stdlib only, text tokens only.

default   validate HEALTH107-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-hangsynth75.py"
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "a98e535f2469e7af21b3d5e37414e3c68392b586",
    "af53e403713e7e749e434890088656a83caba748",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT passes=115 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT passes=87 fails=0 scratch_absent=True",
    "FAIL  audit: token 'logs/phase-pitgate11-*'",
    "FAIL  audit: token 'tmp/phase-pitgate11'",
    "FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'",
    "FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'",
    "FAIL  audit: token '15983 B'",
    "FAIL  audit: token 'logs/phase-release74-*'",
    "FAIL  live: HANGSYNTH74 base PASS-L5 live",
    "RESULT FAIL: 7",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS",
    "scripts/test-health106.py",
    "scripts/test-health105.py",
    "scripts/test-push177.py",
    "scripts/test-push178.py",
    "scripts/test-phoneready14.py",
    "scripts/test-photorec12.py",
    "scripts/test-hangsynth75.py",
    "scripts/test-release77.py",
    "scripts/test-assets96.py",
    "scripts/test-tmpimage94.py",
    "scripts/test-status84.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH106-AUDIT.md",
    "HEALTH105-AUDIT.md",
    "PUSH177-AUDIT.md",
    "PUSH178-AUDIT.md",
    "PHONEREADY14-AUDIT.md",
    "PHOTOREC12-AUDIT.md",
    "HANGSYNTH75-AUDIT.md",
    "acpi/HANGSYNTH75-AUDIT.md",
    "RELEASE77-AUDIT.md",
    "ASSETS96-AUDIT.md",
    "TMPIMAGE94-AUDIT.md",
    "STATUS84-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH107-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
