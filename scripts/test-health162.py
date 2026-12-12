#!/usr/bin/env python3
"""HEALTH162 harness. Stdlib only, text tokens only.

default   validate HEALTH162-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8",
    "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f",
    "e4a84422b318396791844ca5145c050a64f6d06d",
    "48d610439d81755b8c3f5e5fc09e04e59b72aecb",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push225.py, scripts/test-assets162.py, scripts/test-tmpimage169.py, scripts/test-status134.py",
    "PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133",
    "PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134",
    "PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133",
    "PASS8/ABSENT4-push225,assets162,tmpimage169,status134",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS remote-eq-HEAD remote=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 HEAD=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 COMMIT=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8",
    "PASS hangsynth122: chain PASS-L5, PITGATE25-folded D122-01 (PITGATE26 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern)",
    "rc0x2 TRANSIENT-RACE in-flight-edit, no edits",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "Traceback count: 0",
    "MISSING token: 6457 B",
    "MISSING token: 7574 B",
    "MISSING token: STOCKSESS26-AUDIT.md",
    "MISSING token: test-stocksess26.py",
    "MISSING token: 12145 B",
    "MISSING token: 9574 B",
    "MISSING token: 4025 B",
    "MISSING token: PITGATE22-AUDIT.md",
    "MISSING token: test-pitgate22.py",
    "MISSING token: RELEASE132-AUDIT.md",
    "MISSING token: RELEASE131-AUDIT.md",
    "MISSING token: RELEASE129-AUDIT.md",
    "ABSENT-SKIP scripts/test-push225.py absent at turn",
    "ABSENT-SKIP scripts/test-assets162.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage169.py absent at turn",
    "ABSENT-SKIP scripts/test-status134.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "PASS",
    "scripts/test-health161.py",
    "scripts/test-health160.py",
    "scripts/test-push224.py",
    "scripts/test-push225.py",
    "scripts/test-shafix79.py",
    "scripts/test-stockready31.py",
    "scripts/test-hangsynth122.py",
    "scripts/test-release141.py",
    "scripts/test-assets162.py",
    "scripts/test-tmpimage169.py",
    "scripts/test-status134.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH161-AUDIT.md",
    "HEALTH160-AUDIT.md",
    "PUSH224-AUDIT.md",
    "PUSH225-AUDIT.md",
    "SHAFIX79-AUDIT.md",
    "STOCKREADY31-AUDIT.md",
    "HANGSYNTH122-AUDIT.md",
    "RELEASE141-AUDIT.md",
    "ASSETS162-AUDIT.md",
    "TMPIMAGE169-AUDIT.md",
    "STATUS134-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "HEALTH159-AUDIT.md",
    "scripts/test-health159.py",
    "PUSH223-AUDIT.md",
    "scripts/test-push223.py",
    "PHONEREADY28-AUDIT.md",
    "scripts/test-phoneready28.py",
    "HANGSYNTH120-AUDIT.md",
    "scripts/test-hangsynth120.py",
    "RELEASE140-AUDIT.md",
    "scripts/test-release140.py",
    "ASSETS161-AUDIT.md",
    "scripts/test-assets161.py",
    "TMPIMAGE167-AUDIT.md",
    "scripts/test-tmpimage167.py",
    "STATUS133-AUDIT.md",
    "scripts/test-status133.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH162-AUDIT.md"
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
