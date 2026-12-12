#!/usr/bin/env python3
"""HEALTH111 harness. Stdlib only, text tokens only.

default   validate HEALTH111-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (1): scripts/test-release82.py"
NEEDLES = [
    "PASS: 12",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 14",
    "8f7c5182865b59b64c8642c014e6b6817e86bc23",
    "de3948362bd730439c2c831342b6714c22606d04",
    "8f8701d67909d456afa73c868cc72b939420fab1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS 222/222",
    "RESULT passes=91 fails=0",
    "RESULT passes=119 fails=0",
    "PASS PHASE_DIRS_EXCL_OWN 28",
    "SyntaxError: unterminated string literal (detected at line 16)",
    "PASS",
    "scripts/test-health110.py",
    "scripts/test-health109.py",
    "scripts/test-push180.py",
    "scripts/test-push181.py",
    "scripts/test-phoneready15.py",
    "scripts/test-photorec13.py",
    "scripts/test-hangsynth78.py",
    "scripts/test-release81.py",
    "scripts/test-release82.py",
    "scripts/test-assets100.py",
    "scripts/test-tmpimage100.py",
    "scripts/test-status87.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH110-AUDIT.md",
    "HEALTH109-AUDIT.md",
    "PUSH180-AUDIT.md",
    "PUSH181-AUDIT.md",
    "PHONEREADY15-AUDIT.md",
    "PHOTOREC13-AUDIT.md",
    "HANGSYNTH78-AUDIT.md",
    "acpi/HANGSYNTH78-AUDIT.md",
    "RELEASE81-AUDIT.md",
    "RELEASE82-AUDIT.md",
    "ASSETS100-AUDIT.md",
    "TMPIMAGE100-AUDIT.md",
    "STATUS87-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH111-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 12", "PASS: 13")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 12->13 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
