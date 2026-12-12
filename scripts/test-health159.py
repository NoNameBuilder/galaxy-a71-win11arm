#!/usr/bin/env python3
"""HEALTH159 harness. Stdlib only, text tokens only.

default   validate HEALTH159-AUDIT.md counts/HEAD/harness names.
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
    "e4a84422b318396791844ca5145c050a64f6d06d",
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
    "ABSENT harnesses (4): scripts/test-push222.py, scripts/test-hangsynth120.py, scripts/test-assets158.py, scripts/test-status132.py",
    "PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130",
    "PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132",
    "PASS8/ABSENT3-push220,tmpimage162,status130",
    "PASS8/ABSENT4-push222,hangsynth120,assets158,status132",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS 1116/1116",
    "FAIL {name} in audit :: missing {tok!r}",
    "FAIL tmp/{d} PRESENT in audit",
    "TypeError: cannot use 'set' as a set element (unhashable type: 'set')",
    "Traceback count: 0",
    "PASS remote-eq-HEAD remote=e4a84422b318396791844ca5145c050a64f6d06d HEAD=e4a84422b318396791844ca5145c050a64f6d06d COMMIT=e4a84422b318396791844ca5145c050a64f6d06d",
    "scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern)",
    "rc0x2 TRANSIENT-RACE in-flight-edit, no edits",
    "ABSENT-SKIP scripts/test-push222.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth120.py absent at turn",
    "ABSENT-SKIP scripts/test-assets158.py absent at turn",
    "ABSENT-SKIP scripts/test-status132.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "PASS",
    "scripts/test-health158.py",
    "scripts/test-health157.py",
    "scripts/test-push221.py",
    "scripts/test-push222.py",
    "scripts/test-shafix78.py",
    "scripts/test-stocksess28.py",
    "scripts/test-hangsynth120.py",
    "scripts/test-release137.py",
    "scripts/test-assets158.py",
    "scripts/test-tmpimage164.py",
    "scripts/test-status132.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH158-AUDIT.md",
    "HEALTH157-AUDIT.md",
    "PUSH221-AUDIT.md",
    "PUSH222-AUDIT.md",
    "SHAFIX78-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS28-AUDIT.md",
    "HANGSYNTH120-AUDIT.md",
    "RELEASE137-AUDIT.md",
    "ASSETS158-AUDIT.md",
    "TMPIMAGE164-AUDIT.md",
    "STATUS132-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "ASSETS155-AUDIT.md",
    "scripts/test-assets155.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH159-AUDIT.md"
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
