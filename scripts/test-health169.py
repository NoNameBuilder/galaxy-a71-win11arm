#!/usr/bin/env python3
"""HEALTH169 harness. Stdlib only, text tokens only.

default   validate HEALTH169-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "2e7d736edfa59509ec5025d7c664f8d6a2c4f77f",
    "a2aa749d164da4df6faaab91f65fe6ef3becaf55",
    "0c07af97866a1133a8acaa23a5c8ae37c56579ac",
    "abaa5edc9a314386a75e4422dfe3fca5ed8b737c",
    "fb043f043a1b461c2142c02deaaffe4ab57be320",
    "67187280a58b5349dda8b4e67b6e7c73b024ab10",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b",
    "178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push234.py, scripts/test-hangsynth129.py, scripts/test-status141.py",
    "PASS8/FAIL-STATE1-status140/ABSENT3-push232,push233,devsess30",
    "PASS9/FAIL-STATE0/ABSENT3-push234,hangsynth129,status141",
    "PASS9/ABSENT3-push234,hangsynth129,status141",
    "PASS8/ABSENT3-push232,push233,devsess30",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "RESULT passes=145 fails=0 scratch_absent=True",
    "OVERALL PASS (0 fail)",
    "PASS remote-eq-HEAD",
    "PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 27 STALE_CANDIDATE_COUNT 0 1366644356",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push234.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth129.py absent at turn",
    "ABSENT-SKIP scripts/test-status141.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health168.py",
    "scripts/test-health167.py",
    "scripts/test-push233.py",
    "scripts/test-push234.py",
    "scripts/test-shafix83.py",
    "scripts/test-phoneready30.py",
    "scripts/test-hangsynth129.py",
    "scripts/test-release150.py",
    "scripts/test-assets173.py",
    "scripts/test-tmpimage181.py",
    "scripts/test-status141.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH168-AUDIT.md",
    "HEALTH167-AUDIT.md",
    "PUSH233-AUDIT.md",
    "PUSH234-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PHONEREADY30-AUDIT.md",
    "HANGSYNTH129-AUDIT.md",
    "RELEASE150-AUDIT.md",
    "ASSETS173-AUDIT.md",
    "TMPIMAGE181-AUDIT.md",
    "STATUS141-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-shafix82.py",
    "scripts/test-devsess30.py",
    "scripts/test-status140.py",
    "scripts/test-hangsynth128.py",
    "scripts/test-release148.py",
    "scripts/test-assets171.py",
    "scripts/test-tmpimage179.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH169-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
