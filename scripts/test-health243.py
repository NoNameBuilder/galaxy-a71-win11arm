#!/usr/bin/env python3
"""HEALTH243 harness. Stdlib only, text tokens only.

default   validate HEALTH243-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL: 1",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-status194.py",
    "FAIL-STATE harnesses (1): scripts/test-status194.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push292.py, scripts/test-push293.py, scripts/test-hangsynth180.py, scripts/test-tmpimage264.py",
    "PASS harnesses (7): scripts/test-health242.py, scripts/test-health241.py, scripts/test-shafix95.py, scripts/test-pitgate44.py, scripts/test-release225.py, scripts/test-assets252.py, scripts/test-safety1.py",
    "PASS7 FAIL0 ABSENT5",
    "PASS7 FAIL1 ABSENT4",
    "PASS7/FAIL1/ABSENT4-push292,push293,hangsynth180,tmpimage264",
    "PASS7/FAIL0/ABSENT5-push292,push293,hangsynth180,tmpimage263,status194",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH242 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5→1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 PASS7/FAIL0/ABSENT5",
    "HEALTH242 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 stable PASS7/ABSENT5",
    "ok  live hangsynth178 PASS-live rc=0 PASS=True",
    "ok  live status192 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 62 checks",
    "BOOT-SIZE-NOT-FOUND",
    "RESULT PASS",
    "RESULT FAIL: 9 checks failed",
    "FAIL audit token missing: 'RUNBOOK-CURRENT'",
    "FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'",
    "FAIL audit token missing: 'tmp/phase-push290'",
    "RESULT FAIL (3 fails)",
    "FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "FAIL MISSING token: out/Mu-a71-boot12-fd12.img",
    "FAIL MISSING token: MemoryProtectionSupport.c(529)",
    "FAIL MISSING token: Gcd.c(2791)",
    "FAIL audit token missing: 'scripts/test-phoneready45.py'",
    "FAIL audit token missing: 'scripts/test-push287.py'",
    "FAIL audit token missing: 'scripts/test-tmpimage258.py'",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push292.py absent at turn",
    "ABSENT-SKIP scripts/test-push293.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth180.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage264.py absent at turn",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS194/RELEASE225/HANGSYNTH180/ASSETS252/TMPIMAGE264/PITGATE44/PUSH292",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health242.py",
    "scripts/test-health241.py",
    "scripts/test-push292.py",
    "scripts/test-push293.py",
    "scripts/test-shafix95.py",
    "scripts/test-pitgate44.py",
    "scripts/test-hangsynth180.py",
    "scripts/test-release225.py",
    "scripts/test-assets252.py",
    "scripts/test-tmpimage264.py",
    "scripts/test-status194.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH242-AUDIT.md",
    "HEALTH241-AUDIT.md",
    "PUSH292-AUDIT.md",
    "PUSH293-AUDIT.md",
    "SHAFIX95-AUDIT.md",
    "PITGATE44-AUDIT.md",
    "HANGSYNTH180-AUDIT.md",
    "RELEASE225-AUDIT.md",
    "ASSETS252-AUDIT.md",
    "TMPIMAGE264-AUDIT.md",
    "STATUS194-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH243-AUDIT.md"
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
