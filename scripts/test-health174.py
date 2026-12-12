#!/usr/bin/env python3
"""HEALTH174 harness. Stdlib only, text tokens only.

default   validate HEALTH174-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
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
    "ABSENT harnesses (5): scripts/test-push238.py, scripts/test-push239.py, scripts/test-hangsynth133.py, scripts/test-tmpimage187.py, scripts/test-status145.py",
    "PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132",
    "PASS7/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145",
    "PASS7/FAIL-STATE0/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145",
    "PASS8/FAIL-STATE0/ABSENT4-push237,push238,phoneready31,hangsynth132",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push238.py absent at turn",
    "ABSENT-SKIP scripts/test-push239.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth133.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage187.py absent at turn",
    "ABSENT-SKIP scripts/test-status145.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 10->8 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "PASS",
    "scripts/test-health173.py",
    "scripts/test-health172.py",
    "scripts/test-push238.py",
    "scripts/test-push239.py",
    "scripts/test-shafix83.py",
    "scripts/test-stockready34.py",
    "scripts/test-hangsynth133.py",
    "scripts/test-release156.py",
    "scripts/test-assets179.py",
    "scripts/test-tmpimage187.py",
    "scripts/test-status145.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH173-AUDIT.md",
    "HEALTH172-AUDIT.md",
    "PUSH238-AUDIT.md",
    "PUSH239-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "STOCKREADY34-AUDIT.md",
    "HANGSYNTH133-AUDIT.md",
    "RELEASE156-AUDIT.md",
    "ASSETS179-AUDIT.md",
    "TMPIMAGE187-AUDIT.md",
    "STATUS145-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-health171.py",
    "scripts/test-phoneready31.py",
    "scripts/test-hangsynth132.py",
    "scripts/test-release155.py",
    "scripts/test-assets178.py",
    "scripts/test-tmpimage185.py",
    "scripts/test-status144.py",
    "scripts/test-push237.py",
    "PUSH237-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH174-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 5")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->5 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
