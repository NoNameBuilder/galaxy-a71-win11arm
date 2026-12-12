#!/usr/bin/env python3
"""HEALTH215 harness. Stdlib only, text tokens only.

default   validate HEALTH215-AUDIT.md counts/HEAD/harness names.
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
    "6fcbe888d16a76a77953317f0918697dbc47a608",
    "665422da681519d4ce2d3dd39496efdf21e08213",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push274.py, scripts/test-push275.py",
    "PASS4/ABSENT8",
    "PASS10/ABSENT2",
    "PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178",
    "PASS10/FAIL-STATE0/ABSENT2-push274,push275",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 61 checks",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push274.py absent at turn",
    "ABSENT-SKIP scripts/test-push275.py absent at turn",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 4->3 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS178/RELEASE199/HANGSYNTH161/ASSETS223/TMPIMAGE235/PITGATE38/PUSH274",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health214.py",
    "scripts/test-health213.py",
    "scripts/test-push274.py",
    "scripts/test-push275.py",
    "scripts/test-shafix89.py",
    "scripts/test-pitgate38.py",
    "scripts/test-hangsynth161.py",
    "scripts/test-release199.py",
    "scripts/test-assets223.py",
    "scripts/test-tmpimage235.py",
    "scripts/test-status178.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH214-AUDIT.md",
    "HEALTH213-AUDIT.md",
    "PUSH274-AUDIT.md",
    "PUSH275-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PITGATE38-AUDIT.md",
    "HANGSYNTH161-AUDIT.md",
    "RELEASE199-AUDIT.md",
    "ASSETS223-AUDIT.md",
    "TMPIMAGE235-AUDIT.md",
    "STATUS178-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH215-AUDIT.md"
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
