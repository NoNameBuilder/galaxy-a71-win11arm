#!/usr/bin/env python3
"""HEALTH168 harness. Stdlib only, text tokens only.

default   validate HEALTH168-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "0c07af97866a1133a8acaa23a5c8ae37c56579ac",
    "abaa5edc9a314386a75e4422dfe3fca5ed8b737c",
    "fb043f043a1b461c2142c02deaaffe4ab57be320",
    "67187280a58b5349dda8b4e67b6e7c73b024ab10",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b",
    "178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-status140.py",
    "FAIL-STATE harnesses (1): scripts/test-status140.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push232.py, scripts/test-push233.py, scripts/test-devsess30.py",
    "PASS9/FAIL-STATE0/ABSENT3-push231,assets170,status139",
    "PASS8/FAIL-STATE1-status140/ABSENT3-push232,push233,devsess30",
    "PASS8/ABSENT3-push232,push233,devsess30",
    "PASS9/ABSENT3-push231,assets170,status139",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "RESULT FAIL (50 fails)",
    "FAIL audit token missing: 'RUNBOOK-CURRENT'",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS hangsynth128: chain PASS-L5",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push232.py absent at turn",
    "ABSENT-SKIP scripts/test-push233.py absent at turn",
    "ABSENT-SKIP scripts/test-devsess30.py absent at turn",
    "rc0x2 TRANSIENT-RACE audit-tail, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health167.py",
    "scripts/test-health166.py",
    "scripts/test-push232.py",
    "scripts/test-push233.py",
    "scripts/test-shafix82.py",
    "scripts/test-devsess30.py",
    "scripts/test-hangsynth128.py",
    "scripts/test-release148.py",
    "scripts/test-assets171.py",
    "scripts/test-tmpimage179.py",
    "scripts/test-status140.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH167-AUDIT.md",
    "HEALTH166-AUDIT.md",
    "PUSH232-AUDIT.md",
    "PUSH233-AUDIT.md",
    "SHAFIX82-AUDIT.md",
    "DEVSESS30-AUDIT.md",
    "HANGSYNTH128-AUDIT.md",
    "RELEASE148-AUDIT.md",
    "ASSETS171-AUDIT.md",
    "TMPIMAGE179-AUDIT.md",
    "STATUS140-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "STOCKSESS30-AUDIT.md",
    "scripts/test-stocksess30.py",
    "scripts/test-hangsynth127.py",
    "scripts/test-push231.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH168-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->6 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
