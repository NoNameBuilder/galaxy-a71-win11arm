#!/usr/bin/env python3
"""HEALTH101 harness. Stdlib only, text tokens only.

default   validate HEALTH101-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "43107844183c2db253e5dc80dbba13461bbedc7f",
    "d658c63bb6397e1021b272e12fea61d62c19354b",
    "d4e3dd061f59b11c9003feb315d0917d55b0ca76",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "remote-eq-HEAD remote=43107844183c2db253e5dc80dbba13461bbedc7f",
    "OVERALL PASS (0 fail)",
    "RESULT FAIL",
    "RESULT passes=83 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "scripts/test-health100.py",
    "scripts/test-health99.py",
    "scripts/test-push173.py",
    "scripts/test-push174.py",
    "scripts/test-phoneready13.py",
    "scripts/test-photorec11.py",
    "scripts/test-hangsynth72.py",
    "scripts/test-release73.py",
    "scripts/test-assets91.py",
    "scripts/test-tmpimage88.py",
    "scripts/test-status80.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH100-AUDIT.md",
    "HEALTH99-AUDIT.md",
    "PUSH173-AUDIT.md",
    "PUSH174-AUDIT.md",
    "PHONEREADY13-AUDIT.md",
    "PHOTOREC11-AUDIT.md",
    "HANGSYNTH72-AUDIT.md",
    "RELEASE73-AUDIT.md",
    "ASSETS91-AUDIT.md",
    "TMPIMAGE88-AUDIT.md",
    "STATUS80-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH101-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
