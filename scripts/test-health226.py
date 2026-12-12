#!/usr/bin/env python3
"""HEALTH226 harness. Stdlib only, text tokens only.

default   validate HEALTH226-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 10",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 2",
    "TOTAL: 13",
    "b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "48c0dff12bbf47398384741b8a6b48fd0dbf271b",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (2): scripts/test-push282.py, scripts/test-hangsynth169.py",
    "PASS8/ABSENT4",
    "PASS10/ABSENT2",
    "PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245",
    "PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 108 checks",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push282.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth169.py absent at turn",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 8->9 rejected",
    "ok   seed: flipped count PASS: 6->9 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS184/RELEASE208/HANGSYNTH169/ASSETS236/TMPIMAGE245/DEVSESS43/PUSH281",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health225.py",
    "scripts/test-health224.py",
    "scripts/test-push281.py",
    "scripts/test-push282.py",
    "scripts/test-shafix90.py",
    "scripts/test-devsess43.py",
    "scripts/test-hangsynth169.py",
    "scripts/test-release208.py",
    "scripts/test-assets236.py",
    "scripts/test-tmpimage245.py",
    "scripts/test-status184.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH225-AUDIT.md",
    "HEALTH224-AUDIT.md",
    "PUSH281-AUDIT.md",
    "PUSH282-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "DEVSESS43-AUDIT.md",
    "HANGSYNTH169-AUDIT.md",
    "RELEASE208-AUDIT.md",
    "ASSETS236-AUDIT.md",
    "TMPIMAGE245-AUDIT.md",
    "STATUS184-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH226-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
