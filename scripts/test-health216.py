#!/usr/bin/env python3
"""HEALTH216 harness. Stdlib only, text tokens only.

default   validate HEALTH216-AUDIT.md counts/HEAD/harness names.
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
    "303e82028936ecff8c1f0aa0588822cfece1d4ce",
    "6fcbe888d16a76a77953317f0918697dbc47a608",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push275.py, scripts/test-photorec39.py, scripts/test-hangsynth162.py, scripts/test-assets225.py, scripts/test-tmpimage237.py, scripts/test-status179.py",
    "PASS10/ABSENT2",
    "PASS6/ABSENT6",
    "PASS10/FAIL-STATE0/ABSENT2-push274,push275",
    "PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce",
    "HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push275.py absent at turn",
    "ABSENT-SKIP scripts/test-photorec39.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth162.py absent at turn",
    "ABSENT-SKIP scripts/test-assets225.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage237.py absent at turn",
    "ABSENT-SKIP scripts/test-status179.py absent at turn",
    "seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 4->3 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS179/RELEASE200/HANGSYNTH162/ASSETS225/TMPIMAGE237/PHOTOREC39/PUSH274",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health215.py",
    "scripts/test-health214.py",
    "scripts/test-push274.py",
    "scripts/test-push275.py",
    "scripts/test-shafix89.py",
    "scripts/test-photorec39.py",
    "scripts/test-hangsynth162.py",
    "scripts/test-release200.py",
    "scripts/test-assets225.py",
    "scripts/test-tmpimage237.py",
    "scripts/test-status179.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH215-AUDIT.md",
    "HEALTH214-AUDIT.md",
    "PUSH274-AUDIT.md",
    "PUSH275-AUDIT.md",
    "SHAFIX89-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHOTOREC39-AUDIT.md",
    "HANGSYNTH162-AUDIT.md",
    "RELEASE200-AUDIT.md",
    "ASSETS225-AUDIT.md",
    "TMPIMAGE237-AUDIT.md",
    "STATUS179-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH216-AUDIT.md"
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
