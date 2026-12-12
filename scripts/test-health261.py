#!/usr/bin/env python3
"""HEALTH261 harness. Stdlib only, text tokens only.

default   validate HEALTH261-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL: 0",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push304.py, scripts/test-push305.py, scripts/test-hangsynth192.py, scripts/test-assets270.py",
    "PASS harnesses (8): scripts/test-health260.py, scripts/test-health259.py, scripts/test-shafix99.py, scripts/test-photorec49.py, scripts/test-release245.py, scripts/test-tmpimage283.py, scripts/test-status205.py, scripts/test-safety1.py",
    "PASS7 FAIL0 ABSENT5",
    "PASS8 FAIL0 ABSENT4",
    "PASS7/FAIL0/ABSENT5",
    "PASS8/FAIL0/ABSENT4",
    "PASS8/FAIL0/ABSENT4-push304,push305,hangsynth192,assets270",
    "PASS7/FAIL0/ABSENT5-push304,devsess51,hangsynth192,assets269,status205",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH260 HEAD c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea stable PASS7/ABSENT5",
    "HEALTH260 HEAD start c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "ok  live hangsynth190 PASS-live rc=0 PASS=True",
    "ok  live release243 PASS-live rc=0 PASS=True",
    "ok  live assets260 PASS-live rc=0 PASS=True",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=86 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS remote-eq-HEAD remote=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea HEAD=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea COMMIT=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "OVERALL PASS (0 fail)",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push304.py absent at turn",
    "ABSENT-SKIP scripts/test-push305.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth192.py absent at turn",
    "ABSENT-SKIP scripts/test-assets270.py absent at turn",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: OUTCOME-CURRENT",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: CHANGED: 0",
    "FAIL MISSING token: UNCHANGED: 7",
    "FAIL MISSING token: 8472 B",
    "FAIL MISSING token: 7047 B",
    "FAIL MISSING token: logs/phase-devsess49-*",
    "RESULT BLOCKED (audit missing)",
    "IndentationError: expected an indented block after 'for' statement on line 29",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS205/RELEASE245/HANGSYNTH192/ASSETS270/TMPIMAGE283/PHOTOREC49/PUSH304",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health260.py",
    "scripts/test-health259.py",
    "scripts/test-push304.py",
    "scripts/test-push305.py",
    "scripts/test-shafix99.py",
    "scripts/test-photorec49.py",
    "scripts/test-hangsynth192.py",
    "scripts/test-release245.py",
    "scripts/test-assets270.py",
    "scripts/test-tmpimage283.py",
    "scripts/test-status205.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH260-AUDIT.md",
    "HEALTH259-AUDIT.md",
    "PUSH304-AUDIT.md",
    "PUSH305-AUDIT.md",
    "SHAFIX99-AUDIT.md",
    "PHOTOREC49-AUDIT.md",
    "HANGSYNTH192-AUDIT.md",
    "RELEASE245-AUDIT.md",
    "ASSETS270-AUDIT.md",
    "TMPIMAGE283-AUDIT.md",
    "STATUS205-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH261-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
