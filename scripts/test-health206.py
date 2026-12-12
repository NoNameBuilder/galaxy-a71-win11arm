#!/usr/bin/env python3
"""HEALTH206 harness. Stdlib only, text tokens only.

default   validate HEALTH206-AUDIT.md counts/HEAD/harness names.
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
    "f84f38cf356fcb10d8dc0ec121b129b1e02f12b5",
    "9e99e450a89a692f4df4c74cdd0f9071b978b7bf",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push265.py, scripts/test-push266.py, scripts/test-hangsynth156.py, scripts/test-assets215.py, scripts/test-status172.py",
    "PASS7/ABSENT4-push264,hangsynth155,assets213,status171",
    "PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172",
    "PASS7 FAIL-STATE1 release190 ABSENT4",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf",
    "HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release190 PASS-live rc=0 PASS=True",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "FAIL  token 'RELEASE187' present",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push265.py absent at turn",
    "ABSENT-SKIP scripts/test-push266.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth156.py absent at turn",
    "ABSENT-SKIP scripts/test-assets215.py absent at turn",
    "ABSENT-SKIP scripts/test-status172.py absent at turn",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS172/RELEASE191/HANGSYNTH156/ASSETS215/TMPIMAGE224/STOCKSESS39/PUSH265",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health205.py",
    "scripts/test-health204.py",
    "scripts/test-push265.py",
    "scripts/test-push266.py",
    "scripts/test-shafix87.py",
    "scripts/test-stocksess39.py",
    "scripts/test-hangsynth156.py",
    "scripts/test-release191.py",
    "scripts/test-assets215.py",
    "scripts/test-tmpimage224.py",
    "scripts/test-status172.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH205-AUDIT.md",
    "HEALTH204-AUDIT.md",
    "PUSH265-AUDIT.md",
    "PUSH266-AUDIT.md",
    "SHAFIX87-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS39-AUDIT.md",
    "HANGSYNTH156-AUDIT.md",
    "RELEASE191-AUDIT.md",
    "ASSETS215-AUDIT.md",
    "TMPIMAGE224-AUDIT.md",
    "STATUS172-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH206-AUDIT.md"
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
