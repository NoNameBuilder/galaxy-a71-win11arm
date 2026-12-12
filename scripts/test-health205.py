#!/usr/bin/env python3
"""HEALTH205 harness. Stdlib only, text tokens only.

default   validate HEALTH205-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "9e99e450a89a692f4df4c74cdd0f9071b978b7bf",
    "c2f0b33ff3276807a9fe69e0d1c612009b6a37a1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-release190.py",
    "FAIL-STATE harnesses (1): scripts/test-release190.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push264.py, scripts/test-hangsynth155.py, scripts/test-assets213.py, scripts/test-status171.py",
    "PASS9/ABSENT3-push263,push264,assets212",
    "PASS7/ABSENT4-push264,hangsynth155,assets213,status171",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf",
    "HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live status167 PASS-live rc=0 PASS=True",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=92 fails=0 scratch_absent=True",
    "OVERALL PASS (0 fail)",
    "RESULT FAIL: 1 checks failed",
    "FAIL  token 'RELEASE187' present",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push264.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth155.py absent at turn",
    "ABSENT-SKIP scripts/test-assets213.py absent at turn",
    "ABSENT-SKIP scripts/test-status171.py absent at turn",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS171/RELEASE190/HANGSYNTH155/ASSETS213/TMPIMAGE222/PHOTOREC36/PUSH263",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health204.py",
    "scripts/test-health203.py",
    "scripts/test-push263.py",
    "scripts/test-push264.py",
    "scripts/test-shafix86.py",
    "scripts/test-photorec36.py",
    "scripts/test-hangsynth155.py",
    "scripts/test-release190.py",
    "scripts/test-assets213.py",
    "scripts/test-tmpimage222.py",
    "scripts/test-status171.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH204-AUDIT.md",
    "HEALTH203-AUDIT.md",
    "PUSH263-AUDIT.md",
    "PUSH264-AUDIT.md",
    "SHAFIX86-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHOTOREC36-AUDIT.md",
    "HANGSYNTH155-AUDIT.md",
    "RELEASE190-AUDIT.md",
    "ASSETS213-AUDIT.md",
    "TMPIMAGE222-AUDIT.md",
    "STATUS171-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH205-AUDIT.md"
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
