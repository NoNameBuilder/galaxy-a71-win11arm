#!/usr/bin/env python3
"""HEALTH63 harness. Stdlib only, text tokens only.

default   validate HEALTH63-AUDIT.md counts/HEAD/harness names.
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
    "ff56483d7290681bc24d6e169fa31a1ce10124b4",
    "db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe",
    "18c2c157e88fc3a32bead2d06fbc8dc8801627df",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "RESULT passes=24 fails=0 scratch_absent=True",
    "RESULT passes=9 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 187/187",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=ff56483d7290681bc24d6e169fa31a1ce10124b4 HEAD=ff56483d7290681bc24d6e169fa31a1ce10124b4 COMMIT=ff56483d7290681bc24d6e169fa31a1ce10124b4",
    "scripts/test-health62.py",
    "scripts/test-health61.py",
    "scripts/test-push129.py",
    "scripts/test-push130.py",
    "scripts/test-outcome3.py",
    "scripts/test-guide46.py",
    "scripts/test-photorec3.py",
    "scripts/test-hangsynth39.py",
    "scripts/test-release35.py",
    "scripts/test-assets44.py",
    "scripts/test-tmpimage33.py",
    "scripts/test-status44.py",
    "scripts/test-safety1.py",
    "scripts/test-guide35.py",
    "scripts/test-outcome4.py",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status45.py",
    "STATUS45-AUDIT.md",
    "scripts/test-release35.py",
    "RELEASE35-AUDIT.md",
    "scripts/test-hangsynth39.py",
    "HANGSYNTH39-AUDIT.md",
    "acpi/HANGSYNTH39-AUDIT.md",
    "scripts/test-assets44.py",
    "ASSETS44-AUDIT.md",
    "scripts/test-tmpimage33.py",
    "TMPIMAGE33-AUDIT.md",
    "scripts/test-tmpimage34.py",
    "TMPIMAGE34-AUDIT.md",
    "scripts/test-photorec3.py",
    "PHOTOREC3-AUDIT.md",
    "scripts/test-push129.py",
    "PUSH129-AUDIT.md",
    "scripts/test-push130.py",
    "PUSH130-AUDIT.md",
    "scripts/test-outcome3.py",
    "OUTCOME3-AUDIT.md",
    "OUTCOME-AUDIT.md",
    "OUTCOME2-AUDIT.md",
    "GUIDE46-AUDIT.md",
    "RELEASE34-AUDIT.md",
    "acpi/HANGSYNTH38-AUDIT.md",
    "HEALTH62-AUDIT.md",
    "HEALTH61-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH63-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 10")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->10 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
