#!/usr/bin/env python3
"""HEALTH255 harness. Stdlib only, text tokens only.

default   validate HEALTH255-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL: 0",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 12",
    "5a9f9a653b970576cb4b732a6039686bdcc1090d",
    "22f5a8287764be60913a0e1199ef5286bfdf9cb9",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push300.py, scripts/test-push301.py, scripts/test-stocksess51.py, scripts/test-assets264.py, scripts/test-status202.py",
    "PASS harnesses (6): scripts/test-health254.py, scripts/test-shafix98.py, scripts/test-hangsynth187.py, scripts/test-release239.py, scripts/test-tmpimage277.py, scripts/test-safety1.py",
    "PASS8 FAIL0 ABSENT4",
    "PASS6 FAIL0 ABSENT5",
    "PASS8/FAIL0/ABSENT4",
    "PASS6/FAIL0/ABSENT5",
    "PASS6/FAIL0/ABSENT5-push300,push301,stocksess51,assets264,status202",
    "PASS8/FAIL0/ABSENT4-push300,push301,hangsynth187,assets263",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH254 HEAD 5a9f9a653b970576cb4b732a6039686bdcc1090d stable PASS8/FAIL0/ABSENT4",
    "ok  live assets260 PASS-live rc=0 PASS=True",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push300.py absent at turn",
    "ABSENT-SKIP scripts/test-push301.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess51.py absent at turn",
    "ABSENT-SKIP scripts/test-assets264.py absent at turn",
    "ABSENT-SKIP scripts/test-status202.py absent at turn",
    "IndentationError: expected an indented block after 'for' statement on line 29",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS202/RELEASE239/HANGSYNTH187/ASSETS264/TMPIMAGE277/STOCKSESS51/PUSH300",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health254.py",
    "scripts/test-push300.py",
    "scripts/test-push301.py",
    "scripts/test-shafix98.py",
    "scripts/test-stocksess51.py",
    "scripts/test-hangsynth187.py",
    "scripts/test-release239.py",
    "scripts/test-assets264.py",
    "scripts/test-tmpimage277.py",
    "scripts/test-status202.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH254-AUDIT.md",
    "PUSH300-AUDIT.md",
    "PUSH301-AUDIT.md",
    "SHAFIX98-AUDIT.md",
    "STOCKSESS51-AUDIT.md",
    "HANGSYNTH187-AUDIT.md",
    "RELEASE239-AUDIT.md",
    "ASSETS264-AUDIT.md",
    "TMPIMAGE277-AUDIT.md",
    "STATUS202-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL: 9 checks failed",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH255-AUDIT.md"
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
