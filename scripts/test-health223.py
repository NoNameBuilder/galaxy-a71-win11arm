#!/usr/bin/env python3
"""HEALTH223 harness. Stdlib only, text tokens only.

default   validate HEALTH223-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
    "8b5323cad066a27b19a7bdfde76b8de566e48cd6",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push280.py, scripts/test-hangsynth167.py",
    "PASS11/ABSENT1",
    "PASS10/ABSENT2",
    "PASS11/FAIL-STATE0/ABSENT1-push279",
    "PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 HEAD=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 COMMIT=b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT passes=183 fails=0 scratch_absent=True",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push280.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth167.py absent at turn",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 11->10 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS182/RELEASE206/HANGSYNTH167/ASSETS232/TMPIMAGE242/PHONEREADY42/PUSH279",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health222.py",
    "scripts/test-health221.py",
    "scripts/test-push279.py",
    "scripts/test-push280.py",
    "scripts/test-shafix90.py",
    "scripts/test-phoneready42.py",
    "scripts/test-hangsynth167.py",
    "scripts/test-release206.py",
    "scripts/test-assets232.py",
    "scripts/test-tmpimage242.py",
    "scripts/test-status182.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH222-AUDIT.md",
    "HEALTH221-AUDIT.md",
    "PUSH279-AUDIT.md",
    "PUSH280-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHONEREADY42-AUDIT.md",
    "HANGSYNTH167-AUDIT.md",
    "RELEASE206-AUDIT.md",
    "ASSETS232-AUDIT.md",
    "TMPIMAGE242-AUDIT.md",
    "STATUS182-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH223-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
