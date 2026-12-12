#!/usr/bin/env python3
"""HEALTH153 harness. Stdlib only, text tokens only.

default   validate HEALTH153-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "21075aadaf61351bb5a35ae4a086986483411e1b",
    "9f1a63bbc616fb0cc4f5dc882052480826226c56",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-release129.py",
    "FAIL-STATE harnesses (1): scripts/test-release129.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push216.py, scripts/test-push217.py",
    "PASS7/ABSENT5-push216,push217,devsess26,release128,assets149",
    "PASS9/FAIL1/ABSENT2-push216,push217",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 83 checks",
    "RESULT PASS 911/911",
    "RESULT BLOCKED (audit missing)",
    "RESULT PASS",
    "scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern)",
    "rc0x2 TRANSIENT-RACE script/audit-tail, no edits",
    "ABSENT-SKIP scripts/test-push216.py absent at turn",
    "ABSENT-SKIP scripts/test-push217.py absent at turn",
    "PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health152.py",
    "scripts/test-health151.py",
    "scripts/test-push216.py",
    "scripts/test-push217.py",
    "scripts/test-shafix76.py",
    "scripts/test-devsess26.py",
    "scripts/test-hangsynth114.py",
    "scripts/test-release129.py",
    "scripts/test-assets149.py",
    "scripts/test-tmpimage155.py",
    "scripts/test-status125.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH152-AUDIT.md",
    "HEALTH151-AUDIT.md",
    "PUSH216-AUDIT.md",
    "PUSH217-AUDIT.md",
    "SHAFIX76-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS26-AUDIT.md",
    "HANGSYNTH114-AUDIT.md",
    "HANGSYNTH111-AUDIT.md",
    "RELEASE129-AUDIT.md",
    "ASSETS149-AUDIT.md",
    "TMPIMAGE155-AUDIT.md",
    "STATUS125-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH153-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
