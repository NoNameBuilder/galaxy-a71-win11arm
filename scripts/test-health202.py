#!/usr/bin/env python3
"""HEALTH202 harness. Stdlib only, text tokens only.

default   validate HEALTH202-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 11",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 1",
    "TOTAL: 13",
    "0a1a50d0490fe816f3232a587f84af70e4927d56",
    "45cb09838371c3630578f654411dc52fe5c5a62e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (1): scripts/test-push262.py",
    "PASS8/FAIL-STATE1/ABSENT3-push260,push261,tmpimage217",
    "PASS11/ABSENT1-push262",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now",
    "HEAD moved to 0a1a50d0 token per SHAFIX86, actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live status167 PASS-live rc=0 PASS=True",
    "PASS remote-eq-HEAD remote=0a1a50d0490fe816f3232a587f84af70e4927d56 HEAD=0a1a50d0490fe816f3232a587f84af70e4927d56 COMMIT=0a1a50d0490fe816f3232a587f84af70e4927d56",
    "OVERALL PASS (0 fail)",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push262.py absent at turn",
    "seed: flipped count PASS: 11->3 rejected",
    "ok   seed: flipped count PASS: 11->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS169/RELEASE187/HANGSYNTH153/ASSETS210/TMPIMAGE219/STOCKSESS38/PUSH261",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health201.py",
    "scripts/test-health200.py",
    "scripts/test-push261.py",
    "scripts/test-push262.py",
    "scripts/test-shafix86.py",
    "scripts/test-stockready40.py",
    "scripts/test-stocksess38.py",
    "scripts/test-hangsynth153.py",
    "scripts/test-release187.py",
    "scripts/test-assets210.py",
    "scripts/test-tmpimage219.py",
    "scripts/test-status169.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH201-AUDIT.md",
    "HEALTH200-AUDIT.md",
    "PUSH261-AUDIT.md",
    "PUSH262-AUDIT.md",
    "SHAFIX86-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKREADY40-AUDIT.md",
    "STOCKSESS38-AUDIT.md",
    "HANGSYNTH153-AUDIT.md",
    "RELEASE187-AUDIT.md",
    "ASSETS210-AUDIT.md",
    "TMPIMAGE219-AUDIT.md",
    "STATUS169-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health199.py",
    "scripts/test-push259.py",
    "scripts/test-push260.py",
    "scripts/test-phoneready37.py",
    "scripts/test-hangsynth151.py",
    "scripts/test-release184.py",
    "scripts/test-assets208.py",
    "scripts/test-tmpimage217.py",
    "scripts/test-status167.py",
    "STATUS167-AUDIT.md",
    "PUSH259-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH202-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 11", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 11->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
