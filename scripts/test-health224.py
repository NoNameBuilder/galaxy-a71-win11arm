#!/usr/bin/env python3
"""HEALTH224 harness. Stdlib only, text tokens only.

default   validate HEALTH224-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 6",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "48c0dff12bbf47398384741b8a6b48fd0dbf271b",
    "b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push280.py, scripts/test-push281.py, scripts/test-stocksess44.py, scripts/test-hangsynth168.py, scripts/test-tmpimage244.py, scripts/test-status183.py",
    "PASS10/ABSENT2",
    "PASS6/ABSENT6",
    "PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167",
    "PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "live hangsynth163 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push280.py absent at turn",
    "ABSENT-SKIP scripts/test-push281.py absent at turn",
    "ABSENT-SKIP scripts/test-stocksess44.py absent at turn",
    "ABSENT-SKIP scripts/test-hangsynth168.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage244.py absent at turn",
    "ABSENT-SKIP scripts/test-status183.py absent at turn",
    "ok   seed: flipped count PASS: 6->9 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 11->10 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS183/RELEASE207/HANGSYNTH168/ASSETS234/TMPIMAGE244/STOCKSESS44/PUSH280",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health223.py",
    "scripts/test-health222.py",
    "scripts/test-push280.py",
    "scripts/test-push281.py",
    "scripts/test-shafix90.py",
    "scripts/test-stocksess44.py",
    "scripts/test-hangsynth168.py",
    "scripts/test-release207.py",
    "scripts/test-assets234.py",
    "scripts/test-tmpimage244.py",
    "scripts/test-status183.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH223-AUDIT.md",
    "HEALTH222-AUDIT.md",
    "PUSH280-AUDIT.md",
    "PUSH281-AUDIT.md",
    "SHAFIX90-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "STOCKSESS44-AUDIT.md",
    "HANGSYNTH168-AUDIT.md",
    "RELEASE207-AUDIT.md",
    "ASSETS234-AUDIT.md",
    "TMPIMAGE244-AUDIT.md",
    "STATUS183-AUDIT.md",
    "SAFETY1-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH224-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 6", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 6->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
