#!/usr/bin/env python3
"""HEALTH160 harness. Stdlib only, text tokens only.

default   validate HEALTH160-AUDIT.md counts/HEAD/harness names.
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
    "e4a84422b318396791844ca5145c050a64f6d06d",
    "48d610439d81755b8c3f5e5fc09e04e59b72aecb",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-hangsynth120.py",
    "FAIL-STATE harnesses (1): scripts/test-hangsynth120.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push222.py, scripts/test-push223.py, scripts/test-release138.py, scripts/test-assets159.py, scripts/test-status132.py",
    "PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132",
    "PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132",
    "PASS8/ABSENT4-push222,hangsynth120,assets158,status132",
    "PASS6/ABSENT5-push222,push223,release138,assets159,status132",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 50 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS 1116/1116",
    "FAIL {name} in audit :: missing {tok!r}",
    "FAIL tmp/{d} PRESENT in audit",
    "TypeError: cannot use 'set' as a set element (unhashable type: 'set')",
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
    "scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern)",
    "rc0x2 TRANSIENT-RACE in-flight-edit, no edits",
    "ABSENT-SKIP scripts/test-push222.py absent at turn",
    "ABSENT-SKIP scripts/test-push223.py absent at turn",
    "ABSENT-SKIP scripts/test-release138.py absent at turn",
    "ABSENT-SKIP scripts/test-assets159.py absent at turn",
    "ABSENT-SKIP scripts/test-status132.py absent at turn",
    "seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped count PASS: 6->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health159.py",
    "scripts/test-health158.py",
    "scripts/test-push222.py",
    "scripts/test-push223.py",
    "scripts/test-shafix78.py",
    "scripts/test-pitgate25.py",
    "scripts/test-hangsynth120.py",
    "scripts/test-release138.py",
    "scripts/test-assets159.py",
    "scripts/test-tmpimage165.py",
    "scripts/test-status132.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH159-AUDIT.md",
    "HEALTH158-AUDIT.md",
    "PUSH222-AUDIT.md",
    "PUSH223-AUDIT.md",
    "SHAFIX78-AUDIT.md",
    "PITGATE25-AUDIT.md",
    "HANGSYNTH120-AUDIT.md",
    "RELEASE138-AUDIT.md",
    "ASSETS159-AUDIT.md",
    "TMPIMAGE165-AUDIT.md",
    "STATUS132-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "ASSETS155-AUDIT.md",
    "scripts/test-assets155.py",
    "RELEASE137-AUDIT.md",
    "scripts/test-release137.py",
    "ASSETS158-AUDIT.md",
    "scripts/test-assets158.py",
    "TMPIMAGE164-AUDIT.md",
    "scripts/test-tmpimage164.py",
    "PUSH221-AUDIT.md",
    "scripts/test-push221.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH160-AUDIT.md"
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
