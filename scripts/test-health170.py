#!/usr/bin/env python3
"""HEALTH170 harness. Stdlib only, text tokens only.

default   validate HEALTH170-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT harnesses (6): scripts/test-push235.py, scripts/test-push236.py, scripts/test-stocksess31.py, scripts/test-hangsynth130.py, scripts/test-release152.py, scripts/test-status142.py",
    "PASS9/ABSENT3-push234,hangsynth129,status141",
    "PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142",
    "PASS6/FAIL-STATE0/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142",
    "PASS9/FAIL-STATE0/ABSENT3-push234,hangsynth129,status141",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push235.py absent at turn",
    "ABSENT-SKIP scripts/test-push236.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess31.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth130.py absent at turn",
    "ABSENT-SKIP scripts/test-release152.py absent at turn",
    "ABSENT-SKIP scripts/test-status142.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health169.py",
    "scripts/test-health168.py",
    "scripts/test-push235.py",
    "scripts/test-push236.py",
    "scripts/test-shafix83.py",
    "scripts/test-stocksess31.py",
    "scripts/test-hangsynth130.py",
    "scripts/test-release152.py",
    "scripts/test-assets174.py",
    "scripts/test-tmpimage182.py",
    "scripts/test-status142.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH169-AUDIT.md",
    "HEALTH168-AUDIT.md",
    "PUSH235-AUDIT.md",
    "PUSH236-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "STOCKSESS31-AUDIT.md",
    "HANGSYNTH130-AUDIT.md",
    "RELEASE152-AUDIT.md",
    "ASSETS174-AUDIT.md",
    "TMPIMAGE182-AUDIT.md",
    "STATUS142-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-health167.py",
    "scripts/test-push233.py",
    "scripts/test-push234.py",
    "scripts/test-phoneready30.py",
    "scripts/test-hangsynth129.py",
    "scripts/test-release150.py",
    "scripts/test-assets173.py",
    "scripts/test-tmpimage181.py",
    "scripts/test-status141.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH170-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
