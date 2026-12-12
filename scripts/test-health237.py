#!/usr/bin/env python3
"""HEALTH237 harness. Stdlib only, text tokens only.

default   validate HEALTH237-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "02b8b911b30f575552769d24127ce2cc0b00c618",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-phoneready45.py",
    "FAIL-STATE harnesses (1): scripts/test-phoneready45.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push289.py, scripts/test-push290.py, scripts/test-hangsynth177.py, scripts/test-release219.py, scripts/test-assets246.py",
    "PASS harnesses (6): scripts/test-health236.py, scripts/test-health235.py, scripts/test-shafix93.py, scripts/test-tmpimage256.py, scripts/test-status190.py, scripts/test-safety1.py",
    "PASS5/FAIL0/ABSENT7-push289,push290,photorec43,release218,assets245,tmpimage256,status190",
    "PASS6/FAIL-STATE1/ABSENT5-push289,push290,hangsynth177,release219,assets246",
    "PASS5 FAIL0 ABSENT7",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md",
    "ok  live hangsynth174 PASS-live rc=0 PASS=True",
    "ok  live assets242 PASS-live rc=0 PASS=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push289.py absent at turn",
    "ABSENT-SKIP scripts/test-push290.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth177.py absent at turn",
    "ABSENT-SKIP scripts/test-release219.py absent at turn",
    "ABSENT-SKIP scripts/test-assets246.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS190/RELEASE219/HANGSYNTH177/ASSETS246/TMPIMAGE256/PHONEREADY45/PUSH288",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health236.py",
    "scripts/test-health235.py",
    "scripts/test-push289.py",
    "scripts/test-push290.py",
    "scripts/test-shafix93.py",
    "scripts/test-phoneready45.py",
    "scripts/test-hangsynth177.py",
    "scripts/test-release219.py",
    "scripts/test-assets246.py",
    "scripts/test-tmpimage256.py",
    "scripts/test-status190.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH236-AUDIT.md",
    "HEALTH235-AUDIT.md",
    "PUSH289-AUDIT.md",
    "PUSH290-AUDIT.md",
    "SHAFIX93-AUDIT.md",
    "PHONEREADY45-AUDIT.md",
    "PHONE-READY.md",
    "HANGSYNTH177-AUDIT.md",
    "RELEASE219-AUDIT.md",
    "ASSETS246-AUDIT.md",
    "TMPIMAGE256-AUDIT.md",
    "STATUS190-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH237-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
