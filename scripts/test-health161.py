#!/usr/bin/env python3
"""HEALTH161 harness. Stdlib only, text tokens only.

default   validate HEALTH161-AUDIT.md counts/HEAD/harness names.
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
    "ABSENT harnesses (5): scripts/test-push224.py, scripts/test-hangsynth122.py, scripts/test-release140.py, scripts/test-assets161.py, scripts/test-status133.py",
    "PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132",
    "PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133",
    "PASS6/FAIL-STATE1-hangsynth120-MISSING/ABSENT5",
    "PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS remote-eq-HEAD remote=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f HEAD=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f COMMIT=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f",
    "RESULT passes=134 fails=0 scratch_absent=True",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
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
    "ABSENT-SKIP scripts/test-push224.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth122.py absent at turn",
    "ABSENT-SKIP scripts/test-release140.py absent at turn",
    "ABSENT-SKIP scripts/test-assets161.py absent at turn",
    "ABSENT-SKIP scripts/test-status133.py absent at turn",
    "seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health160.py",
    "scripts/test-health159.py",
    "scripts/test-push223.py",
    "scripts/test-push224.py",
    "scripts/test-shafix79.py",
    "scripts/test-phoneready28.py",
    "scripts/test-hangsynth122.py",
    "scripts/test-release140.py",
    "scripts/test-assets161.py",
    "scripts/test-tmpimage167.py",
    "scripts/test-status133.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH160-AUDIT.md",
    "HEALTH159-AUDIT.md",
    "PUSH223-AUDIT.md",
    "PUSH224-AUDIT.md",
    "SHAFIX79-AUDIT.md",
    "PHONEREADY28-AUDIT.md",
    "HANGSYNTH122-AUDIT.md",
    "RELEASE140-AUDIT.md",
    "ASSETS161-AUDIT.md",
    "TMPIMAGE167-AUDIT.md",
    "STATUS133-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "HEALTH158-AUDIT.md",
    "scripts/test-health158.py",
    "PUSH222-AUDIT.md",
    "scripts/test-push222.py",
    "SHAFIX78-AUDIT.md",
    "scripts/test-shafix78.py",
    "HANGSYNTH120-AUDIT.md",
    "scripts/test-hangsynth120.py",
    "RELEASE138-AUDIT.md",
    "scripts/test-release138.py",
    "ASSETS159-AUDIT.md",
    "scripts/test-assets159.py",
    "TMPIMAGE165-AUDIT.md",
    "scripts/test-tmpimage165.py",
    "STATUS132-AUDIT.md",
    "scripts/test-status132.py",
    "PITGATE25-AUDIT.md",
    "scripts/test-pitgate25.py",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH161-AUDIT.md"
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
