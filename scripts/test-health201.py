#!/usr/bin/env python3
"""HEALTH201 harness. Stdlib only, text tokens only.

default   validate HEALTH201-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "45cb09838371c3630578f654411dc52fe5c5a62e",
    "15b63f7062dd51c688103bc94a31935d64574298",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-status167.py",
    "FAIL-STATE harnesses (1): scripts/test-status167.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push260.py, scripts/test-push261.py, scripts/test-tmpimage217.py",
    "PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208",
    "PASS8/FAIL-STATE1/ABSENT3-push260,push261,tmpimage217",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH200 HEAD 45cb09838371c3630578f654411dc52fe5c5a62e stable; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live hangsynth149 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=180 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "PASS hangsynth151: chain PASS-L5, STOCKREADY39+STOCKSESS37 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed",
    "RESULT FAIL (48 fails)",
    "FAIL audit token missing: '12 files changed, 2403 insertions(+)'",
    "FAIL audit token missing: 'brief-expected HEAD token `15b63f70`'",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push260.py absent at turn",
    "ABSENT-SKIP scripts/test-push261.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage217.py absent at turn",
    "seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS167/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE217/PHONEREADY37/PUSH260",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health200.py",
    "scripts/test-health199.py",
    "scripts/test-push260.py",
    "scripts/test-push261.py",
    "scripts/test-shafix85.py",
    "scripts/test-phoneready37.py",
    "scripts/test-hangsynth151.py",
    "scripts/test-release184.py",
    "scripts/test-assets208.py",
    "scripts/test-tmpimage217.py",
    "scripts/test-status167.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH200-AUDIT.md",
    "HEALTH199-AUDIT.md",
    "PUSH260-AUDIT.md",
    "PUSH261-AUDIT.md",
    "SHAFIX85-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHONEREADY37-AUDIT.md",
    "HANGSYNTH151-AUDIT.md",
    "RELEASE184-AUDIT.md",
    "ASSETS208-AUDIT.md",
    "TMPIMAGE217-AUDIT.md",
    "STATUS167-AUDIT.md",
    "scripts/test-phoneready37.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health198.py",
    "scripts/test-push259.py",
    "scripts/test-photorec35.py",
    "scripts/test-tmpimage216.py",
    "scripts/test-status166.py",
    "HEALTH198-AUDIT.md",
    "PUSH259-AUDIT.md",
    "PHOTOREC35-AUDIT.md",
    "TMPIMAGE216-AUDIT.md",
    "STATUS166-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH201-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
