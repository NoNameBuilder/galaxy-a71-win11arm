#!/usr/bin/env python3
"""HEALTH84 harness. Stdlib only, text tokens only.

default   validate HEALTH84-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (0): (none)"
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "9c16c7472f13bdea40eab67cb9bec95db2085b72",
    "45e85b69841dcbdc028d101bf7cfe6bd4cc573d9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 HEAD=45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 COMMIT=9c16c7472f13bdea40eab67cb9bec95db2085b72",
    "RESULT PASS 131/131",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "scripts/test-health83.py",
    "scripts/test-health82.py",
    "scripts/test-push155.py",
    "scripts/test-push156.py",
    "scripts/test-statusrc1.py",
    "scripts/test-shafix57.py",
    "scripts/test-status63.py",
    "scripts/test-hangsynth56.py",
    "scripts/test-release56.py",
    "scripts/test-assets71.py",
    "scripts/test-tmpimage64.py",
    "scripts/test-status65.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status65.py",
    "STATUS65-AUDIT.md",
    "scripts/test-release56.py",
    "RELEASE56-AUDIT.md",
    "scripts/test-hangsynth56.py",
    "HANGSYNTH56-AUDIT.md",
    "acpi/HANGSYNTH56-AUDIT.md",
    "scripts/test-assets71.py",
    "ASSETS71-AUDIT.md",
    "scripts/test-tmpimage64.py",
    "TMPIMAGE64-AUDIT.md",
    "scripts/test-devsess9.py",
    "DEVSESS9-AUDIT.md",
    "scripts/test-outcomerc4.py",
    "OUTCOMERC4-AUDIT.md",
    "scripts/test-push156.py",
    "PUSH156-AUDIT.md",
    "scripts/test-shafix57.py",
    "SHAFIX57-AUDIT.md",
    "scripts/test-status63.py",
    "STATUS63-AUDIT.md",
    "scripts/test-statusrc1.py",
    "STATUSRC1-AUDIT.md",
    "scripts/test-push155.py",
    "PUSH155-AUDIT.md",
    "scripts/test-health83.py",
    "HEALTH83-AUDIT.md",
    "scripts/test-health82.py",
    "HEALTH82-AUDIT.md",
    "scripts/test-stockready2.py",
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
    path = Path(arg) if arg else ROOT / "HEALTH84-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
