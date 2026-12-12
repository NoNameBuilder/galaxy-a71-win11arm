#!/usr/bin/env python3
"""HEALTH209 harness. Stdlib only, text tokens only.

default   validate HEALTH209-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "264f7b626ea32d810e3d61b95503499060a5b7e9",
    "5f90a4accbfacb0f80ce26c36d89a0763f912228",
    "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b",
    "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-release195.py, scripts/test-status174.py",
    "FAIL-STATE harnesses (2): scripts/test-release195.py, scripts/test-status174.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push269.py, scripts/test-push270.py, scripts/test-assets218.py, scripts/test-tmpimage229.py",
    "PASS6 FAIL-STATE1 release193 ABSENT5",
    "PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173",
    "PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b",
    "HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release193 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT FAIL: 12 checks failed",
    "RESULT FAIL (16 fails)",
    "FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present",
    "FAIL  token '5f90a4a' present",
    "FAIL  token '30265 B 163 lines' present",
    "FAIL  token '11744 B 143 lines' present",
    "FAIL  token '51137 B 471 lines' present",
    "FAIL  token 'PHONEREADY39-AUDIT.md' present",
    "FAIL  token 'HEALTH208' present",
    "FAIL  token 'SHAFIX88' present",
    "FAIL  token 'test-release193.py' present",
    "FAIL  token 'FAIL-STATE' present",
    "FAIL  token 'TRANSIENT-RACE' present",
    "FAIL  token 'PHONEREADY39' present",
    "FAIL audit token missing: 'scripts/test-release190.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth155.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth154.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth151.py'",
    "FAIL audit token missing: 'scripts/test-stockready40.py'",
    "FAIL audit token missing: 'scripts/test-push264.py'",
    "FAIL audit token missing: '55272'",
    "FAIL audit token missing: '30370'",
    "FAIL audit token missing: '16023'",
    "FAIL audit token missing: '52336'",
    "FAIL audit token missing: '11111'",
    "FAIL audit token missing: '115591'",
    "FAIL audit token missing: '37231'",
    "FAIL audit token missing: '10266'",
    "FAIL audit token missing: '9827'",
    "FAIL audit token missing: '144'",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push269.py absent at turn",
    "ABSENT-SKIP scripts/test-push270.py absent at turn",
    "ABSENT-SKIP scripts/test-assets218.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage229.py absent at turn",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS174/RELEASE195/HANGSYNTH158/ASSETS218/TMPIMAGE229/STOCKSESS40/PUSH269",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health208.py",
    "scripts/test-health207.py",
    "scripts/test-push269.py",
    "scripts/test-push270.py",
    "scripts/test-shafix88.py",
    "scripts/test-stocksess40.py",
    "scripts/test-hangsynth158.py",
    "scripts/test-release195.py",
    "scripts/test-assets218.py",
    "scripts/test-tmpimage229.py",
    "scripts/test-status174.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH208-AUDIT.md",
    "HEALTH207-AUDIT.md",
    "PUSH269-AUDIT.md",
    "PUSH270-AUDIT.md",
    "SHAFIX88-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS40-AUDIT.md",
    "HANGSYNTH158-AUDIT.md",
    "RELEASE195-AUDIT.md",
    "ASSETS218-AUDIT.md",
    "TMPIMAGE229-AUDIT.md",
    "STATUS174-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH209-AUDIT.md"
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
