#!/usr/bin/env python3
"""HEALTH227 harness. Stdlib only, text tokens only.

default   validate HEALTH227-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 9",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 3",
    "TOTAL: 13",
    "5052183091236757247c70d546acdd4816f83e7a",
    "b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (3): scripts/test-push283.py, scripts/test-tmpimage247.py, scripts/test-status185.py",
    "PASS10/ABSENT2",
    "PASS9/ABSENT3",
    "PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169",
    "PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=84 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push283.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage247.py absent at turn",
    "ABSENT-SKIP scripts/test-status185.py absent at turn",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 8->9 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS185/RELEASE209/HANGSYNTH169/ASSETS237/TMPIMAGE247/PHOTOREC41/PUSH282",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "PASS remote-eq-HEAD remote=5052183091236757247c70d546acdd4816f83e7a HEAD=5052183091236757247c70d546acdd4816f83e7a COMMIT=5052183091236757247c70d546acdd4816f83e7a",
    "snapshot-or-absent PRESENT: RELEASE208-AUDIT.md",
    "scripts/test-health226.py",
    "scripts/test-health225.py",
    "scripts/test-push282.py",
    "scripts/test-push283.py",
    "scripts/test-shafix90.py",
    "scripts/test-photorec41.py",
    "scripts/test-hangsynth169.py",
    "scripts/test-release209.py",
    "scripts/test-assets237.py",
    "scripts/test-tmpimage247.py",
    "scripts/test-status185.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH226-AUDIT.md",
    "HEALTH225-AUDIT.md",
    "PUSH282-AUDIT.md",
    "PUSH283-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "PHOTOREC41-AUDIT.md",
    "HANGSYNTH169-AUDIT.md",
    "RELEASE209-AUDIT.md",
    "ASSETS237-AUDIT.md",
    "TMPIMAGE247-AUDIT.md",
    "STATUS185-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH227-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 9", "PASS: 8")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 9->8 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
