#!/usr/bin/env python3
"""HEALTH69 harness. Stdlib only, text tokens only.

default   validate HEALTH69-AUDIT.md counts/HEAD/harness names.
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
    "d49afff77607e5071d812178de04157ae1e52f20",
    "64d04a4d8df5554e151c28472936edb837608dfd",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "PASS remote-eq-HEAD remote=d49afff77607e5071d812178de04157ae1e52f20 HEAD=d49afff77607e5071d812178de04157ae1e52f20 COMMIT=d49afff77607e5071d812178de04157ae1e52f20",
    "RESULT passes=26 fails=0 scratch_absent=True",
    "RESULT passes=72 fails=0 scratch_absent=True",
    "RESULT PASS 172/172",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "scripts/test-health68.py",
    "scripts/test-health67.py",
    "scripts/test-push137.py",
    "scripts/test-push138.py",
    "scripts/test-photorec4.py",
    "scripts/test-outcomerc1.py",
    "scripts/test-hangsynth43.py",
    "scripts/test-release39.py",
    "scripts/test-assets50.py",
    "scripts/test-tmpimage42.py",
    "scripts/test-status49.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status49.py",
    "STATUS49-AUDIT.md",
    "scripts/test-release40.py",
    "RELEASE40-AUDIT.md",
    "scripts/test-hangsynth43.py",
    "acpi/HANGSYNTH43-AUDIT.md",
    "HANGSYNTH43-AUDIT.md",
    "scripts/test-assets51.py",
    "ASSETS51-AUDIT.md",
    "scripts/test-tmpimage42.py",
    "TMPIMAGE42-AUDIT.md",
    "scripts/test-phoneready5.py",
    "PHONEREADY5-AUDIT.md",
    "scripts/test-push138.py",
    "PUSH138-AUDIT.md",
    "PUSH137-AUDIT.md",
    "PHOTOREC4-AUDIT.md",
    "OUTCOMERC1-AUDIT.md",
    "RELEASE39-AUDIT.md",
    "ASSETS50-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKREADY2-AUDIT.md",
    "HEALTH68-AUDIT.md",
    "HEALTH67-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH69-AUDIT.md"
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
