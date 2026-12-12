#!/usr/bin/env python3
"""HEALTH181 harness. Stdlib only, text tokens only.

default   validate HEALTH181-AUDIT.md counts/HEAD/harness names.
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
    "d7cae828732e1e0595b637fa171eeadd80a7375a",
    "1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push243.py, scripts/test-push244.py, scripts/test-release162.py, scripts/test-assets187.py, scripts/test-tmpimage193.py",
    "PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149",
    "PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193",
    "PASS7/FAIL-STATE0/ABSENT5-push242,push243,hangsynth137,assets186,status149",
    "PASS7/FAIL-STATE0/ABSENT5-push243,push244,release162,assets187,tmpimage193",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 51 checks",
    "RESULT PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push243.py absent at turn",
    "ABSENT-SKIP scripts/test-push244.py absent at turn",
    "ABSENT-SKIP scripts/test-release162.py absent at turn",
    "ABSENT-SKIP scripts/test-assets187.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage193.py absent at turn",
    "PASS hangsynth137: chain PASS-L5, PITGATE29-carried no-new-fold (PITGATE30 ABSENT, DELTA-ROWS 0) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.",
    "seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped count PASS: 7->3 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health180.py",
    "scripts/test-health179.py",
    "scripts/test-push243.py",
    "scripts/test-push244.py",
    "scripts/test-shafix83.py",
    "scripts/test-pitgate30.py",
    "scripts/test-hangsynth137.py",
    "scripts/test-release162.py",
    "scripts/test-assets187.py",
    "scripts/test-tmpimage193.py",
    "scripts/test-status149.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH180-AUDIT.md",
    "HEALTH179-AUDIT.md",
    "PUSH243-AUDIT.md",
    "PUSH244-AUDIT.md",
    "SHAFIX83-AUDIT.md",
    "PITGATE30-AUDIT.md",
    "HANGSYNTH137-AUDIT.md",
    "RELEASE162-AUDIT.md",
    "ASSETS187-AUDIT.md",
    "TMPIMAGE193-AUDIT.md",
    "STATUS149-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "scripts/test-push242.py",
    "PUSH242-AUDIT.md",
    "scripts/test-health178.py",
    "scripts/test-hangsynth136.py",
    "scripts/test-assets186.py",
    "scripts/test-status148.py",
    "scripts/test-release161.py",
    "scripts/test-tmpimage192.py",
    "scripts/test-stocksess33.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH181-AUDIT.md"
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
