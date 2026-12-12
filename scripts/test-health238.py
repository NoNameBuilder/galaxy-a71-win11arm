#!/usr/bin/env python3
"""HEALTH238 harness. Stdlib only, text tokens only.

default   validate HEALTH238-AUDIT.md counts/HEAD/harness names.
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
    "efb36023bb45727d245b83479d39736c3a5250cd",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push290.py, scripts/test-stocksess47.py, scripts/test-hangsynth178.py, scripts/test-assets247.py, scripts/test-status191.py",
    "PASS harnesses (7): scripts/test-health237.py, scripts/test-health236.py, scripts/test-push289.py, scripts/test-shafix94.py, scripts/test-release220.py, scripts/test-tmpimage257.py, scripts/test-safety1.py",
    "PASS6 FAIL1 phoneready45 ABSENT5",
    "PASS7/FAIL0/ABSENT5-push290,stocksess47,hangsynth178,assets247,status191",
    "PASS7 FAIL0 ABSENT5",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH237 phoneready45 FAIL TRANSIENT-RACE per SHAFIX94 rc0 now",
    "BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md",
    "ok  live phoneready45 PASS-live rc=0 PASS=True",
    "PASS remote-eq-HEAD remote=efb36023bb45727d245b83479d39736c3a5250cd HEAD=efb36023bb45727d245b83479d39736c3a5250cd",
    "OVERALL PASS (0 fail)",
    "RESULT passes=209 fails=0 scratch_absent=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push290.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess47.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth178.py absent at turn",
    "ABSENT-SKIP scripts/test-assets247.py absent at turn",
    "ABSENT-SKIP scripts/test-status191.py absent at turn",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS191/RELEASE220/HANGSYNTH178/ASSETS247/TMPIMAGE257/STOCKSESS47/PUSH289",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health237.py",
    "scripts/test-health236.py",
    "scripts/test-push289.py",
    "scripts/test-push290.py",
    "scripts/test-shafix94.py",
    "scripts/test-stocksess47.py",
    "scripts/test-hangsynth178.py",
    "scripts/test-release220.py",
    "scripts/test-assets247.py",
    "scripts/test-tmpimage257.py",
    "scripts/test-status191.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH237-AUDIT.md",
    "HEALTH236-AUDIT.md",
    "PUSH289-AUDIT.md",
    "PUSH290-AUDIT.md",
    "SHAFIX94-AUDIT.md",
    "STOCKSESS47-AUDIT.md",
    "HANGSYNTH178-AUDIT.md",
    "RELEASE220-AUDIT.md",
    "ASSETS247-AUDIT.md",
    "TMPIMAGE257-AUDIT.md",
    "STATUS191-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH238-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
