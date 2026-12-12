#!/usr/bin/env python3
"""HEALTH166 harness. Stdlib only, text tokens only.

default   validate HEALTH166-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 7",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "67187280a58b5349dda8b4e67b6e7c73b024ab10",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b",
    "178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "74dc6b17baab25dfb168ef098eaaa00c2b8c5807",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-hangsynth126.py",
    "FAIL-STATE harnesses (1): scripts/test-hangsynth126.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push229.py, scripts/test-assets168.py, scripts/test-tmpimage175.py, scripts/test-status138.py",
    "PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2",
    "PASS7/FAIL-STATE1-hangsynth126/ABSENT4-push229,assets168,tmpimage175,status138",
    "PASS7/ABSENT4-push229,assets168,tmpimage175,status138",
    "PASS9/ABSENT2-push228,hangsynth125",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "PASS remote-eq-HEAD remote=67187280a58b5349dda8b4e67b6e7c73b024ab10 HEAD=67187280a58b5349dda8b4e67b6e7c73b024ab10 COMMIT=67187280a58b5349dda8b4e67b6e7c73b024ab10",
    "RESULT PASS",
    "TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']",
    "MISSING token: version folded PITGATE26",
    "MISSING token: acpi/RELEASE145-AUDIT.md",
    "RESULT FAIL",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push229.py absent at turn",
    "ABSENT-SKIP scripts/test-assets168.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage175.py absent at turn",
    "ABSENT-SKIP scripts/test-status138.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight audit-tail, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 9->7 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health165.py",
    "scripts/test-health164.py",
    "scripts/test-push228.py",
    "scripts/test-push229.py",
    "scripts/test-shafix81.py",
    "scripts/test-stockready32.py",
    "scripts/test-hangsynth126.py",
    "scripts/test-release146.py",
    "scripts/test-assets168.py",
    "scripts/test-tmpimage175.py",
    "scripts/test-status138.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH165-AUDIT.md",
    "HEALTH164-AUDIT.md",
    "PUSH228-AUDIT.md",
    "PUSH229-AUDIT.md",
    "SHAFIX81-AUDIT.md",
    "STOCKREADY32-AUDIT.md",
    "scripts/test-stockready32.py",
    "HANGSYNTH126-AUDIT.md",
    "RELEASE146-AUDIT.md",
    "ASSETS168-AUDIT.md",
    "TMPIMAGE175-AUDIT.md",
    "STATUS138-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "ASSETS166-AUDIT.md",
    "scripts/test-assets166.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH166-AUDIT.md"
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
