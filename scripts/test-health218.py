#!/usr/bin/env python3
"""HEALTH218 harness. Stdlib only, text tokens only.

default   validate HEALTH218-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "b87a07d649c86db12d5c660d68a6fdccafe02101",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push276.py, scripts/test-hangsynth163.py, scripts/test-assets227.py, scripts/test-status180.py",
    "PASS6/ABSENT6",
    "PASS8/ABSENT4",
    "PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180",
    "PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=b87a07d649c86db12d5c660d68a6fdccafe02101 HEAD=b87a07d649c86db12d5c660d68a6fdccafe02101 COMMIT=b87a07d649c86db12d5c660d68a6fdccafe02101",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "OVERALL PASS (0 fail)",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push276.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth163.py absent at turn",
    "ABSENT-SKIP scripts/test-assets227.py absent at turn",
    "ABSENT-SKIP scripts/test-status180.py absent at turn",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "STATUS180/RELEASE201/HANGSYNTH163/ASSETS227/TMPIMAGE238/STOCKREADY44/PUSH275",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health217.py",
    "scripts/test-health216.py",
    "scripts/test-push275.py",
    "scripts/test-push276.py",
    "scripts/test-shafix89.py",
    "scripts/test-stockready44.py",
    "scripts/test-hangsynth163.py",
    "scripts/test-release201.py",
    "scripts/test-assets227.py",
    "scripts/test-tmpimage238.py",
    "scripts/test-status180.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH217-AUDIT.md",
    "HEALTH216-AUDIT.md",
    "PUSH275-AUDIT.md",
    "PUSH276-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKREADY44-AUDIT.md",
    "HANGSYNTH163-AUDIT.md",
    "RELEASE201-AUDIT.md",
    "ASSETS227-AUDIT.md",
    "TMPIMAGE238-AUDIT.md",
    "STATUS180-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH218-AUDIT.md"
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
