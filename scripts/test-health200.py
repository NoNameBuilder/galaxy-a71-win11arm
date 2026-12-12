#!/usr/bin/env python3
"""HEALTH200 harness. Stdlib only, text tokens only.

default   validate HEALTH200-AUDIT.md counts/HEAD/harness names.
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
    "45cb09838371c3630578f654411dc52fe5c5a62e",
    "15b63f7062dd51c688103bc94a31935d64574298",
    "284f6d29fdc953532a21600ef5806147f109bac4",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push259.py, scripts/test-push260.py, scripts/test-hangsynth151.py, scripts/test-release184.py, scripts/test-assets208.py",
    "PASS10/ABSENT2-push259,assets207",
    "PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH199 HEAD end 15b63f7062dd51c688103bc94a31935d64574298; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live hangsynth149 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=88 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "PASS remote-eq-HEAD",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push259.py absent at turn",
    "ABSENT-SKIP scripts/test-push260.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth151.py absent at turn",
    "ABSENT-SKIP scripts/test-release184.py absent at turn",
    "ABSENT-SKIP scripts/test-assets208.py absent at turn",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 10->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS166/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE216/PHONEREADY37/PUSH259",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health199.py",
    "scripts/test-health198.py",
    "scripts/test-push259.py",
    "scripts/test-push260.py",
    "scripts/test-shafix85.py",
    "scripts/test-photorec35.py",
    "scripts/test-hangsynth151.py",
    "scripts/test-release184.py",
    "scripts/test-assets208.py",
    "scripts/test-tmpimage216.py",
    "scripts/test-status166.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH199-AUDIT.md",
    "HEALTH198-AUDIT.md",
    "PUSH259-AUDIT.md",
    "PUSH260-AUDIT.md",
    "SHAFIX85-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHOTOREC35-AUDIT.md",
    "HANGSYNTH151-AUDIT.md",
    "RELEASE184-AUDIT.md",
    "ASSETS208-AUDIT.md",
    "TMPIMAGE216-AUDIT.md",
    "STATUS166-AUDIT.md",
    "PHONEREADY37-AUDIT.md",
    "scripts/test-phoneready37.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health197.py",
    "scripts/test-push258.py",
    "scripts/test-devsess37.py",
    "scripts/test-hangsynth150.py",
    "scripts/test-assets207.py",
    "scripts/test-tmpimage215.py",
    "scripts/test-status165.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH200-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
