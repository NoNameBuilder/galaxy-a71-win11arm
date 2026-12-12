#!/usr/bin/env python3
"""HEALTH106 harness. Stdlib only, text tokens only.

default   validate HEALTH106-AUDIT.md counts/HEAD/harness names.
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
    "af53e403713e7e749e434890088656a83caba748",
    "ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=af53e403713e7e749e434890088656a83caba748 HEAD=af53e403713e7e749e434890088656a83caba748 COMMIT=af53e403713e7e749e434890088656a83caba748",
    "RESULT PASS 127/127",
    "RESULT passes=87 fails=0 scratch_absent=True",
    "RESULT PASS: 0 failure(s), 72 checks",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "scripts/test-health105.py",
    "scripts/test-health104.py",
    "scripts/test-push176.py",
    "scripts/test-push177.py",
    "scripts/test-photorec12.py",
    "scripts/test-devsess14.py",
    "scripts/test-hangsynth75.py",
    "scripts/test-release77.py",
    "scripts/test-assets94.py",
    "scripts/test-tmpimage93.py",
    "scripts/test-status83.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH105-AUDIT.md",
    "HEALTH104-AUDIT.md",
    "PUSH176-AUDIT.md",
    "PUSH177-AUDIT.md",
    "PHOTOREC12-AUDIT.md",
    "DEVSESS14-AUDIT.md",
    "HANGSYNTH75-AUDIT.md",
    "acpi/HANGSYNTH75-AUDIT.md",
    "RELEASE77-AUDIT.md",
    "ASSETS94-AUDIT.md",
    "TMPIMAGE93-AUDIT.md",
    "STATUS83-AUDIT.md",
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
    path = Path(arg) if arg else ROOT / "HEALTH106-AUDIT.md"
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
