#!/usr/bin/env python3
"""HEALTH91 harness. Stdlib only, text tokens only.

default   validate HEALTH91-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL_LINE = "FAIL harnesses (2): scripts/test-release63.py, scripts/test-assets79.py"
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "36cbb9636f2256aaafe85f37249f2a323549e95e",
    "9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "cc38b5bb577b829aeac3ee33512d49beff0aa393",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    FAIL_LINE,
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=36cbb9636f2256aaafe85f37249f2a323549e95e",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "RESULT FAIL: 3 checks failed",
    "RESULT FAIL 183/195",
    "FAIL  token 'cfdbd53255a7923924e467483b7e52ccb9d1950f' present",
    "FAIL  token '`STATUS71-AUDIT.md` sibling | ABSENT at snapshot' present",
    "FAIL ASSETS77 start margin in audit :: missing '954900480'",
    "FAIL STATUS70 end token in audit :: missing '8396357632'",
    "FAIL hours tmpimage72 pack10 in audit :: missing '15.871'",
    "PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS",
    "scripts/test-health90.py",
    "scripts/test-health89.py",
    "scripts/test-push163.py",
    "scripts/test-push164.py",
    "scripts/test-outcomerc6.py",
    "scripts/test-devsess11.py",
    "scripts/test-hangsynth63.py",
    "scripts/test-release63.py",
    "scripts/test-assets79.py",
    "scripts/test-tmpimage74.py",
    "scripts/test-status72.py",
    "scripts/test-safety1.py",
    "scripts/test-stockready2.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "scripts/test-status72.py",
    "STATUS72-AUDIT.md",
    "scripts/test-release63.py",
    "RELEASE63-AUDIT.md",
    "scripts/test-hangsynth63.py",
    "HANGSYNTH63-AUDIT.md",
    "acpi/HANGSYNTH63-AUDIT.md",
    "scripts/test-assets79.py",
    "ASSETS79-AUDIT.md",
    "scripts/test-tmpimage74.py",
    "TMPIMAGE74-AUDIT.md",
    "scripts/test-outcomerc6.py",
    "OUTCOMERC6-AUDIT.md",
    "scripts/test-push164.py",
    "PUSH164-AUDIT.md",
    "scripts/test-push163.py",
    "PUSH163-AUDIT.md",
    "scripts/test-devsess11.py",
    "DEVSESS11-AUDIT.md",
    "scripts/test-safety1.py",
    "SAFETY1-AUDIT.md",
    "scripts/test-health90.py",
    "HEALTH90-AUDIT.md",
    "scripts/test-health89.py",
    "HEALTH89-AUDIT.md",
    "scripts/test-stockready2.py",
    "STOCKREADY2-AUDIT.md",
]

def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    return fails

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH91-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
