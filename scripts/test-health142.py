#!/usr/bin/env python3
"""HEALTH142 harness. Stdlib only, text tokens only.

default   validate HEALTH142-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT: 4",
    "TOTAL: 13",
    "8418d2bc6359b623c503d46559228c1565f6ea1f",
    "ae81de85c30e2a5265484745f43c100df4dfb82a",
    "455ac0a32fe78e7f2d379f28f5c4575b286f9230",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push206.py, scripts/test-hangsynth106.py, scripts/test-release115.py, scripts/test-assets136.py",
    "PASS7/FAIL-STATE1-release113/ABSENT4",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=455ac0a32fe78e7f2d379f28f5c4575b286f9230",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "RESULT PASS: 0 failure(s), 65 checks",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "ABSENT-SKIP scripts/test-push206.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth106.py absent at turn",
    "ABSENT-SKIP scripts/test-release115.py absent at turn",
    "ABSENT-SKIP scripts/test-assets136.py absent at turn",
    "TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-71 pattern)",
    "1797049748503638093",
    "1797049748494638003",
    "RESULT FAIL: 1 checks failed",
    "FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present",
    "rerun1 rc1 straddle, rerun2+stable rc0",
    "seed: flipped count PASS: 8->6 rejected",
    "PASS",
    "scripts/test-health141.py",
    "scripts/test-health140.py",
    "scripts/test-push205.py",
    "scripts/test-push206.py",
    "scripts/test-shafix72.py",
    "scripts/test-devsess23.py",
    "scripts/test-hangsynth106.py",
    "scripts/test-release115.py",
    "scripts/test-assets136.py",
    "scripts/test-tmpimage138.py",
    "scripts/test-status114.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH141-AUDIT.md",
    "HEALTH140-AUDIT.md",
    "PUSH205-AUDIT.md",
    "PUSH206-AUDIT.md",
    "SHAFIX72-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS23-AUDIT.md",
    "HANGSYNTH106-AUDIT.md",
    "acpi/HANGSYNTH106-AUDIT.md",
    "RELEASE115-AUDIT.md",
    "ASSETS136-AUDIT.md",
    "TMPIMAGE138-AUDIT.md",
    "STATUS114-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "PHOTOREC21-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH142-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
