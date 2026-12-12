#!/usr/bin/env python3
"""HEALTH150 harness. Stdlib only, text tokens only.

default   validate HEALTH150-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "9f1a63bbc616fb0cc4f5dc882052480826226c56",
    "437b933caa2ab39f2e68739c390f9240540a5a6b",
    "009c477a449a1fbaadc9e71482cc885f16ab98ff",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push215.py, scripts/test-hangsynth113.py, scripts/test-release126.py, scripts/test-assets148.py, scripts/test-status124.py",
    "PASS9/FAIL-STATE1-hangsynth111/ABSENT2",
    "PASS7/ABSENT5",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "OVERALL PASS (0 fail)",
    "RESULT passes=128 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RESULT PASS: 0 failure(s), 43 checks",
    "scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern)",
    "rc0x2 TRANSIENT-RACE script/audit-tail, no edits",
    "ABSENT-SKIP scripts/test-push215.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth113.py absent at turn",
    "ABSENT-SKIP scripts/test-release126.py absent at turn",
    "ABSENT-SKIP scripts/test-assets148.py absent at turn",
    "ABSENT-SKIP scripts/test-status124.py absent at turn",
    "PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health149.py",
    "scripts/test-health148.py",
    "scripts/test-push214.py",
    "scripts/test-push215.py",
    "scripts/test-shafix76.py",
    "scripts/test-phoneready25.py",
    "scripts/test-hangsynth113.py",
    "scripts/test-release126.py",
    "scripts/test-assets148.py",
    "scripts/test-tmpimage152.py",
    "scripts/test-status124.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH149-AUDIT.md",
    "HEALTH148-AUDIT.md",
    "PUSH214-AUDIT.md",
    "PUSH215-AUDIT.md",
    "SHAFIX76-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHONEREADY25-AUDIT.md",
    "HANGSYNTH113-AUDIT.md",
    "HANGSYNTH111-AUDIT.md",
    "RELEASE126-AUDIT.md",
    "ASSETS148-AUDIT.md",
    "TMPIMAGE152-AUDIT.md",
    "STATUS124-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH150-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
