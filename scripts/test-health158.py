#!/usr/bin/env python3
"""HEALTH158 harness. Stdlib only, text tokens only.

default   validate HEALTH158-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 1",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "ef72667ca6c1926331402b69b3ece30be2c56a0f",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "e276c21e949809d542cccb3b30e7c306f558fbc9",
    "15978e1ad645d28ea456b66d77dfd1746214739e",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (1): scripts/test-assets155.py",
    "FAIL-STATE harnesses (1): scripts/test-assets155.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push220.py, scripts/test-tmpimage162.py, scripts/test-status130.py",
    "PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129",
    "PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130",
    "PASS8/ABSENT4-push219,devsess27,hangsynth118,status129",
    "PASS8/ABSENT3-push220,tmpimage162,status130",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "RESULT PASS: 0 failure(s), 43 checks",
    "OVERALL PASS (0 fail)",
    "OVERALL PASS",
    "RESULT passes=80 fails=0 scratch_absent=True",
    "PASS hangsynth118: chain PASS-L5, D118-01 PITGATE24-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "FAIL {name} in audit :: missing {tok!r}",
    "FAIL tmp/{d} PRESENT in audit",
    "TypeError: cannot use 'set' as a set element (unhashable type: 'set')",
    "Traceback count: 1",
    "PASS remote-eq-HEAD remote=2a64f82874cc876a5285328833c4f2f6d7e3f73a HEAD=2a64f82874cc876a5285328833c4f2f6d7e3f73a COMMIT=2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "RESULT BLOCKED (audit missing)",
    "RESULT PASS",
    "scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern)",
    "rc0x2 TRANSIENT-RACE audit-tail, no edits",
    "ABSENT-SKIP scripts/test-push220.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage162.py absent at turn",
    "ABSENT-SKIP scripts/test-status130.py absent at turn",
    "seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 8->6 rejected",
    "ok   seed: flipped count PASS: 7->5 rejected",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "PASS",
    "scripts/test-health157.py",
    "scripts/test-health156.py",
    "scripts/test-push219.py",
    "scripts/test-push220.py",
    "scripts/test-shafix77.py",
    "scripts/test-photorec25.py",
    "scripts/test-hangsynth118.py",
    "scripts/test-release134.py",
    "scripts/test-assets155.py",
    "scripts/test-tmpimage162.py",
    "scripts/test-status130.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH157-AUDIT.md",
    "HEALTH156-AUDIT.md",
    "PUSH219-AUDIT.md",
    "PUSH220-AUDIT.md",
    "SHAFIX77-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "PHOTOREC25-AUDIT.md",
    "HANGSYNTH118-AUDIT.md",
    "RELEASE134-AUDIT.md",
    "ASSETS155-AUDIT.md",
    "TMPIMAGE162-AUDIT.md",
    "STATUS130-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "RELEASE129-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH158-AUDIT.md"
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
