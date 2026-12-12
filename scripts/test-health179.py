#!/usr/bin/env python3
"""HEALTH179 harness. Stdlib only, text tokens only.

default   validate HEALTH179-AUDIT.md counts/HEAD/harness names.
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
    "d9d4d043dd335c2238209c6cd0811a5a7e02c3ca",
    "922e45fc4ac9995de5bff6fe60388457b6404590",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push242.py, scripts/test-push243.py, scripts/test-stocksess33.py, scripts/test-release161.py, scripts/test-tmpimage192.py",
    "PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148",
    "PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192",
    "PASS6/FAIL-STATE0/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148",
    "PASS7/FAIL-STATE0/ABSENT5-push242,push243,stocksess33,release161,tmpimage192",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push242.py absent at turn",
    "ABSENT-SKIP scripts/test-push243.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess33.py absent at turn",
    "ABSENT-SKIP scripts/test-release161.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage192.py absent at turn",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 6->3 rejected",
    "ok   seed: flipped count PASS: 5->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health178.py",
    "scripts/test-health177.py",
    "scripts/test-push242.py",
    "scripts/test-push243.py",
    "scripts/test-shafix83.py",
    "scripts/test-stocksess33.py",
    "scripts/test-hangsynth136.py",
    "scripts/test-release161.py",
    "scripts/test-assets185.py",
    "scripts/test-tmpimage192.py",
    "scripts/test-status148.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH178-AUDIT.md",
    "HEALTH177-AUDIT.md",
    "PUSH242-AUDIT.md",
    "PUSH243-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "STOCKSESS33-AUDIT.md",
    "HANGSYNTH136-AUDIT.md",
    "RELEASE161-AUDIT.md",
    "ASSETS185-AUDIT.md",
    "TMPIMAGE192-AUDIT.md",
    "STATUS148-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push241.py",
    "PUSH241-AUDIT.md",
    "scripts/test-stockready35.py",
    "scripts/test-release160.py",
    "scripts/test-assets184.py",
    "scripts/test-tmpimage191.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH179-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 7", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 7->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
