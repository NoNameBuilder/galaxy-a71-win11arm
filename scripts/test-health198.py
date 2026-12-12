#!/usr/bin/env python3
"""HEALTH198 harness. Stdlib only, text tokens only.

default   validate HEALTH198-AUDIT.md counts/HEAD/harness names.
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
    "284f6d29fdc953532a21600ef5806147f109bac4",
    "602e99cc7348bc19f929ecffda51e51e50c3ee0b",
    "627871049c702d252f444767e810e6df7c1eb1ca",
    "f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2",
    "8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4",
    "8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "43511cb63f493157bea60e95539d6c957073e8ad",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-hangsynth149.py",
    "FAIL-STATE harnesses (1): scripts/test-hangsynth149.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push258.py, scripts/test-push259.py, scripts/test-pitgate34.py, scripts/test-release182.py, scripts/test-tmpimage214.py",
    "PASS9/ABSENT3-push257,push258,assets205",
    "PASS6/ABSENT5-push258,push259,pitgate34,release182,tmpimage214",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4; actual start governs",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "ok    live release174 PASS-live rc=0 RESULT PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    " - MISSING token: DEVSESS36-carried",
    " - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148",
    " - MISSING token: RELEASE179-snapshot",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push258.py absent at turn",
    "ABSENT-SKIP scripts/test-push259.py absent at turn",
    "ABSENT-SKIP scripts/test-pitgate34.py absent at turn",
    "ABSENT-SKIP scripts/test-release182.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage214.py absent at turn",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 9->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS164/RELEASE182/HANGSYNTH149/ASSETS205/TMPIMAGE214/PITGATE34/PUSH257",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health197.py",
    "scripts/test-health196.py",
    "scripts/test-push258.py",
    "scripts/test-push259.py",
    "scripts/test-shafix84.py",
    "scripts/test-pitgate34.py",
    "scripts/test-hangsynth149.py",
    "scripts/test-release182.py",
    "scripts/test-assets205.py",
    "scripts/test-tmpimage214.py",
    "scripts/test-status164.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH197-AUDIT.md",
    "HEALTH196-AUDIT.md",
    "PUSH257-AUDIT.md",
    "PUSH258-AUDIT.md",
    "PUSH259-AUDIT.md",
    "SHAFIX84-AUDIT.md",
    "PITGATE34-AUDIT.md",
    "HANGSYNTH149-AUDIT.md",
    "RELEASE182-AUDIT.md",
    "ASSETS205-AUDIT.md",
    "TMPIMAGE214-AUDIT.md",
    "STATUS164-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push257.py",
    "scripts/test-hangsynth148.py",
    "scripts/test-release181.py",
    "scripts/test-tmpimage212.py",
    "scripts/test-status163.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH198-AUDIT.md"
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
