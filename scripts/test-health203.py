#!/usr/bin/env python3
"""HEALTH203 harness. Stdlib only, text tokens only.

default   validate HEALTH203-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "c2f0b33ff3276807a9fe69e0d1c612009b6a37a1",
    "0a1a50d0490fe816f3232a587f84af70e4927d56",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push262.py, scripts/test-push263.py, scripts/test-devsess38.py, scripts/test-hangsynth154.py, scripts/test-assets211.py, scripts/test-status170.py",
    "PASS11/ABSENT1-push262",
    "PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live status167 PASS-live rc=0 PASS=True",
    "PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push262.py absent at turn",
    "ABSENT-SKIP scripts/test-push263.py absent at turn",
    "ABSENT-SKIP scripts/test-devsess38.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth154.py absent at turn",
    "ABSENT-SKIP scripts/test-assets211.py absent at turn",
    "ABSENT-SKIP scripts/test-status170.py absent at turn",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 11->3 rejected",
    "ok   seed: flipped count PASS: 8->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS170/RELEASE188/HANGSYNTH154/ASSETS211/TMPIMAGE220/DEVSESS38/PUSH262",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health202.py",
    "scripts/test-health201.py",
    "scripts/test-push262.py",
    "scripts/test-push263.py",
    "scripts/test-shafix86.py",
    "scripts/test-devsess38.py",
    "scripts/test-hangsynth154.py",
    "scripts/test-release188.py",
    "scripts/test-assets211.py",
    "scripts/test-tmpimage220.py",
    "scripts/test-status170.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH202-AUDIT.md",
    "HEALTH201-AUDIT.md",
    "PUSH262-AUDIT.md",
    "PUSH263-AUDIT.md",
    "SHAFIX86-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS38-AUDIT.md",
    "HANGSYNTH154-AUDIT.md",
    "RELEASE188-AUDIT.md",
    "ASSETS211-AUDIT.md",
    "TMPIMAGE220-AUDIT.md",
    "STATUS170-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "scripts/test-health200.py",
    "scripts/test-push261.py",
    "scripts/test-stockready40.py",
    "scripts/test-stocksess38.py",
    "scripts/test-hangsynth153.py",
    "scripts/test-release187.py",
    "scripts/test-assets210.py",
    "scripts/test-tmpimage219.py",
    "scripts/test-status169.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH203-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
