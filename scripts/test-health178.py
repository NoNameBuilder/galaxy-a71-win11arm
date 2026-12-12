#!/usr/bin/env python3
"""HEALTH178 harness. Stdlib only, text tokens only.

default   validate HEALTH178-AUDIT.md counts/HEAD/harness names.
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
    "d9d4d043dd335c2238209c6cd0811a5a7e02c3ca",
    "922e45fc4ac9995de5bff6fe60388457b6404590",
    "7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f",
    "a3078cf82f89862211c657b8a780f5773d711774",
    "9f6aa7f446d6d734eb48143b6feb99d0d99c5a52",
    "106f87e2628c54c5cf884cc8444c5c431adb8d8d",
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
    "ABSENT harnesses (6): scripts/test-push241.py, scripts/test-push242.py, scripts/test-stockready35.py, scripts/test-hangsynth136.py, scripts/test-tmpimage191.py, scripts/test-status148.py",
    "PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147",
    "PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148",
    "PASS5/FAIL-STATE0/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147",
    "PASS6/FAIL-STATE0/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push241.py absent at turn",
    "ABSENT-SKIP scripts/test-push242.py absent at turn",
    "ABSENT-SKIP scripts/test-stockready35.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth136.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage191.py absent at turn",
    "ABSENT-SKIP scripts/test-status148.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 5->3 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health177.py",
    "scripts/test-health176.py",
    "scripts/test-push241.py",
    "scripts/test-push242.py",
    "scripts/test-shafix83.py",
    "scripts/test-stockready35.py",
    "scripts/test-hangsynth136.py",
    "scripts/test-release160.py",
    "scripts/test-assets184.py",
    "scripts/test-tmpimage191.py",
    "scripts/test-status148.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH177-AUDIT.md",
    "HEALTH176-AUDIT.md",
    "PUSH241-AUDIT.md",
    "PUSH242-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "STOCKREADY35-AUDIT.md",
    "HANGSYNTH136-AUDIT.md",
    "RELEASE160-AUDIT.md",
    "ASSETS184-AUDIT.md",
    "TMPIMAGE191-AUDIT.md",
    "STATUS148-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-health175.py",
    "scripts/test-phoneready32.py",
    "PHONEREADY32-AUDIT.md",
    "scripts/test-hangsynth135.py",
    "HANGSYNTH135-AUDIT.md",
    "scripts/test-release159.py",
    "scripts/test-assets183.py",
    "scripts/test-tmpimage190.py",
    "TMPIMAGE190-AUDIT.md",
    "scripts/test-status147.py",
    "STATUS147-AUDIT.md",
    "scripts/test-push240.py",
    "PUSH240-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH178-AUDIT.md"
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
